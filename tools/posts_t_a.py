"""Refresh batch (t_a): rewrites three thin existing posts in place, same slugs, three different search intents.

1. seo-cost-houston-the-woodlands (cost guide / price sheet: "how much does SEO cost in Houston")
2. google-ads-management-houston-cost (fee-model comparison: "Google Ads management cost / agency fee")
3. understanding-cost-per-lead (explainer and worksheet: "what is a good cost per lead / how to calculate CPL")

Research: Ahrefs SEO pricing poll (439 providers; agencies $3,209, consultancies $3,250, freelancers $1,348.63 a month;
68.8% charge $2,000 or less; most common band $501-$1,000 at 20.4%; article updated Aug 15, 2024); Semrush on the
Credo survey (nearly 400 respondents; U.S. agency hourly average $147.93); Backlinko SEO pricing survey (300+ pros,
updated Dec 29, 2025: in US/UK/Australia 7% under $500, 34% at $2,501-$5,000, 19% over $5,000; agencies about 30% more
than freelancers); Whitespark 2026 Local Search Ranking Factors (47 experts, Nov 6, 2025; primary category and
proximity top the pack list, dedicated service pages top local organic); Google Search Central "Do you need an SEO?"
(no one can guarantee a #1 ranking; beware cold outreach and "special relationship" claims); Google Business Profile
help on local ranking (relevance, distance, prominence); Pew Research (July 2025: users clicked a traditional result
on 8% of visits with an AI summary vs 15% without; 18% of searches showed one); ABC13 on Census estimates (Houston
metro +126,720 from July 2024 to July 2025).
Google Ads post: SaaSHero's 2026 management pricing roundup (10-20% of spend, flat $500-$1,500 under $5K spend,
$1,500-$3,000 at $5K-$15K, setup roughly $500-$3,750, freelancers $500-$3,000 a month, in-house $65K-$95K base);
Google's guide for advertisers working with third parties (separate account, right to clicks/impressions/cost,
written agreement); Google Partner requirements (70% optimization score, $10,000 spend over 90 days, 50% of
strategists certified; Premier is top 3% in country); Search Engine Roundtable and Fit Small Business on the Sept 1,
2026 AI Max auto-upgrade (campaign-level broad match and automatically created assets; default control settings;
DSA upgrades from Feb 2027); Google help on enhanced conversions for leads (Data Manager API from June 15, 2026);
Google location options (Presence or interest is the default).
Cost per lead post: LocaliQ / WordStream 2026 search benchmarks (13,474 campaigns, April 2025 to March 2026; $66.69
CPL overall and industry rows); WordStream 2026 Facebook benchmarks via PPC Land ($27.39 median lead-campaign CPL;
industry rows; small samples); Google Local Services Ads "How leads work" (what is charged, 20-second missed calls,
15-day follow-up window, 30-day reassessment); Google Ads Target CPA help (30 days and 30 conversions guidance).
Blocked during research and left out: lunio.ai PPC pricing survey, bls.gov wage tables, greenindustrypros.com.
"""

A = lambda url, name: f'<a href="{url}" target="_blank" rel="noopener">{name}</a>'  # noqa: E731
L = lambda href, text: f'<a href="{href}">{text}</a>'  # noqa: E731

SRC = {
    # SEO cost
    "ahrefs": A("https://ahrefs.com/blog/seo-pricing/", "Ahrefs’ poll of 439 SEO providers"),
    "ahrefs_s": A("https://ahrefs.com/blog/seo-pricing/", "Ahrefs’ poll"),
    "semrush": A("https://www.semrush.com/blog/seo-pricing/", "Semrush’s write-up of a Credo survey of nearly 400 SEO providers"),
    "backlinko": A("https://backlinko.com/seo-pricing", "Backlinko’s survey of more than 300 SEO professionals"),
    "ws": A("https://whitespark.ca/local-search-ranking-factors/", "Whitespark’s 2026 Local Search Ranking Factors"),
    "gseo": A("https://developers.google.com/search/docs/fundamentals/do-i-need-seo", "Google’s own “Do you need an SEO?” page"),
    "g7091": A("https://support.google.com/business/answer/7091", "Google’s help page on local ranking"),
    "pew": A("https://www.pewresearch.org/short-reads/2025/07/22/google-users-are-less-likely-to-click-on-links-when-an-ai-summary-appears-in-the-results/", "Pew Research Center"),
    "abc13": A("https://abc13.com/post/houston-area-tops-latest-us-census-growth-estimates-despite-slowing-population-data-shows/18791745/", "ABC13’s report on the Census estimates"),
    # Google Ads management
    "saas": A("https://www.saashero.net/google-ppc/google-ads-management-pricing-2026/", "SaaSHero’s 2026 roundup of published agency pricing"),
    "saas_s": A("https://www.saashero.net/google-ppc/google-ads-management-pricing-2026/", "the same SaaSHero roundup"),
    "g3p": A("https://support.google.com/adspolicy/answer/9457109?hl=en", "Google’s guide for advertisers working with third parties"),
    "gpartner": A("https://support.google.com/google-ads/answer/9702452?hl=en", "Google’s Partner requirements"),
    "aimax": A("https://seroundtable.com/google-ads-migrate-ai-max-sep1-41829.html", "Search Engine Roundtable"),
    "fsb": A("https://fitsmallbusiness.com/smb-news/google-ads-ai-max/", "Fit Small Business’s rundown of the upgrade"),
    "ecl": A("https://support.google.com/google-ads/answer/15713840?hl=en", "Google’s enhanced conversions for leads help page"),
    "gloc": A("https://support.google.com/google-ads/answer/1722038", "Google’s location options help page"),
    # cost per lead
    "liq": A("https://localiq.com/blog/search-advertising-benchmarks/", "LocaliQ’s 2026 search advertising benchmarks"),
    "wsb": A("https://www.wordstream.com/blog/2026-google-ads-benchmarks", "WordStream’s version of the same report"),
    "fb": A("https://ppc.land/facebook-lead-costs-hold-at-27-39-as-traffic-clicks-drop-to-0-60/", "WordStream’s 2026 Facebook ads benchmarks, as summarized by PPC Land"),
    "lsa": A("https://support.google.com/localservices/answer/7195435?hl=en", "Google’s “How leads work” page for Local Services Ads"),
    "tcpa": A("https://support.google.com/google-ads/answer/6268632?hl=en", "Google’s Target CPA help page"),
}

SEO = "/blog/seo-cost-houston-the-woodlands/"
GADS = "/blog/google-ads-management-houston-cost/"
CPL = "/blog/understanding-cost-per-lead/"

POSTS = [
    # ================================================================== post 1: SEO cost
    {
        "slug": "seo-cost-houston-the-woodlands",
        "date": "2026-10-08",
        "modified": "2026-11-28",
        "title": "How Much Does SEO Cost in Houston and The Woodlands? 2026 Pricing Guide",
        "seo_title": "How Much Does SEO Cost in Houston? (2026 Pricing)",
        "desc": "What SEO costs in Houston and The Woodlands in 2026: monthly retainers by business type, hourly and project rates, what each price buys, and red flags.",
        "category": "SEO & AI search",
        "icons": ["Google", "Search Console", "Google Business Profile"],
        "art": "b2",
        "hero": "search",
        "hero_alt": "Illustration of a search bar for an SEO cost and pricing guide for Houston and The Woodlands businesses",
        "related": ["how-long-does-seo-take-houston-the-woodlands", "rank-in-google-map-pack-houston", "digital-marketing-cost-the-woodlands-houston"],
        "sections": [
            (None, f"""<p>$299. $1,800. $6,500.</p>
<p>Those are the kind of monthly numbers one Houston business can collect from three SEO companies in a single week, for proposals that all promise “more traffic and higher rankings.” The cheap one usually arrived by cold email. The expensive one came with a 40-page deck. Nobody explained why the gap is twenty times wide.</p>
<p>This page is the explanation. It’s a price sheet more than a sales pitch: what SEO costs in Houston and The Woodlands in 2026, what each price level actually buys in hours, and how to tell a fair quote from a bad one before you sign anything.</p>"""),

            ("How much does SEO cost in Houston?", f"""<p class="bp-answer"><b>Short answer:</b> most single-location businesses in Houston and The Woodlands pay $800 to $2,000 a month for local SEO in 2026. Competitive categories like law, roofing, HVAC, dental and med spa usually need $2,000 to $5,000. Multi-location and regional brands pay $2,500 to $15,000 or more. One-time projects run about $2,500 to $30,000.</p>
<p>Those ranges come from the published pricing surveys below and from the proposals we see across The Woodlands, Spring, Conroe, Katy and inside the Loop. Where you land inside a range depends on three things more than anything else: how many services and towns you need to rank for, how crowded your category is, and how much of the work (content, photos, review requests) you’re willing to do yourself.</p>"""),

            ("What SEO providers actually charge: the survey numbers", f"""<p>Nobody publishes a Houston-only price index, so start with the national surveys. They’re a little dated, and they agree with each other more than you’d expect.</p>
<!--fig:survey-->
<p>{SRC['ahrefs']} found average monthly retainers of $3,209 for agencies, $3,250 for consultancies and about $1,349 for freelancers. The most common single band was $501 to $1,000 a month (20.4% of respondents), and 68.8% charged $2,000 a month or less. That poll was last updated in August 2024, so add a little for two years of wage and software inflation.</p>
<p>For hourly work, {SRC['semrush']} put U.S. agencies at $147.93 an hour on average and U.S. consultants at $144.68. {SRC['backlinko']}, updated in December 2025, found that among providers in the U.S., UK and Australia only 7% charge under $500 a month, 34% charge $2,501 to $5,000, and 19% charge more than $5,000. It also found agencies charge about 30% more than freelancers on average.</p>
<p>Put those together and the picture is consistent. A real U.S. SEO hour costs $100 to $150. A monthly retainer is just a block of those hours with a plan attached.</p>"""),

            ("SEO pricing in Houston and The Woodlands by type of business", f"""<p>Here’s how we’d expect a fair 2026 retainer to land for a Houston-area business, by situation.</p>
<div class="bp-tbl"><table>
<thead><tr><th>Business</th><th>Typical monthly retainer</th><th>Usually includes</th></tr></thead>
<tbody>
<tr><td>Single-location local business in a calmer category (a dentist in Magnolia, a pet groomer in Tomball)</td><td>$800 to $2,000</td><td>Google Business Profile work, service pages, review program, citations, monthly lead reporting</td></tr>
<tr><td>Competitive local category (law, HVAC, roofing, plumbing, dental, med spa, plastic surgery)</td><td>$2,000 to $5,000</td><td>Everything above plus steady content, link building and service-area pages across Greater Houston</td></tr>
<tr><td>Multi-location business (three clinics, five franchise units)</td><td>$2,500 to $6,000</td><td>A profile and location page per site, central content, location-level tracking</td></tr>
<tr><td>Regional or national brand based in Houston</td><td>$5,000 to $15,000+</td><td>Technical SEO at scale, content programs, digital PR, AI search visibility</td></tr>
</tbody></table></div>
<p>A personal injury firm downtown will sit at the top of its band, or above it. A family dentist in Montgomery with no other practice inside three miles will often sit near the bottom. Both are paying fairly.</p>
<!--fig:tiers-->
<p>If you run more than one location, the per-location cost should drop as you add sites, because the strategy, templates and reporting are shared. Our {L('/blog/multi-location-local-seo-houston-franchises/', 'multi-location SEO guide')} covers how that work gets split.</p>"""),

            ("What does a $1,500-a-month SEO retainer actually buy?", f"""<p>This is the question that makes quotes comparable. Divide the monthly fee by a realistic hourly rate and you get the hours. At $100 to $150 an hour, $1,500 buys roughly 10 to 15 hours of skilled work a month. $4,000 buys roughly 27 to 40.</p>
<p>Ten to fifteen hours is enough to do real local SEO for one location with a focused service list. It isn’t enough to also write four long blog posts, rebuild the site’s speed and run a link campaign. Any proposal that promises all of that for $1,500 is either padding the deliverables or cutting the hours somewhere you won’t see.</p>
<!--fig:hours-->
<p>Ask every agency for this split in writing. A good one will hand it over without fuss, because they already plan the month that way. A vague answer (“we do whatever the account needs”) is usually how $1,500 turns into two hours of work and an automated report.</p>
<p>Two other cost drivers show up in Houston proposals all the time:</p>
<ul>
<li><b>Content.</b> A well-researched service page or local guide takes four to eight hours to write, edit and publish. If you’re willing to supply photos, project notes or a 20-minute recorded interview each month, you get better pages for less money.</li>
<li><b>Links.</b> Real local links come from sponsorships, chambers, suppliers, press and partners. They take outreach time. Purchased link packages are cheaper and riskier, and we don’t buy them.</li>
</ul>"""),

            ("Why ranking costs more in some parts of Houston", f"""<p>Google says local results are ranked on three things: relevance, distance and prominence, per {SRC['g7091']}. Distance is the one owners argue with, and it explains a lot of the pricing.</p>
<p>In {SRC['ws']}, which surveyed 47 local search experts, proximity of the business to the searcher ranked as the number two factor for the map pack, right behind your primary category. So a plumber in The Woodlands can rank well for “plumber near me” around Research Forest with modest effort. Ranking that same plumber in Katy, 40-plus miles away, takes far more pages, links and reviews, and it may never happen in the map pack at all.</p>
<!--fig:map-->
<p>Density matters too. The Houston metro added 126,720 people between July 2024 and July 2025, per {SRC['abc13']}, and new residents bring new competitors. Categories with high job values and lots of providers inside the Beltway (lawyers, roofers, cosmetic medicine) cost the most to win. Suburban categories with three real competitors cost the least.</p>
<p>The practical takeaway for your budget: pay to rank where your customers already are first. Expanding to every suburb on the map is the most expensive SEO you can buy, and usually the least profitable. Our {L('/blog/rank-in-google-map-pack-houston/', 'map pack guide')} explains what you can and can’t change about distance.</p>"""),

            ("What should be included in a local SEO plan?", f"""<p>The same Whitespark study found that the top local organic factor was a dedicated page for each service, and that most of the top map-pack factors come from your Google Business Profile. That tells you where a local retainer’s hours should go first.</p>
<ul>
<li><b>Google Business Profile management.</b> The right primary and secondary categories, services, photos, posts, hours and review replies.</li>
<li><b>A page for every service</b>, and for each town you genuinely serve, written the way Houston customers search (“slab leak repair Spring TX,” not “quality plumbing solutions”). Our {L('/blog/power-of-local-landing-pages/', 'local landing pages guide')} shows the format.</li>
<li><b>A review program</b> that asks every customer and replies to every review. The {L('/blog/complete-guide-google-reviews/', 'Google reviews guide')} has scripts.</li>
<li><b>Citations and local links</b>: consistent name, address and phone, plus chamber, sponsor, supplier and local press links.</li>
<li><b>Technical fixes</b>: speed, mobile usability, schema markup and indexing, usually front-loaded in the first two months.</li>
<li><b>Reporting on calls, forms and booked jobs.</b> Rankings are a means. The phone is the end.</li>
</ul>
<p>The reporting line matters more every year. {SRC['pew']} found that when Google showed an AI summary, users clicked a regular search result on 8% of visits, against 15% when no summary appeared. Traffic from informational searches is softer than it was. Calls and form fills from people searching for a service near them are holding up much better, which is why a 2026 SEO report that leads with “sessions” is measuring the wrong thing. If AI answers are a concern in your category, read our guides on {L('/blog/ai-overviews-local-search-houston/', 'AI Overviews in local search')} and {L('/blog/show-up-in-chatgpt-ai-search-aeo/', 'showing up in ChatGPT')}.</p>"""),

            ("One-time SEO projects and what they cost", f"""<p>Not every SEO need is a retainer. These are the project ranges we typically see quoted in Houston for a small or mid-sized business site. Treat them as ballparks; the size and state of your site move them a lot.</p>
<div class="bp-tbl"><table>
<thead><tr><th>Project</th><th>Typical range</th><th>When you need it</th></tr></thead>
<tbody>
<tr><td>SEO and technical audit with a written fix list</td><td>$1,500 to $5,000</td><td>Before hiring a retainer, or when traffic dropped and nobody knows why</td></tr>
<tr><td>Google Business Profile cleanup and setup</td><td>$500 to $1,500</td><td>Wrong categories, duplicate listings, a move or a rebrand</td></tr>
<tr><td>Batch of 5 to 10 service or location pages</td><td>$2,500 to $8,000</td><td>Your site has one “Services” page covering everything</td></tr>
<tr><td>Site migration or redesign SEO protection</td><td>$3,000 to $15,000</td><td>New website, new domain, or a platform switch</td></tr>
<tr><td>Larger content or technical rebuild</td><td>$10,000 to $30,000</td><td>Big sites, ecommerce catalogs, multi-location rollouts</td></tr>
</tbody></table></div>
<p>The migration line is the one owners skip and regret. A redesign that changes every URL without redirects can wipe out years of rankings in a month. Our post on {L('/blog/website-redesign-without-losing-seo-rankings/', 'redesigning without losing rankings')} covers what that project should include.</p>"""),

            ("Cheap SEO vs. real SEO: what $299 a month gets you", f"""<p>At $299 a month there’s time for about two hours of work, and that’s before the seller’s margin. What you get is software: an automated citation push, a templated blog post or two, and a report full of rankings for keywords nobody searches.</p>
<!--fig:compare-->
<p>Google’s advice is blunt. {SRC['gseo']} says “No one can guarantee a #1 ranking on Google,” warns about firms that email you out of the blue, and tells you to beware of anyone claiming a “special relationship” with Google or a “priority submit.” It also reminds you that you’re responsible for what the companies you hire do on your behalf. If an SEO creates deceptive content for you, the penalty lands on your site, not theirs.</p>
<p>The cold calls that claim to be “from Google” about your listing are a related scam, and we wrote up how to spot them in {L('/blog/google-business-listing-scam-calls/', 'Google Business listing scam calls')}.</p>"""),

            ("How to compare SEO quotes from Houston agencies", f"""<p>Line the proposals up and run each one through the same five checks.</p>
<!--fig:steps-->
<p>Then ask the questions Google itself suggests: can you show me previous work, and what results do you expect to see, in what timeframe, measured how? A good agency answers the timeframe question with a range and a reason. “Three to six months for the map pack near your office, longer for Katy and Sugar Land” is an honest answer. “Page one in 30 days” is a sales line.</p>
<p>Also check who does the work. Plenty of agencies sell with a senior person and deliver with a junior one or an overseas subcontractor. That isn’t automatically bad, but you should know, and the price should reflect it.</p>"""),

            ("Contract terms: length, ownership and getting out", f"""<p>Six to twelve months is a common SEO minimum, and some of that is fair. The first two months are front-loaded with setup, and results lag the work. What isn’t fair is a 12-month lock with no exit clause and no definition of what gets delivered each month.</p>
<p>What we’d want in writing before signing:</p>
<ul>
<li>A monthly deliverable list or hours commitment, even a rough one.</li>
<li>A 30-day cancellation option after the initial term, or a performance exit tied to leads.</li>
<li>You own everything: the domain, the website, Google Business Profile (as primary owner), Search Console, GA4 and any content written for you.</li>
<li>No link schemes or private blog networks, stated plainly.</li>
</ul>
<p>Ownership is the clause that bites when you switch providers. Our guide to {L('/blog/who-owns-google-ads-account-switch-agencies/', 'who owns your marketing accounts')} walks through each asset, and {L('/blog/marketing-agency-contract-red-flags/', 'agency contract red flags')} covers the rest of the fine print.</p>"""),

            ("How long before SEO pays for itself?", f"""<p>Work backwards from what a customer is worth to you after costs, then count how many extra customers a month the retainer has to produce.</p>
<!--fig:breakeven-->
<p>Say you’re a Conroe HVAC company paying $2,000 a month. If an average new customer brings $900 in gross profit over the first year, you need about three extra customers a month from organic search and the map pack to break even. If your average ticket is $150 and customers rarely come back, a large retainer won’t pencil out, and a smaller plan focused on your Business Profile and reviews makes more sense.</p>
<p>On timing, expect three to six months before meaningful movement, and longer in crowded categories or for towns far from your address. Our month-by-month timeline in {L('/blog/how-long-does-seo-take-houston-the-woodlands/', 'how long SEO takes')} shows what should happen when.</p>
<p>If you need leads this month, run paid search while SEO builds. Our companion posts cover {L(GADS, 'what Google Ads management costs')} and {L(CPL, 'how to judge cost per lead')} across both channels, and {L('/blog/seo-vs-paid-ads-woodlands-business/', 'SEO vs. paid ads')} helps with the split. For every channel’s price in one place, see {L('/blog/digital-marketing-cost-the-woodlands-houston/', 'digital marketing costs in Houston')}.</p>
<p>If you’d like a straight read on what your business should spend, tell us about your business and goals and a senior strategist will build a custom plan. Just <a href="/contact/">get in touch</a>.</p>"""),
        ],
        "faq": [
            ("Is $500 a month enough for SEO in The Woodlands?",
             "It can cover the basics for a small business in a quiet category: Google Business Profile upkeep, review replies and a small fix or page each month. At U.S. rates of roughly $100 to $150 an hour, $500 buys three to five hours of work, so it won’t fund content, links and technical work at the same time. In competitive categories like roofing or law, $500 mostly buys reports."),
            ("How much do SEO consultants charge per hour in Houston?",
             "Most experienced U.S. SEO consultants and agencies charge between $100 and $175 an hour. A Credo survey summarized by Semrush put the average U.S. agency rate at $147.93 an hour and U.S. consultants at $144.68. Freelancers and newer consultants often charge $50 to $100. Hourly work suits audits, training and one-off fixes better than ongoing campaigns."),
            ("Do I have to sign a 12-month SEO contract?",
             "No. Six to twelve months is common because setup is front-loaded and results lag the work, but many good agencies offer month-to-month terms after an initial period. If you do sign for a year, ask for a written list of monthly deliverables, a performance or cancellation clause, and confirmation that you own your website, Google Business Profile, Search Console and Analytics accounts."),
            ("Is SEO worth it for a small business in The Woodlands?",
             "For most local service businesses, yes. People search for services near them every day, and once you rank, those calls carry no per-click cost. It pays best when a new customer is worth several hundred dollars or more in profit and you can wait three to six months for results. Pair it with a strong Google Business Profile and a steady flow of reviews."),
            ("Why do SEO quotes vary so much between Houston agencies?",
             "Because they price different amounts of work. Divide each monthly fee by a realistic hourly rate to see the hours behind it. Quotes also vary with how many services and towns you want to rank for, how competitive your category is in Houston, whether content and links are included, and who actually does the work. Ask each agency for an hours split in writing."),
        ],
        "figures": {
            "survey": {
                "type": "stats",
                "title": "What SEO providers charge, per the surveys",
                "stats": [["$3,209", "average agency retainer per month (Ahrefs poll)"], ["$148", "average U.S. agency hourly rate (Credo via Semrush)"], ["69%", "of providers charge $2,000 a month or less (Ahrefs)"], ["53%", "of U.S./UK/AU providers charge over $2,500 (Backlinko)"]],
                "note": "Sources: Ahrefs SEO pricing poll (updated Aug 2024), Semrush on the Credo survey, Backlinko (updated Dec 2025)",
                "alt": "Stats on average SEO retainers and hourly rates relevant to SEO cost in Houston and The Woodlands",
                "caption": "National surveys, not Houston-only, but they line up with the proposals we see locally.",
            },
            "tiers": {
                "type": "bars",
                "title": "Monthly SEO retainers in Houston by business type",
                "sub": "Midpoint of the typical range for each situation",
                "items": [["Single-location, calmer category", 1400, "$1,400"], ["Competitive local category", 3500, "$3,500"], ["Multi-location business", 4250, "$4,250"], ["Regional or national brand", 10000, "$10,000+"]],
                "highlight": [0],
                "note": "Illustrative midpoints of the ranges in the table above",
                "alt": "Bar chart of typical monthly SEO cost in Houston and The Woodlands by type of business",
                "caption": "Most single-location businesses belong in the first bar. Pay for the bar you’re actually in.",
            },
            "hours": {
                "type": "bars",
                "title": "Where 12 hours of a $1,500 retainer should go",
                "sub": "One location, focused service list, after setup months",
                "items": [["New or improved service pages", 4, "4 hrs"], ["Google Business Profile and reviews", 3, "3 hrs"], ["Local links and citations", 2, "2 hrs"], ["Technical checks and fixes", 1.5, "1.5 hrs"], ["Reporting and a strategy call", 1.5, "1.5 hrs"]],
                "highlight": [0],
                "note": "Illustrative example at about $125 an hour",
                "alt": "Bar chart showing how hours in a $1,500 monthly SEO retainer are split for a Houston local business",
                "caption": "Ask every agency for this split. If they can’t give one, they probably don’t plan one.",
            },
            "map": {
                "type": "map",
                "title": "Ranking near you is cheap. Ranking far away isn’t.",
                "sub": "For a business based in The Woodlands, effort rises with distance and density",
                "highlight": ["The Woodlands", "Spring", "Shenandoah", "Conroe", "Tomball", "Katy", "Sugar Land", "Galleria"],
                "note": "Our experience: map-pack visibility fades with distance; far suburbs usually need location pages, links and reviews",
                "alt": "Map of Greater Houston showing how SEO cost rises when a The Woodlands business targets distant areas like Katy and Sugar Land",
                "caption": f"Proximity is the No. 2 map-pack factor in {SRC['ws']}. Budget for the rings your customers live in first.",
            },
            "compare": {
                "type": "compare",
                "title": "A $299 SEO package vs. a real retainer",
                "left": {"title": "$299 a month", "items": ["About two hours of actual work", "Automated citation blasts", "Template blog posts nobody reads", "Rankings for keywords with no searches", "Locked into their account or tools"]},
                "right": {"title": "A fair retainer", "items": ["Hours and deliverables in writing", "Service pages written for local searches", "Review program and profile upkeep", "Calls, forms and booked jobs reported", "You own every account and page"]},
                "alt": "Comparison of cheap SEO packages and a fair monthly SEO retainer for Houston and The Woodlands businesses",
                "caption": "The cheap package isn’t a smaller version of the real thing. It’s a different product.",
            },
            "steps": {
                "type": "steps",
                "title": "How to compare three SEO quotes",
                "sub": "Run every proposal through the same checks",
                "steps": [["Convert price to hours", "Divide the fee by $100 to $150 to see the real work behind it."], ["Match hours to deliverables", "Pages, profile work, links and reporting should add up to those hours."], ["Check the targets", "Are they ranking you where your customers live, or everywhere?"], ["Read the measurement", "Calls, forms and booked jobs beat rankings and sessions."], ["Read the exit and ownership terms", "Cancellation, and who owns the site, profile and data."]],
                "alt": "Five steps to compare SEO quotes from agencies in Houston and The Woodlands",
                "caption": "Ten minutes with a calculator saves most owners from the worst quote on the table.",
            },
            "breakeven": {
                "type": "funnel",
                "title": "SEO break-even for a $2,000 retainer",
                "stages": [["Monthly retainer", "$2,000"], ["Gross profit per new customer", "$900"], ["Extra customers needed to break even", "2.2 a month"], ["Leads needed at a 40% close rate", "6 a month"]],
                "note": "Illustrative example for a Conroe HVAC company; use your own margin and close rate",
                "alt": "Funnel showing SEO break-even math for a Houston area HVAC company paying a $2,000 monthly retainer",
                "caption": "If the lead count at the bottom looks easy for your category, SEO is likely worth it.",
            },
        },
    },

    # ================================================================== post 2: Google Ads management cost
    {
        "slug": "google-ads-management-houston-cost",
        "date": "2026-10-08",
        "modified": "2026-11-28",
        "title": "Google Ads Management Cost in Houston: Fees, Pricing Models and What You Should Get",
        "seo_title": "Google Ads Management in Houston: Cost & What to Expect",
        "desc": "What Google Ads management costs in Houston and The Woodlands: flat fees vs % of spend at real budgets, setup fees, in-house vs agency, and red flags.",
        "category": "Paid ads",
        "icons": ["Google Ads", "Google Analytics", "Tag Manager"],
        "art": "b4",
        "hero": "receipt",
        "hero_alt": "Illustration of a receipt for a guide to Google Ads management cost and agency fees in Houston and The Woodlands",
        "related": ["google-ads-cost-per-click-houston-benchmarks", "marketing-agency-pricing-models-retainer-vs-percentage", "who-owns-google-ads-account-switch-agencies"],
        "sections": [
            (None, f"""<p>The management fee is usually the smallest line in a Google Ads budget. It’s also the line that decides whether the big one gets wasted.</p>
<p>Every Google Ads program has two costs. There’s the media you pay Google for clicks, and there’s the fee you pay whoever runs the account. Houston business owners tend to know the first number to the dollar and guess at the second. This guide is about the second: what agencies and freelancers in Houston and The Woodlands charge to manage Google Ads in 2026, how the pricing models compare at real budgets, and what work you should see for the money.</p>
<p>If you want click prices instead, our {L('/blog/google-ads-cost-per-click-houston-benchmarks/', 'Houston CPC benchmarks')} cover that side.</p>"""),

            ("How much does Google Ads management cost in Houston?", f"""<p class="bp-answer"><b>Short answer:</b> most Houston and The Woodlands businesses pay $500 to $2,500 a month for Google Ads management, either as a flat fee or 10% to 20% of ad spend, plus a one-time setup fee of roughly $500 to $2,500. Accounts spending $15,000 or more a month usually pay $3,000 or more.</p>
<p>Those ranges match {SRC['saas']}, which lists 10% to 20% of spend as the typical U.S. percentage, flat fees of $500 to $1,500 for accounts under $5,000 a month in spend, $1,500 to $3,000 for accounts spending $5,000 to $15,000, and setup fees from about $500 to $3,750, with many agencies charging $1,000 to $2,500. That roundup is written by an agency selling its own retainer, so read it as a market scan rather than a neutral survey. It squares with the proposals we see in Houston.</p>
<!--fig:fee5k-->
<p>Your number moves with three things: how much you spend, how many campaigns and locations the account needs, and whether landing pages, call tracking and reporting are included or billed separately.</p>"""),

            ("The four ways agencies price Google Ads management", f"""<p>Here’s the short version. We go much deeper on the trade-offs in {L('/blog/marketing-agency-pricing-models-retainer-vs-percentage/', 'retainer vs. percentage pricing')}.</p>
<div class="bp-tbl"><table>
<thead><tr><th>Model</th><th>How it works</th><th>Suits</th><th>Watch for</th></tr></thead>
<tbody>
<tr><td>Percentage of spend</td><td>10% to 20% of monthly media, often with a $500 to $1,000 minimum</td><td>Accounts whose spend changes a lot by season</td><td>The agency earns more when you spend more, whether or not results improve</td></tr>
<tr><td>Flat monthly fee</td><td>A fixed fee set by scope, reviewed when the account grows</td><td>Most local businesses with a steady budget</td><td>Scope creep in both directions; get the included work in writing</td></tr>
<tr><td>Hybrid</td><td>A base fee plus a smaller percentage above a spend threshold</td><td>Growing accounts and multi-location brands</td><td>Make sure the threshold and percentage are stated in the contract</td></tr>
<tr><td>Pay per lead or performance</td><td>A fee per lead, booked job or a revenue share</td><td>Narrow cases with clean tracking</td><td>Who owns the account and the leads, and how a “lead” is defined</td></tr>
</tbody></table></div>
<p>Percentage pricing is simple and very common. Our honest objection to it is the incentive: it pays the manager for spending more, when the job is usually to spend better. A flat fee is easier to budget, and it lets an agency tell you to cut spend without cutting its own pay.</p>"""),

            ("What the fee looks like at $2,000, $5,000, $10,000 and $25,000 a month", f"""<p>Models only make sense with numbers attached. Here are the same four budgets priced each way, using common market terms.</p>
<div class="bp-tbl"><table>
<thead><tr><th>Monthly ad spend</th><th>15% of spend ($750 minimum)</th><th>Typical flat fee</th><th>Hybrid ($1,000 base + 8% over $5K)</th></tr></thead>
<tbody>
<tr><td>$2,000</td><td>$750</td><td>$500 to $1,000</td><td>$1,000</td></tr>
<tr><td>$5,000</td><td>$750</td><td>$1,000 to $1,500</td><td>$1,000</td></tr>
<tr><td>$10,000</td><td>$1,500</td><td>$1,500 to $2,500</td><td>$1,400</td></tr>
<tr><td>$25,000</td><td>$3,750</td><td>$3,000 to $5,000</td><td>$2,600</td></tr>
</tbody></table></div>
<p>Illustrative terms, not anyone’s actual price list. The pattern is the useful part: at small budgets a minimum fee can swallow a big share of the money, and at large budgets percentage pricing gets expensive fast.</p>
<!--fig:effective-->
<p>That first column is the one to think hard about. If you have $2,000 a month for media and someone wants $1,500 to manage it, you’re paying 75 cents of management for every dollar of clicks. Sometimes that still works, especially when the account needs heavy setup. More often, a small budget is better served by a lighter plan, a tighter campaign, or putting the money into your {L('/blog/google-business-profile-number-one-asset/', 'Google Business Profile')} and reviews first.</p>"""),

            ("What pushes a Houston Google Ads management quote up or down?", f"""<p>Two businesses spending the same $5,000 a month can get quotes $1,500 apart, and both can be fair. The difference is scope.</p>
<ul>
<li><b>Number of locations.</b> Three clinics in Sugar Land, Cypress and The Woodlands usually means three sets of location targeting, call tracking numbers and reports, even inside one account.</li>
<li><b>Campaign types.</b> A tight Search account is the least work. Adding Performance Max, Shopping, YouTube or Local Services Ads management adds hours. Our post on {L('/blog/performance-max-vs-search-campaigns-local/', 'Performance Max vs. Search')} covers when the extra campaign type earns its keep.</li>
<li><b>Spanish-language campaigns.</b> In a metro as bilingual as Houston, separate Spanish ad groups and landing pages often pay off, and they need their own copy and keyword work. See {L('/blog/hispanic-marketing-houston-spanish-ads-seo/', 'Hispanic marketing in Houston')}.</li>
<li><b>Seasonal swings.</b> Roofers, HVAC and restoration companies can need budget changes daily during a heat wave or after a storm. Someone has to be watching.</li>
<li><b>What’s bundled.</b> Landing pages, call tracking and CRM integration are sometimes in the fee and sometimes billed separately.</li>
</ul>
<p>When two quotes differ a lot, ask each agency to list the campaigns, locations and monthly tasks they priced. The cheaper one has often left something out that you’ll pay for later.</p>"""),

            ("The real monthly cost: media, management and the extras", f"""<p>Quotes often show the management fee alone. Your actual monthly cost has four parts.</p>
<!--fig:total-->
<ul>
<li><b>Media.</b> What Google bills your card. In {SRC['liq']}, the all-industry average was $5.42 per click, with legal at $9.87 and home improvement at $8.33.</li>
<li><b>Management.</b> The fee in this article.</li>
<li><b>Tools.</b> Call tracking is the big one for local businesses, since most Houston service customers call. Our {L('/blog/call-tracking-which-ads-make-phone-ring/', 'call tracking guide')} covers costs and setup.</li>
<li><b>Landing pages.</b> Sending ads to your homepage is the most expensive free decision in paid search. Some agencies include landing pages; many bill them as projects. See {L('/blog/landing-pages-101/', 'landing pages 101')}.</li>
</ul>
<p>Ask every agency to price all four. A low fee with landing pages, tracking and “strategy calls” billed separately can cost more than a higher all-in fee.</p>"""),

            ("Freelancer, agency or in-house: what each really costs", f"""<p>There are four ways to get an account managed, and each has a real cost even when it isn’t an invoice.</p>
<div class="bp-tbl"><table>
<thead><tr><th>Option</th><th>Typical cost</th><th>Good fit</th><th>Weak spot</th></tr></thead>
<tbody>
<tr><td>Do it yourself</td><td>Your time, often 4 to 8 hours a month done well</td><td>One service, one location, under about $1,500 a month in spend</td><td>Google’s recommendations are written to raise spend; it takes practice to know which to ignore</td></tr>
<tr><td>Freelancer</td><td>$500 to $3,000 a month, or $75 to $200 an hour</td><td>Simple accounts that need a specialist part-time</td><td>One person, one point of failure; vacations and capacity</td></tr>
<tr><td>Agency</td><td>$500 to $5,000+ a month</td><td>Accounts that need tracking, landing pages, creative and reporting in one place</td><td>Senior people sell, junior people deliver, at some shops</td></tr>
<tr><td>In-house hire</td><td>$65,000 to $95,000 base salary before benefits and tools</td><td>Large budgets with daily changes</td><td>Rarely worth it below tens of thousands a month in spend</td></tr>
</tbody></table></div>
<p>The freelancer and in-house figures come from {SRC['saas_s']}. In-house becomes sensible when the account is big enough to keep someone busy full-time, which for most Houston local businesses it isn’t. We compare these options for the whole marketing function in {L('/blog/fractional-cmo-vs-agency-vs-in-house-houston/', 'fractional CMO vs. agency vs. in-house')} and {L('/blog/diy-vs-hiring-an-agency/', 'DIY vs. hiring an agency')}.</p>"""),

            ("What should Google Ads management include every month?", f"""<p>Whatever the price, the work below should be happening. If you can’t see it in your account’s change history or your monthly report, ask.</p>
<!--fig:work-->
<p>Two items are new for late 2026 and worth asking any manager about directly.</p>
<p><b>AI Max.</b> Starting September 1, 2026, Google began auto-upgrading Search campaigns that used campaign-level broad match or automatically created assets to AI Max, per {SRC['aimax']}. According to {SRC['fsb']}, upgraded broad match campaigns came over with search term matching on, and campaigns using automatically created assets also had text customization switched on. Final URL expansion started off in both cases. Dynamic Search Ads are scheduled to follow from February 2027. In plain terms, Google may now be matching your ads to searches you never chose, with headlines you didn’t write. Somebody has to read the search terms and check those settings, and that somebody is the manager you’re paying.</p>
<p><b>Conversion data.</b> Google is moving lead uploads to its Data Manager API; per {SRC['ecl']}, offline conversion and enhanced conversions for leads uploads moved there starting June 15, 2026, and were blocked in the older Google Ads API. If your agency sends booked jobs back from your CRM, confirm the upload still works. If it never did, that’s the first gap to close, and our guide to {L('/blog/track-form-submissions-phone-calls-ga4-google-ads/', 'tracking forms and calls')} explains the basics.</p>"""),

            ("Why location settings matter so much in Houston accounts", f"""<p>Greater Houston is enormous, and Google’s default location setting doesn’t care. Per {SRC['gloc']}, the default is “Presence or interest,” which can show your ads to people who have merely shown interest in your area. For a plumber in Spring, that can mean paying for clicks from someone in Dallas reading about Houston.</p>
<!--fig:map-->
<p>Most local accounts should use “Presence: people in or regularly in your included locations,” and a radius or list of towns drawn around where your customers actually come from. A med spa on Market Street may pull from The Woodlands, Shenandoah, Spring and Conroe, and barely at all from Pearland. Drawing that boundary well is one of the cheapest wins a good manager delivers, and one of the first things we check when we look at an account.</p>"""),

            ("What is a Google Partner badge worth?", f"""<p>Less than the sales deck suggests, more than nothing.</p>
<p>Per {SRC['gpartner']}, an agency earns Partner status with an optimization score of at least 70%, $10,000 in ad spend across managed accounts over 90 days, and at least half of its account strategists certified in Google Ads. Premier Partners also have to rank in the top 3% of participating companies in their country, judged on client growth, retention, product diversification and spend.</p>
<p>Notice what’s measured: spend, certifications and Google’s optimization score, which rises when you accept Google’s recommendations. None of it measures whether the agency lowered anyone’s cost per customer. The badge tells you an agency is active and trained. It doesn’t tell you they’ll push back on Google when Google’s suggestion would raise your bill. Ask for examples of that instead.</p>"""),

            ("Red flags in a Google Ads management proposal", f"""<p>{SRC['g3p']} is unusually direct for a Google page. It says an agency must set up a separate Google Ads account for you, that you have the right, at a minimum, to know the clicks, impressions and total cost of your ads, and that you should get your agreement in writing.</p>
<!--fig:flags-->
<p>Ownership deserves its own sentence. The Google Ads account, the GA4 property and the call tracking numbers should belong to your business, with the agency added as a user. If an agency leaves and takes the account with them, you lose years of conversion history and start over. Our {L('/blog/who-owns-google-ads-account-switch-agencies/', 'account ownership guide')} covers how to check today, and {L('/blog/google-ads-click-fraud-spam-leads/', 'click fraud and spam leads')} covers the other thing bad reporting hides.</p>"""),

            ("Is Google Ads management worth the fee?", f"""<p>Run the math on cost per lead, not on the fee alone.</p>
<p>Say you’re a Katy home services company spending $5,000 a month and paying $120 a lead running the account yourself. That’s about 42 leads. A manager who charges $1,000 and gets the same $5,000 down to $80 a lead (closer to the $90.92 home improvement average in the LocaliQ data) produces about 62 leads. You paid $1,000 for roughly 20 extra leads, or $50 each. Illustrative numbers, but that’s the test.</p>
<p>If a manager can’t move your cost per lead or, better, your cost per booked job within 90 days, the fee isn’t worth it, whatever the price. Our companion guide on {L(CPL, 'what a good cost per lead looks like')} shows how to set the target, and our {L(SEO, 'SEO cost guide')} covers the organic side if you’re splitting a budget.</p>"""),

            ("Your first 90 days with a new Google Ads manager", f"""<p>A good onboarding has a shape. If yours doesn’t look roughly like this, ask why.</p>
<!--fig:plan-->
<p>Questions to ask before you sign:</p>
<ol>
<li>What will my cost per lead be after 90 days, and how will you measure it?</li>
<li>Who works on my account each week, and how senior are they?</li>
<li>Can I see the search terms report and the change history any time?</li>
<li>Which AI Max and auto-apply settings will you turn on or off, and why?</li>
<li>What happens to my account, data and call tracking numbers if we stop working together?</li>
</ol>
<p>Our {L('/blog/questions-before-hiring-marketing-agency/', 'questions to ask before hiring an agency')} has the longer list, and the {L('/services/search-marketing/', 'search marketing')} page shows how our team runs accounts. If you’d like a plan built around your budget and goals, tell us about your business and a senior strategist will put one together. <a href="/contact/">Get in touch</a>.</p>"""),
        ],
        "faq": [
            ("Is 15% of ad spend a fair Google Ads management fee?",
             "Fifteen percent sits in the middle of the common 10% to 20% range, so it’s a market rate. Is it fair? That depends on your spend. On $3,000 a month, 15% is $450, which may be too little for real work, so expect a minimum. On $30,000 a month it’s $4,500, and a flat fee is often cheaper. Compare it against a flat quote for the same scope."),
            ("How much is a Google Ads setup fee in Houston?",
             "Setup fees usually run about $500 to $2,500, and some agencies charge nothing and recover the work in the first months’ fees. A fair setup fee should buy conversion tracking for calls and forms, call tracking numbers, a rebuilt campaign structure, negative keyword lists, location settings and at least one landing page review. Ask for the setup deliverables in writing before you pay."),
            ("What is the minimum ad budget an agency in The Woodlands will manage?",
             "Many agencies set a minimum fee of $500 to $1,000 a month rather than a minimum spend, which effectively makes very small budgets uneconomical. As a rough guide, local businesses need $1,500 to $3,000 a month in media to collect useful data, and competitive Houston categories like legal or roofing usually need $5,000 or more before management fees make sense."),
            ("Can I run Google Ads myself instead of paying an agency?",
             "Yes, if your account is simple: one location, a few services and a modest budget. Plan on four to eight hours a month for search term reviews, negatives, bids and reporting, and set up call and form tracking before you spend. Be careful with Google’s auto-applied recommendations and AI Max settings, which tend to broaden targeting and raise spend."),
            ("Should my Google Ads account be in my name or the agency’s?",
             "In your name. Google’s own guidance for advertisers says an agency must set up a separate account for you, and you have the right to know your clicks, impressions and total cost. Keep your business as the account owner with billing on your card, and add the agency as a user. That way you keep your conversion history and data if you switch providers."),
        ],
        "figures": {
            "effective": {
                "type": "columns",
                "title": "A $1,500 flat fee as a share of ad spend",
                "sub": "The same fee looks very different at different budgets",
                "labels": ["$2K", "$5K", "$10K", "$25K"],
                "values": [75, 30, 15, 6],
                "highlight": [2],
                "y_label": "Fee as % of spend",
                "note": "Illustrative example: 75%, 30%, 15% and 6% of monthly spend",
                "alt": "Column chart of a Google Ads management fee as a percentage of ad spend for Houston businesses at four budgets",
                "caption": "Below about $5,000 a month, keep the plan lean or the fee eats the budget.",
            },
            "total": {
                "type": "bars",
                "title": "Where a $6,500 Google Ads month goes",
                "sub": "A local service business spending $5,000 on clicks",
                "items": [["Media paid to Google", 5000, "$5,000"], ["Management fee", 1100, "$1,100"], ["Landing page work (averaged)", 250, "$250"], ["Call tracking and tools", 150, "$150"]],
                "highlight": [1],
                "note": "Illustrative example",
                "alt": "Bar chart of the total monthly cost of Google Ads for a Houston and The Woodlands business, including media, management and tools",
                "caption": "Ask agencies to price all four lines, not just the fee.",
            },
            "work": {
                "type": "checklist",
                "title": "Monthly work a Google Ads manager should do",
                "sub": "You should be able to see each of these",
                "items": ["Search terms reviewed weekly, negatives added", "Calls and forms tracked as separate conversions", "Lead quality or booked jobs sent back to Google", "Location set to Presence, radius checked", "AI Max and auto-apply settings reviewed", "Ad copy tested against a control", "Landing page speed and match checked", "Report on cost per lead and per customer"],
                "alt": "Checklist of monthly Google Ads management tasks for Houston and The Woodlands advertisers",
                "caption": "If the change history is empty for weeks, so is the management.",
            },
            "map": {
                "type": "map",
                "title": "Target where your customers drive from",
                "sub": "Example: a Market Street business targeting its real customer area",
                "highlight": ["The Woodlands", "Shenandoah", "Spring", "Conroe", "Tomball", "Magnolia"],
                "note": "Illustrative example; build your list from your own customer addresses",
                "alt": "Map of The Woodlands and north Houston showing Google Ads location targeting around a local business",
                "caption": f"Use Presence targeting, not the default “Presence or interest,” per {SRC['gloc']}.",
            },
            "flags": {
                "type": "compare",
                "title": "Proposal red flags vs. good signs",
                "left": {"title": "Red flags", "items": ["Account set up under the agency’s name", "Reports show impressions and clicks only", "No call tracking for a phone-driven business", "12-month lock with no performance exit", "Broad match everywhere, no negative list"]},
                "right": {"title": "Good signs", "items": ["Your account, agency added as a user", "Cost per lead and per customer reported", "Calls tracked and recorded by campaign", "Month-to-month after a short initial term", "Weekly search term review you can see"]},
                "alt": "Comparison of red flags and good signs in Google Ads management proposals for Houston businesses",
                "caption": f"The first item on the left breaks {SRC['g3p']}.",
            },
            "plan": {
                "type": "steps",
                "title": "The first 90 days with a new Google Ads manager",
                "steps": [["Week 1: access and audit", "Account ownership confirmed, tracking tested, wasted spend found."], ["Weeks 2-3: tracking fixed", "Calls, forms and bookings counted correctly, CRM upload started."], ["Weeks 3-4: rebuild", "Campaigns by service, negatives, location and schedule set."], ["Month 2: test", "Ad copy and landing page tests, search terms trimmed weekly."], ["Month 3: scale or cut", "Budget moved toward campaigns with the lowest cost per booked job."]],
                "alt": "Steps for the first 90 days of Google Ads management for a Houston or The Woodlands business",
                "caption": "Expect cost per lead to wobble in month one and settle by month three.",
            },
            "fee5k": {
                "type": "stats",
                "title": "Google Ads management at a glance",
                "stats": [["10-20%", "of ad spend, the common percentage range"], ["$500+", "typical monthly minimum fee"], ["$10K", "spend over 90 days to earn a Partner badge"], ["70%", "minimum optimization score for Partners"]],
                "note": "Sources: SaaSHero 2026 pricing roundup; Google Partner requirements",
                "alt": "Stats on Google Ads management fees and Google Partner requirements for Houston and The Woodlands businesses",
                "caption": "The badge thresholds measure activity, not your results.",
            },
        },
    },

    # ================================================================== post 3: cost per lead
    {
        "slug": "understanding-cost-per-lead",
        "date": "2025-08-21",
        "modified": "2026-11-28",
        "title": "Cost Per Lead: What’s a Good Number and How to Lower It (Houston Guide)",
        "seo_title": "Cost Per Lead: What’s Good and How to Lower It",
        "desc": "How to calculate cost per lead, what a good CPL is by industry and channel in 2026, how to set your own target, and how Houston businesses can lower it.",
        "category": "Strategy",
        "icons": ["Google Ads", "Meta", "Google Analytics"],
        "art": "b6",
        "hero": "filter",
        "hero_alt": "Illustration of a filter for a guide to cost per lead for Houston and The Woodlands businesses",
        "related": ["google-ads-cost-per-click-houston-benchmarks", "speed-to-lead-response-time-follow-up-crm", "call-tracking-which-ads-make-phone-ring"],
        "sections": [
            (None, f"""<p>“Is $85 a lead good?”</p>
<p>It’s one of the most common questions Houston business owners ask about their marketing, and there’s no answer until you know two more numbers: what a customer is worth to you, and how many of your leads become customers. A roofer in Kingwood can happily pay $250 a lead. A food truck can’t pay $25.</p>
<p>This guide is the worksheet. It covers how to calculate cost per lead properly, what counts as a lead, what the 2026 benchmarks say by industry and channel, how to set the number that’s right for your business, and the order we’d pull the levers to bring it down.</p>"""),

            ("What is cost per lead, and how do you calculate it?", f"""<p class="bp-answer"><b>Short answer:</b> cost per lead (CPL) is what you spent on a campaign divided by the leads it produced. Spend $2,000, get 40 real calls and form fills, and your CPL is $50. A good CPL is any number below your allowable cost per lead: profit per customer times the share of leads you close.</p>
<p>The formula is simple. The arguments start with the inputs.</p>
<p><b>Spend</b> should include everything that went into that channel for the period: media, plus any fees or tools that exist only for it. If you pay an agency $1,000 a month to run Google Ads, your true Google CPL includes that $1,000. Leaving it out makes paid channels look cheaper than they are.</p>
<p><b>Leads</b> should be counted once, by person, and only when they’re real. That’s the harder half, so it gets its own section.</p>"""),

            ("Where to find cost per lead in Google Ads, Meta and your CRM", f"""<p>Every platform will show you a CPL. None of them will show you the same one.</p>
<p><b>Google Ads.</b> In the Campaigns view, the Cost / conv. column is your cost per conversion. It only means cost per lead if your primary conversion actions are lead actions. Open Goals, then Conversions, then Summary, and check what’s marked primary. Page views, “contact page visits” and button clicks set as primary goals make CPL look wonderful and mean nothing. Calls of 60 seconds or more, form submissions and bookings belong there; most other actions should be secondary.</p>
<p><b>Meta Ads Manager.</b> For lead campaigns, “Cost per result” is your CPL when the result is Leads. If you run traffic or engagement campaigns and judge them by leads, customize the columns to show leads and cost per lead, or the default result will be something else.</p>
<p><b>Your CRM or spreadsheet.</b> This is the only place that knows which leads were real, which were duplicates and which became customers. It’s also the only place you can combine Google, Meta, LSA, Yelp and referral leads in one view. Platform CPLs are claims. CRM CPLs are evidence.</p>
<p>Expect the numbers to disagree. Platforms count a person who saw an ad and later called; your CRM might credit the call to “Google search.” Pick one source of truth for budget decisions (we use the CRM) and treat platform numbers as directional.</p>"""),

            ("What should count as a lead?", f"""<p>Ad platforms count conversions. You need to count people who might buy. Those aren’t the same thing, and the gap is where most bad CPL numbers come from.</p>
<div class="bp-tbl"><table>
<thead><tr><th>Contact</th><th>Count it as a lead?</th><th>Why</th></tr></thead>
<tbody>
<tr><td>Call over about 60 seconds from a new number</td><td>Yes</td><td>Long enough to be a real conversation</td></tr>
<tr><td>Short call, hang-up or wrong number</td><td>No</td><td>Inflates leads and hides your true CPL</td></tr>
<tr><td>Form fill with a real name and phone</td><td>Yes</td><td>Even if it’s not qualified yet</td></tr>
<tr><td>Spam form, vendor pitch or job seeker</td><td>No</td><td>Track it separately so you can block it</td></tr>
<tr><td>Same person calling twice in a week</td><td>Once</td><td>One person, one lead</td></tr>
<tr><td>Existing customer booking a repeat service</td><td>Usually no</td><td>Count it as revenue, not as new demand</td></tr>
<tr><td>Online booking or chat with contact details</td><td>Yes</td><td>Often your highest-intent leads</td></tr>
</tbody></table></div>
<p>For a useful outside reference, look at how Google defines a billable lead in Local Services Ads. Per {SRC['lsa']}, Google charges for answered calls, messages, voicemails and booking requests, and for missed calls during business hours only when the caller stays on the line more than 20 seconds. It doesn’t charge for spam, duplicates or a repeat contact from the same number within 15 days of a charged lead, and it reassesses charged leads for 30 days. That’s a decent model for your own counting rules.</p>
<p>If your tracking can’t tell a 9-second hang-up from a 6-minute conversation, fix that before you trust any CPL. Our guides to {L('/blog/call-tracking-which-ads-make-phone-ring/', 'call tracking')} and {L('/blog/track-form-submissions-phone-calls-ga4-google-ads/', 'tracking forms and calls in GA4 and Google Ads')} cover the setup.</p>"""),

            ("How do you set a target cost per lead for your business?", f"""<p>Work it out from your own numbers instead of borrowing someone else’s benchmark. Four inputs, one multiplication.</p>
<!--fig:formula-->
<p>Here’s a worked example. Picture an HVAC company in Spring. The average new-customer job is $1,800, gross margin on that job is 45%, so each new customer is worth about $810 in gross profit (more if they come back for maintenance, but start conservative). The office books and closes 30% of leads.</p>
<!--fig:allow-->
<p>$810 times 30% is $243. That’s the break-even CPL: pay more than $243 a lead and you’re losing money on the first job. A sensible target sits well below break-even so there’s room for overhead and profit. We’d aim for roughly half, around $120, and treat anything under $150 as working.</p>
<p>Notice that the close rate is doing as much work as the price. If the same company closed 45% of leads instead of 30%, break-even jumps to $365 and every channel suddenly looks better. That’s why we spend as much time on {L('/blog/speed-to-lead-response-time-follow-up-crm/', 'speed to lead and follow-up')} as on ads.</p>"""),

            ("What is a good cost per lead by industry?", f"""<p>Benchmarks are a sanity check, not a target. With that said, here are the 2026 Google search averages for industries common around Houston and The Woodlands, from {SRC['liq']}. The data covers 13,474 U.S. campaigns from April 2025 to March 2026, per {SRC['wsb']}.</p>
<div class="bp-tbl"><table>
<thead><tr><th>Industry</th><th>Avg. cost per click</th><th>Avg. conversion rate</th><th>Avg. cost per lead</th></tr></thead>
<tbody>
<tr><td>Attorneys and legal services</td><td>$9.87</td><td>5.55%</td><td>$131.63</td></tr>
<tr><td>Real estate</td><td>$3.22</td><td>3.70%</td><td>$102.51</td></tr>
<tr><td>Business services</td><td>$5.87</td><td>4.85%</td><td>$93.69</td></tr>
<tr><td>Home and home improvement</td><td>$8.33</td><td>8.05%</td><td>$90.92</td></tr>
<tr><td>Education and instruction</td><td>$4.81</td><td>13.14%</td><td>$77.48</td></tr>
<tr><td>Finance and insurance</td><td>$3.39</td><td>2.64%</td><td>$74.44</td></tr>
<tr><td>Dentists and dental services</td><td>$8.00</td><td>10.67%</td><td>$72.97</td></tr>
<tr><td>Personal services</td><td>$7.17</td><td>12.34%</td><td>$54.60</td></tr>
<tr><td>Physicians and surgeons</td><td>$4.76</td><td>12.43%</td><td>$40.04</td></tr>
<tr><td>Beauty and personal care</td><td>$4.62</td><td>10.35%</td><td>$39.25</td></tr>
<tr><td>Restaurants and food</td><td>$2.05</td><td>8.05%</td><td>$30.57</td></tr>
<tr><td>Automotive repair, service and parts</td><td>$4.35</td><td>15.51%</td><td>$29.96</td></tr>
<tr><td><b>All industries</b></td><td><b>$5.42</b></td><td><b>8.18%</b></td><td><b>$66.69</b></td></tr>
</tbody></table></div>
<!--fig:bench-->
<p>Two cautions. These are national figures, and competitive Houston categories like personal injury, roofing and emergency HVAC often run well above them; our {L('/blog/google-ads-cost-per-click-houston-benchmarks/', 'Houston CPC benchmarks')} explain where. And an industry average blends emergency plumbers with people booking a drain cleaning for next Tuesday. Your own allowable CPL beats any table.</p>"""),

            ("Why Facebook leads look cheaper than Google leads", f"""<p>Because they’re a different kind of lead.</p>
<p>Per {SRC['fb']}, the median cost per lead for U.S. Meta lead campaigns was $27.39, against $66.69 on Google search. In the same industries, the gaps can be large.</p>
<!--fig:channels-->
<p>A Google lead searched for what you sell, found you and called. A Meta lead was scrolling Instagram, saw an offer and tapped a form that came pre-filled with their name and number. Both can become customers. They close at very different rates, so comparing their CPLs directly is comparing apples to coupons. Some of those Meta categories also rest on very small samples (as few as four campaigns), so treat them as rough.</p>
<p>Local Services Ads are a third animal. You pay per lead rather than per click, prices vary by location, job type and lead type, and Google notes that message leads are usually cheaper than phone leads. Because you can get credits for bad leads, the CPL you see on the invoice is closer to a “real” CPL than most channels. We cover the credit process in {L('/blog/local-services-ads-lead-disputes-credits/', 'LSA lead disputes')} and the Meta quality problem in {L('/blog/facebook-lead-ads-bad-leads-fix-quality/', 'fixing bad Facebook leads')}.</p>"""),

            ("Cost per lead vs. cost per customer", f"""<p>CPL is a useful early number. Cost per customer is the one that pays the bills.</p>
<!--fig:customer-->
<p>Here’s what that looks like for two channels at the same Houston business.</p>
<div class="bp-tbl"><table>
<thead><tr><th></th><th>Channel A: social lead form</th><th>Channel B: Google search</th></tr></thead>
<tbody>
<tr><td>Monthly spend</td><td>$1,500</td><td>$1,500</td></tr>
<tr><td>Leads</td><td>50</td><td>16</td></tr>
<tr><td>Cost per lead</td><td>$30</td><td>$94</td></tr>
<tr><td>Share that became customers</td><td>6%</td><td>35%</td></tr>
<tr><td>Customers</td><td>3</td><td>5.6</td></tr>
<tr><td><b>Cost per customer</b></td><td><b>$500</b></td><td><b>$268</b></td></tr>
</tbody></table></div>
<p>Illustrative example. Channel A wins the CPL contest and loses the one that matters. We see this pattern often enough that we don’t make budget calls on CPL alone once there’s 60 to 90 days of close-rate data. That doesn’t mean social is bad; it often feeds retargeting and brand searches that show up later on Google. It means you judge it on what it actually produces.</p>
<!--fig:cheap-->"""),

            ("Why is my cost per lead going up?", f"""<p>When CPL climbs, the cause is usually one of a short list. Check them in this order, because the first few are free to fix.</p>
<div class="bp-tbl"><table>
<thead><tr><th>Symptom</th><th>Likely cause</th><th>What to check</th></tr></thead>
<tbody>
<tr><td>CPL doubled overnight</td><td>Tracking broke</td><td>Did a site update remove the tag or the call tracking script?</td></tr>
<tr><td>Same leads, more spend</td><td>Matching got broader</td><td>Search terms report; AI Max and broad match settings changed after Google’s September 2026 upgrade (per {SRC['aimax']})</td></tr>
<tr><td>Lots of out-of-area calls</td><td>Location setting</td><td>Presence vs. the default “Presence or interest,” per {SRC['gloc']}</td></tr>
<tr><td>Clicks steady, fewer leads</td><td>Landing page or offer</td><td>Page speed on mobile, form length, a price or promise that changed</td></tr>
<tr><td>Fewer answered calls</td><td>Office capacity</td><td>Missed calls during busy hours; after-hours handling</td></tr>
<tr><td>Costs rise every summer or storm</td><td>Houston seasonality</td><td>AC, roofing and water damage competition spikes in heat waves and after storms</td></tr>
</tbody></table></div>
<p>Seasonality is real here. Heat waves bring every HVAC company in Harris and Montgomery County into the same auctions, and a tropical storm does the same for roofers and restoration companies. You can’t stop that, but you can plan budgets around it; our {L('/blog/hurricane-season-marketing-playbook-houston-the-woodlands/', 'hurricane season playbook')} and {L('/blog/houston-marketing-calendar-2027/', 'Houston marketing calendar')} help.</p>"""),

            ("How to lower your cost per lead (in the order we’d do it)", f"""<p>Owners who want a lower CPL usually go looking for cheaper traffic. The faster lever is almost always conversion. Double the share of visitors who call or fill out a form and your CPL halves with no change in what you pay per click.</p>
<!--fig:lower-->
<p>A few notes on the list.</p>
<p><b>Landing pages first.</b> One page per service, matching the search, with a phone number at the top, proof (reviews, photos, licenses) and a short form. Our guides to {L('/blog/landing-pages-101/', 'landing pages')} and {L('/blog/google-ads-not-converting-clicks-no-calls/', 'clicks that don’t turn into calls')} go deeper.</p>
<p><b>Cut the losers by source.</b> An account-wide average hides the $30 campaign and the $220 campaign sitting side by side. Look at CPL by campaign and keyword monthly and move money.</p>
<p><b>Feed real outcomes back.</b> If you send booked jobs from your CRM back to Google with enhanced conversions for leads, the bidding learns which clicks become customers rather than which ones fill out forms.</p>
<p><b>Use Target CPA carefully.</b> {SRC['tcpa']} recommends judging performance over at least 30 days and 30 conversions, and warns that a target set too low can cost you conversions. Start at your recent actual CPA and step down gradually. Our {L(GADS, 'Google Ads management cost guide')} covers who should be doing this work and what it costs, and the {L(SEO, 'SEO cost guide')} explains the channel whose leads cost nothing per click once you rank.</p>"""),

            ("How to track cost per lead without fooling yourself", f"""<p>A monthly scorecard with six columns, one row per channel, beats any dashboard nobody opens.</p>
<div class="bp-tbl"><table>
<thead><tr><th>Column</th><th>Where it comes from</th></tr></thead>
<tbody>
<tr><td>Spend (media plus channel fees)</td><td>Ad platforms and invoices</td></tr>
<tr><td>Real leads</td><td>Call tracking and form records, de-duplicated</td></tr>
<tr><td>Cost per lead</td><td>Spend divided by real leads</td></tr>
<tr><td>Qualified leads</td><td>Your CRM or office notes after first contact</td></tr>
<tr><td>Customers</td><td>Your CRM, invoicing or field software</td></tr>
<tr><td>Cost per customer</td><td>Spend divided by customers</td></tr>
</tbody></table></div>
<p>Fill it in on the same day each month. After three months you’ll know your real allowable CPL by channel, and budget decisions stop being arguments. If you’d rather have someone set this up and run the channels against it, tell us about your business and goals and a senior strategist will build a custom plan. <a href="/contact/">Get in touch</a>.</p>"""),
        ],
        "faq": [
            ("What is a good cost per lead for Google Ads in Houston?",
             "It depends on your industry and what a customer is worth. Nationally, the 2026 Google search average was $66.69 per lead, with legal at $131.63, home improvement at $90.92 and dental at $72.97. Competitive Houston categories like personal injury and roofing often run higher. A good CPL for you is one comfortably below your break-even: profit per customer times your close rate."),
            ("Is a $100 cost per lead too high for a home services company?",
             "Not necessarily. If an average job brings $800 in gross profit and you close 30% of leads, your break-even cost per lead is $240, so $100 is healthy. If you sell $150 service calls and close 40%, $100 is far too high. Work out your own break-even from job profit and close rate before judging any lead price."),
            ("How do I calculate cost per lead in Google Ads?",
             "Google Ads shows Cost / conv. in the campaign table, which is total cost divided by conversions. It only equals cost per lead if your primary conversions are real lead actions, like calls over about 60 seconds, forms and bookings. Remove page views and button clicks from primary conversions, then add any management fees to the cost to get your true CPL."),
            ("Why are Facebook leads cheaper than Google leads?",
             "Facebook and Instagram lead forms reach people who weren’t searching, and the forms come pre-filled, so submitting one takes a tap. That makes leads cheap and less ready to buy. Google search leads typically cost more because the person searched for your service. In 2026 benchmarks, Meta lead campaigns averaged $27.39 per lead and Google search $66.69. Compare them on cost per customer."),
            ("What’s the difference between cost per lead and cost per acquisition?",
             "Cost per lead is spend divided by inquiries, like calls and form fills. Cost per acquisition usually means spend divided by customers or sales, although Google Ads uses CPA for any conversion you track. If your Google Ads conversions are leads, its CPA is really your CPL. Track cost per customer separately in your CRM, because that’s the number that decides profit."),
        ],
        "figures": {
            "formula": {
                "type": "steps",
                "title": "Work out your allowable cost per lead",
                "sub": "Four inputs from your own books",
                "steps": [["Average first-job revenue", "What a new customer typically spends on the first job or visit."], ["Times gross margin", "What’s left after materials, labor and direct costs."], ["Times close rate", "The share of real leads that become paying customers."], ["Equals break-even CPL", "Pay more than this per lead and the first job loses money."], ["Set the target lower", "Aim for roughly half of break-even to leave room for overhead and profit."]],
                "alt": "Steps to calculate allowable cost per lead for a Houston or The Woodlands business",
                "caption": "Add repeat business later. Start with the first job so the target holds up.",
            },
            "allow": {
                "type": "stats",
                "title": "Worked example: an HVAC company in Spring",
                "stats": [["$810", "gross profit on an average new-customer job"], ["30%", "of leads become customers"], ["$243", "break-even cost per lead"], ["$120", "working target, about half of break-even"]],
                "note": "Illustrative example",
                "alt": "Stats showing a worked cost per lead calculation for an HVAC company in Spring near The Woodlands and Houston",
                "caption": "Raise the close rate and the allowable CPL rises with it.",
            },
            "bench": {
                "type": "bars",
                "title": "Google Ads cost per lead by industry, 2026",
                "sub": "National averages for U.S. search campaigns",
                "items": [["Attorneys and legal", 131.63, "$132"], ["Real estate", 102.51, "$103"], ["Home and home improvement", 90.92, "$91"], ["Dentists", 72.97, "$73"], ["All industries", 66.69, "$67"], ["Personal services", 54.60, "$55"], ["Beauty and personal care", 39.25, "$39"], ["Auto repair and service", 29.96, "$30"]],
                "highlight": [4],
                "note": "Source: LocaliQ / WordStream 2026 benchmarks, 13,474 campaigns, April 2025 to March 2026",
                "alt": "Bar chart of 2026 Google Ads cost per lead by industry, useful context for Houston and The Woodlands businesses",
                "caption": "Houston’s competitive categories often run above these national figures.",
            },
            "channels": {
                "type": "bars",
                "title": "Same industry, different channel",
                "sub": "Median cost per lead, Google search vs. Meta lead campaigns, 2026",
                "items": [["Dentists: Google", 72.97, "$73"], ["Dentists: Meta", 61.56, "$62"], ["Home improvement: Google", 90.92, "$91"], ["Home improvement: Meta", 42.95, "$43"], ["Real estate: Google", 102.51, "$103"], ["Real estate: Meta", 13.74, "$14"], ["Beauty: Google", 39.25, "$39"], ["Beauty: Meta", 50.91, "$51"]],
                "highlight": [2, 3],
                "note": "Sources: LocaliQ 2026 search benchmarks; WordStream 2026 Facebook benchmarks via PPC Land (small samples)",
                "alt": "Bar chart comparing Google and Meta cost per lead by industry for Houston and The Woodlands advertisers",
                "caption": "A cheaper lead isn’t a cheaper customer. Compare close rates before moving budget.",
            },
            "customer": {
                "type": "funnel",
                "title": "From cost per lead to cost per customer",
                "stages": [["Spend", "$1,500"], ["Real leads", "16 at $94"], ["Qualified after first call", "10 at $150"], ["Estimates or appointments", "8 at $188"], ["Customers", "5.6 at $268"]],
                "note": "Illustrative example: Google search, Channel B in the table below",
                "alt": "Funnel converting cost per lead into cost per customer for a Houston service business",
                "caption": "Every stage has its own cost. The last one is the one to manage.",
            },
            "cheap": {
                "type": "compare",
                "title": "Cheap leads vs. good leads",
                "left": {"title": "Chasing the lowest CPL", "items": ["Pre-filled forms with no qualifying question", "Broad keywords and wide radius", "Counting every call, even 10-second ones", "Judging channels after two weeks", "Ignoring what happens after the lead"]},
                "right": {"title": "Managing cost per customer", "items": ["One or two qualifying questions on forms", "Service keywords, Presence targeting", "Counting real conversations only", "Judging on 60 to 90 days of close data", "Booked jobs sent back to the ad platform"]},
                "alt": "Comparison of chasing cheap leads versus managing cost per customer for Houston and The Woodlands businesses",
                "caption": "The right column raises CPL a little and lowers cost per customer a lot.",
            },
            "lower": {
                "type": "checklist",
                "title": "Ways to lower cost per lead, in order",
                "sub": "The free and fast fixes come first",
                "items": ["Fix tracking so only real leads count", "Answer every call; text back missed ones", "One landing page per service, phone on top", "Shorten forms to the fields you use", "Add negatives from the search terms report", "Set location to Presence, tighten radius", "Move budget from the worst campaigns", "Send booked jobs back to Google and Meta", "Then test bids and Target CPA"],
                "alt": "Checklist of ways to lower cost per lead for Houston and The Woodlands advertisers",
                "caption": "Bidding tweaks come last. They work much better on top of clean data.",
            },
        },
    },
]
