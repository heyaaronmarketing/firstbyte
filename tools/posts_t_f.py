"""Refresh batch (posts_t_f): three existing thin posts rewritten in place, same slugs.

1. set-a-marketing-budget-small-business (budget worksheet: how much to spend and how to split it)
2. measure-marketing-success-metrics (metric field guide: what to track, formulas, where each number lives)
3. marketing-that-pays-for-itself (ROI and payback math: when marketing earns its money back)

The three are cross-linked and split by intent: "how much should I spend", "how do I know it's working",
"is it worth it / how long until it pays back".

Research: Gartner 2025 CMO Spend Survey (budgets 7.7% of revenue in 2025, flat with 2024; paid media 30.6% of budget;
402 respondents, mostly $1B+ companies); The CMO Survey 2026 Highlights and Insights (Duke/Deloitte/AMA: marketing
9.0% of revenue and 9.6% of company budget, fielded Jan 7-29, 2026, 308 respondents; digital spend up 8.2%, overall
1.7%); WordStream/LocaliQ 2026 Google Ads benchmarks (April 2025-March 2026 medians: $5.42 CPC, 8.18% CVR, $66.69 CPL;
home & home improvement $8.33 / 8.05% / $90.92; dentists $72.97 CPL; restaurants $30.57; auto $29.96); Google Ads
help on daily budgets (up to 2x daily, monthly cap 30.4x); SBA Office of Advocacy 2025 Texas profile (about 3.5
million small businesses, 99.8% of Texas businesses); GA4 help on key events and data retention (2 or 14 months,
explorations and funnels only); Google Ads help on removed attribution models (June/Sept 2023, data-driven default);
Google Business Profile performance help (calls, directions, website clicks, views counted once per day);
Google Ads enhanced conversions for leads (uploads move to the Data Manager API from June 15, 2026); Google Ads
customer lifecycle goals (new customer acquisition modes); Google Ads Performance Planner eligibility; PPC Land on
Meta's Jan 12, 2026 removal of 7-day and 28-day view windows from the Ads Insights API; BrightLocal Local Consumer
Review Survey 2026; NOAA National Hurricane Center climatology.
"""

A = lambda url, name: f'<a href="{url}" target="_blank" rel="noopener">{name}</a>'  # noqa: E731

SRC = {
    "gartner": A("https://www.gartner.com/en/newsroom/press-releases/2025-05-12-gartner-2025-cmo-spend-survey-reveals-marketing-budgets-have-flatlined-at-seven-percent-of-overall-company-revenue", "Gartner’s 2025 CMO Spend Survey"),
    "cmos": A("https://cmosurvey.org/wp-content/uploads/2026/03/The_CMO_Survey-Highlights_and_Insights_Report-2026.pdf", "The CMO Survey’s 2026 report"),
    "ws": A("https://wordstream.com/blog/2026-google-ads-benchmarks", "WordStream and LocaliQ’s 2026 Google Ads benchmarks"),
    "ws_short": A("https://wordstream.com/blog/2026-google-ads-benchmarks", "the 2026 WordStream/LocaliQ benchmarks"),
    "gbudget": A("https://support.google.com/google-ads/answer/2375423?hl=en", "Google’s own budget rules"),
    "sba": A("https://advocacy.sba.gov/wp-content/uploads/2025/06/Texas_2025-State-Profile.pdf", "SBA Office of Advocacy’s 2025 Texas profile"),
    "noaa": A("https://www.nhc.noaa.gov/climo/", "NOAA’s National Hurricane Center"),
    "keyev": A("https://support.google.com/analytics/answer/13965727?hl=en", "Google’s key events documentation"),
    "retention": A("https://support.google.com/analytics/answer/7667196?hl=en", "GA4’s data retention help page"),
    "attr": A("https://support.google.com/google-ads/answer/13427716", "Google retired first click, linear, time decay and position-based attribution"),
    "gbp": A("https://support.google.com/business/answer/9918094?hl=en", "Google’s Business Profile performance help"),
    "ecl": A("https://support.google.com/google-ads/answer/15713840?hl=en", "enhanced conversions for leads"),
    "meta_api": A("https://ppc.land/meta-restricts-attribution-windows-and-data-retention-in-ads-insights-api/", "PPC Land’s write-up"),
    "bl": A("https://www.brightlocal.com/research/local-consumer-review-survey/", "BrightLocal’s 2026 Local Consumer Review Survey"),
    "ncag": A("https://support.google.com/google-ads/answer/12080169", "customer lifecycle goals"),
    "planner": A("https://support.google.com/google-ads/answer/9230124?hl=en", "Performance Planner"),
}

BUDGET = "/blog/set-a-marketing-budget-small-business/"
METRICS = "/blog/measure-marketing-success-metrics/"
PAYS = "/blog/marketing-that-pays-for-itself/"
L = lambda href, text: f'<a href="{href}">{text}</a>'  # noqa: E731

POSTS = [
    # ------------------------------------------------------------------ post 1: budget worksheet
    {
        "slug": "set-a-marketing-budget-small-business",
        "date": "2025-08-14",
        "modified": "2026-11-28",
        "title": "How to Set a Small Business Marketing Budget: A Worksheet for Houston and The Woodlands",
        "seo_title": "How to Set a Small Business Marketing Budget in Houston",
        "desc": "How much a small business in Houston or The Woodlands should spend on marketing, with a six-step worksheet, real 2026 benchmarks and a sample budget.",
        "category": "Strategy",
        "icons": ["Google Ads", "Meta", "Google Business Profile"],
        "art": "b1",
        "hero": "receipt",
        "hero_alt": "Illustration of a receipt for setting a small business marketing budget in Houston and The Woodlands",
        "related": ["digital-marketing-cost-the-woodlands-houston", "measure-marketing-success-metrics", "marketing-that-pays-for-itself"],
        "sections": [
            (None, f"""<p>7.7%. That’s the share of revenue companies put into marketing in 2025, according to {SRC['gartner']}. It’s the number most budget articles quote, and it comes from a survey where most respondents work at companies with more than a billion dollars in revenue.</p>
<p>You probably don’t run one of those. Texas has about 3.5 million small businesses, 99.8% of all businesses in the state, per the {SRC['sba']}. A pest control company in Spring or a dental office in Kingwood has different margins, different cash flow and a very different cost of a missed month.</p>
<p><b>The short answer:</b> most small businesses around Houston and The Woodlands should start at 5% to 10% of revenue, leaning higher while growing and lower when booked out. Then check that number by working backward from the customers you need, what a lead costs in your category, and how many leads you actually close.</p>
<p>This post is the worksheet. Six steps, a sample budget you can copy, and the mistakes we see most. If you already have a budget and want to know if it’s working, our guide to {L(METRICS, 'measuring marketing success')} picks up there.</p>
<!--fig:pct-->"""),

            ("How much should a small business spend on marketing?", f"""<p>Percent of revenue is a sanity check. It isn’t a plan, but it stops you from building a plan that the business can’t carry.</p>
<p>Here are the ranges we use as a starting point with owners in Greater Houston. They’re our rules of thumb, not a survey:</p>
<div class="bp-tbl"><table>
<thead><tr><th>Where the business is</th><th>Starting range</th><th>Why</th></tr></thead>
<tbody>
<tr><td>Established, mostly referrals, schedule full</td><td>2% to 5% of revenue</td><td>You’re protecting position: reviews, Google Business Profile, branded search, a little retargeting</td></tr>
<tr><td>Growing, adding trucks, chairs or staff</td><td>6% to 10%</td><td>You need new customers faster than word of mouth delivers them</td></tr>
<tr><td>New business or new location, year one</td><td>10% to 20% of projected revenue, or a fixed launch budget</td><td>Nobody knows you yet, and there’s no review base doing free work</td></tr>
<tr><td>High margin, high customer value (implants, med spa, law, custom builds)</td><td>Often 10% or more</td><td>Each customer is worth enough to justify a high cost to win one</td></tr>
<tr><td>Thin margin, high volume (restaurants, retail)</td><td>3% to 6%</td><td>Every point of revenue matters; frequency and retention carry more weight</td></tr>
</tbody></table></div>
<p>For comparison, {SRC['cmos']} put marketing at 9.0% of company revenue and 9.6% of company budgets, from 308 senior marketers surveyed in January 2026. Gartner had 7.7%, flat with 2024, with paid media about 30.6% of the budget. Bigger companies carry brand and staffing costs a small business doesn’t, so those figures are a loose upper reference, not a target.</p>
<p>Use revenue you’re confident in. If last year was $1.2 million and you expect similar, 7% is about $7,000 a month. Keep that number in your head and move on to step one.</p>"""),

            ("Step 1: Decide what the budget has to produce", f"""<p>Before you think about channels, write one sentence: how much new revenue, from new customers, do you want each month?</p>
<p>That single number changes everything downstream. “Grow” isn’t a goal you can budget for. “Add $26,000 a month in work from new customers by next summer” is.</p>
<p>Two adjustments help. First, separate new customers from repeat ones. Your existing customers come back whether or not you run ads (mostly), so they shouldn’t count as marketing’s output. Second, check capacity. If you can only handle eight more jobs a week, a budget that delivers twenty is wasted money and annoyed customers.</p>"""),

            ("Step 2: Work backward from customers to leads to dollars", f"""<p>This is where the budget stops being a guess. You need three numbers you probably already know, roughly:</p>
<ul>
<li><b>Average first sale</b> from a new customer.</li>
<li><b>Close or booking rate</b>: out of every 10 genuine inquiries, how many become paying customers?</li>
<li><b>Cost per lead</b> in your category, from your own history or a benchmark.</li>
</ul>
<p>Say you run a plumbing company in Spring. You want $26,000 a month in new-customer work. Your average first ticket is $650, so that’s 40 new customers. You book about half of the people who call, so you need 80 leads. For cost per lead, {SRC['ws']} put the median for home and home improvement at $90.92, with an $8.33 click and an 8.05% conversion rate. Some of your leads will come cheaper from your Business Profile and repeat visitors to the site, so call your blended number $75.</p>
<p>80 leads at $75 is $6,000 a month in media.</p>
<!--fig:math-->
<p>Now check it against step zero. Add $1,500 for management and $200 for tools and you’re at $7,700 a month, about 7.7% of a $1.2 million business. That lines up. When the two methods disagree badly, one of your inputs is wrong, or the goal is too big for the year.</p>
<p>If you don’t know your close rate, that’s the first thing to fix. Every budget depends on it. Our {L('/blog/understanding-cost-per-lead/', 'guide to cost per lead')} covers the lead side; close rate lives in your CRM or your front desk’s notebook.</p>"""),

            ("Step 3: Add the costs that aren’t ads", f"""<p>Media is the part owners plan for. The rest is what blows the budget in month three.</p>
<div class="bp-tbl"><table>
<thead><tr><th>Line item</th><th>Typical range we see</th><th>Notes</th></tr></thead>
<tbody>
<tr><td>Ad spend (Google, Meta, LSA)</td><td>Most of the budget, often 40% to 70%</td><td>See our {L('/blog/google-ads-cost-per-click-houston-benchmarks/', 'Houston cost-per-click benchmarks')}</td></tr>
<tr><td>Ads or SEO management</td><td>$1,000 to $2,500/mo flat, or 10% to 20% of spend</td><td>Details in our {L('/blog/digital-marketing-cost-the-woodlands-houston/', 'digital marketing cost guide')}</td></tr>
<tr><td>Creative: photos, video, ad design</td><td>10% to 25% of a small budget</td><td>Meta needs fresh creative every few weeks</td></tr>
<tr><td>Website</td><td>One-time build plus upkeep</td><td>See {L('/blog/how-much-does-a-website-cost-the-woodlands/', 'website cost')} and {L('/blog/website-maintenance-cost-houston/', 'maintenance cost')}</td></tr>
<tr><td>Tools: call tracking, CRM, review requests, scheduling</td><td>2% to 10%</td><td>Call tracking pays for itself in the first month of honest reporting</td></tr>
</tbody></table></div>
<p>Ranges are from proposals we’ve built and seen, not a survey. If a plan has almost nothing in media and a lot in management, nobody is going to see your ads. If it’s nearly all media and nobody reads the search terms report, a chunk of it is buying clicks from job seekers and DIYers.</p>"""),

            ("Step 4: Split it between demand you catch and demand you create", f"""<p>Some marketing catches people already looking: Google search, Local Services Ads, your Business Profile, Yelp. Some creates demand that didn’t exist yet: Meta, YouTube, streaming TV, mail. And some builds assets you keep: website pages, reviews, SEO content, an email list.</p>
<!--fig:split-->
<p>For a local service business with a modest budget, we usually start with most of the media on catching demand, because those leads close fastest. A split near 70% search and Maps, 20% social or video, 10% testing is a reasonable opening position. Then let results move it.</p>
<p>Don’t skip the owned side. Paid ads stop the day you stop paying. A service page that ranks in The Woodlands, a profile with 200 recent reviews, a list of past customers you can email before hurricane season: those keep working. Our {L('/blog/complete-guide-google-reviews/', 'Google reviews guide')} and {L('/blog/power-of-local-landing-pages/', 'local landing pages post')} cover the two cheapest owned assets.</p>
<p>A restaurant on Market Street flips this. Most of its customers aren’t searching for a specific service, so social, email and local events carry more of the load.</p>"""),

            ("Is $500 a month enough for Google Ads in Houston?", f"""<p>Enough to test, not enough to cover the metro. Here’s the math with national medians.</p>
<!--fig:min-->
<p>Google spreads a monthly budget over about 30.4 days. Per {SRC['gbudget']}, a campaign can spend up to twice its average daily budget on a given day, but won’t charge more than 30.4 times the daily budget across the month. So $500 a month is roughly $16.45 a day.</p>
<p>At an $8.33 click, that’s about 60 clicks. At an 8.05% conversion rate, about five leads. Five leads won’t tell you much statistically, and in competitive Houston categories like roofing or emergency HVAC, clicks often cost more than the national median.</p>
<p>What $500 can do: run a handful of exact-match keywords for your best service in two or three nearby areas, with a good landing page and call tracking. What it can’t do: cover Katy to Kingwood across eight services. Our {L('/blog/small-business-guide-google-ads-2026/', 'small business Google Ads guide')} walks through the small-budget setup.</p>"""),

            ("Step 5: Spend it where you can win first", f"""<p>A smaller budget spread across all of Greater Houston buys a few clicks in every ZIP code and dominance in none. The fix is geography.</p>
<p>Start with the towns closest to you, where your drive time is short, your reviews come from, and your yard signs already sit. For a company based near Research Forest, that’s The Woodlands, Shenandoah, Spring and Conroe. Once cost per customer is steady there, widen to Tomball, Magnolia or Humble one area at a time.</p>
<!--fig:map-->
<p>This also applies to your Business Profile. You’ll rank best near your address no matter how far your ads reach, which is why a business in Cypress usually struggles to win Maps searches in Pearland. Our {L('/blog/rank-in-google-map-pack-houston/', 'Map Pack guide')} explains why.</p>"""),

            ("Step 6: Plan for Houston’s seasons, not twelve equal months", f"""<p>Equal monthly budgets are easy to approve and rarely match demand. Houston has its own calendar.</p>
<p>Air conditioning and pool companies peak with the heat from May through August. Roofers and restoration companies get slammed after hail and named storms; hurricane season runs June 1 to November 30, with activity peaking around September 10, per {SRC['noaa']}. Plumbers remember February 2021. Rodeo season, back to school in August and the holidays shift restaurant, retail and family-service demand.</p>
<!--fig:season-->
<p>Set an annual number, then weight the months. Keep a reserve of 10% to 15% for weather spikes and opportunities, and decide in advance who can release it. Our {L('/blog/houston-marketing-calendar-2027/', 'Houston marketing calendar for 2027')} lists the dates by industry, and the {L('/blog/hurricane-season-marketing-playbook-houston-the-woodlands/', 'hurricane season playbook')} covers storm weeks.</p>"""),

            ("How often should you change a marketing budget?", f"""<p>Review monthly. Move money quarterly, unless something is clearly broken.</p>
<p>Month to month, results bounce around. A slow week of rain or a holiday can make a good campaign look bad. Google’s automated bidding also needs time and conversions to settle, and Google’s {SRC['planner']} won’t forecast for a campaign whose bid strategy changed in the last seven days. Constant tinkering resets the learning.</p>
<!--fig:review-->
<p>Each quarter, ask one question per channel: what did a new customer cost here, and is that below what a customer is worth to us? If yes, consider adding. If no for two quarters running, cut it or change it. The math for “what a customer is worth” is in our post on {L(PAYS, 'marketing that pays for itself')}.</p>"""),

            ("What does a $5,000-a-month marketing budget look like?", f"""<p>Here’s one way a single-location service business in The Woodlands might spend $5,000 a month in its first quarter of steady growth. Illustrative, and deliberately boring.</p>
<ul>
<li><b>$2,600 Google search and Local Services Ads.</b> Your two or three most profitable services, exact and phrase match keywords, the four nearest areas, and a negative keyword list started on day one (jobs, salary, DIY, free, how to).</li>
<li><b>$700 Meta.</b> Retargeting site visitors and a past-customer list, plus one offer aimed at homeowners within a few miles.</li>
<li><b>$1,200 management.</b> Someone reading search terms weekly, adjusting bids and reporting cost per customer.</li>
<li><b>$300 creative.</b> A monthly batch of real photos and short phone video from jobs.</li>
<li><b>$200 tools.</b> Call tracking and a review request tool.</li>
</ul>
<p>No SEO retainer yet in that example. If the website is weak, the first quarter’s spare money goes into service pages instead, because every paid click lands there. Once search is producing customers at a cost you like, the next dollar usually goes to SEO or to widening the map, not to a new channel.</p>
<p>At $2,500 a month, cut Meta to retargeting only and keep search tight. At $10,000, add a second tier of services, a town page program and probably a video channel such as YouTube or streaming TV. Our {L('/blog/local-services-ads-vs-google-ads-home-services/', 'LSA vs. Google Ads comparison')} helps decide the search split.</p>"""),

            ("Budget mistakes we see in Houston and The Woodlands", f"""<p><b>Picking a number from what’s left over.</b> Budgets set from the bottom of the P&amp;L shrink exactly when you need customers most.</p>
<p><b>Starting and stopping.</b> Two months on, three off. Every restart pays the learning cost again, and your competitors fill the gap.</p>
<p><b>Counting every phone call as a lead.</b> Vendors, job seekers and existing customers asking about an invoice inflate the lead count and make cost per lead look better than it is. Our {L('/blog/call-tracking-which-ads-make-phone-ring/', 'call tracking guide')} shows how to separate them.</p>
<p><b>No budget for answering the phone.</b> If calls go to voicemail at 4:45 on a Friday, the ad budget is fine. The intake isn’t.</p>
<p><b>Copying a competitor’s spend.</b> You don’t know their close rate, their margins or if it’s even working for them. Plenty of the loudest advertisers in Houston are losing money on it.</p>
<p>If you want a second set of eyes, tell us your revenue, your average sale and what you want next year, and a senior strategist will build a budget around it. You can <a href="/contact/">get in touch</a> here.</p>"""),
        ],
        "faq": [
            ("What percentage of revenue should a small business in Houston spend on marketing?",
             "Most small businesses in Houston and The Woodlands land between 5% and 10% of revenue, with established, referral-heavy businesses closer to 2% to 5% and new businesses or new locations at 10% or more in year one. Large-company surveys put the figure at 7.7% (Gartner, 2025) and 9.0% (The CMO Survey, 2026). Check any percentage against the customers you need and your cost per lead."),
            ("How much should a new business budget for marketing in its first year?",
             "Plan more than you will later, because nobody knows you yet and you have no reviews working for you. We usually suggest 10% to 20% of projected first-year revenue, or a fixed launch budget for the first 90 days, followed by a lower steady monthly amount. Put early money into your Google Business Profile, a few strong service pages and tight-radius ads near your location."),
            ("Does a marketing budget include agency fees and software?",
             "It should. A real budget includes media you pay Google or Meta, management fees, creative like photos and video, your website and the tools that track results, such as call tracking and a CRM. Owners who only budget for ad spend usually find themselves over budget by month three. Listing every line item up front also makes agency proposals easier to compare."),
            ("Should I spend the same amount on marketing every month?",
             "Usually not. Houston demand moves with the seasons: air conditioning and pool work peak in summer, roofing spikes after storms, and restaurants shift with holidays and rodeo season. Set an annual number, weight the months to match your demand, and hold back 10% to 15% as a reserve for weather spikes or a good opportunity. Avoid stopping completely, since restarts cost you learning time."),
            ("Is it better to spend a small marketing budget on Google or Facebook?",
             "For most local service businesses with a small budget, Google search, Local Services Ads and a well-kept Business Profile come first, because those people are already looking for what you sell and close faster. Facebook and Instagram work better for restaurants, retail, events and offers people don’t search for. Once the search side is steady, adding social usually lowers your overall cost per customer."),
        ],
        "figures": {
            "pct": {
                "type": "bars",
                "title": "Marketing as a share of revenue",
                "sub": "Our starting ranges for small businesses, next to large-company surveys",
                "items": [["Established, referral-heavy business", 3.5, "2-5%"], ["Growing, adding capacity", 8, "6-10%"], ["New business or location, year one", 15, "10-20%"], ["Large companies, Gartner 2025", 7.7, "7.7%"], ["Large companies, CMO Survey 2026", 9.0, "9.0%"]],
                "highlight": [1],
                "note": "First three rows are our rules of thumb, shown at their midpoints.",
                "alt": "Bar chart of small business marketing budget as a percent of revenue for Houston and The Woodlands businesses compared with Gartner and CMO Survey figures",
                "caption": f"Survey figures from {SRC['gartner']} and {SRC['cmos']}.",
            },
            "math": {
                "type": "funnel",
                "title": "Working backward from a revenue goal",
                "sub": "A plumbing company in Spring sizing its monthly ad budget",
                "stages": [["New-customer revenue goal", "$26,000"], ["Customers at $650 first ticket", "40"], ["Leads at a 50% booking rate", "80"], ["Media at $75 blended per lead", "$6,000"]],
                "note": "Illustrative example",
                "alt": "Funnel showing how a Houston small business turns a revenue goal into customers, leads and a monthly marketing budget",
                "caption": "Swap in your own first ticket, close rate and cost per lead. The close rate moves the answer most.",
            },
            "split": {
                "type": "compare",
                "title": "Rented reach vs. owned assets",
                "left": {"title": "Stops when you stop paying", "items": ["Google search ads", "Local Services Ads", "Facebook and Instagram ads", "Streaming TV and radio", "Direct mail drops"]},
                "right": {"title": "Keeps working after you pay", "items": ["Service and town pages that rank", "A steady stream of recent reviews", "A complete Google Business Profile", "Your past-customer email and text list", "Photos and video you own"]},
                "alt": "Comparison of paid marketing channels and owned marketing assets for a small business budget in Houston and The Woodlands",
                "caption": "Fund both. Paid gets leads this month; owned lowers what next year’s leads cost.",
            },
            "min": {
                "type": "stats",
                "title": "What $500 a month buys on Google search",
                "stats": [["$16.45", "average daily budget"], ["~60", "clicks at an $8.33 median click"], ["~5", "leads at an 8.05% conversion rate"]],
                "note": "Home and home improvement medians from WordStream/LocaliQ 2026. Houston categories like roofing often cost more.",
                "alt": "Stats showing what a 500 dollar monthly Google Ads budget buys for a Houston home services business",
                "caption": f"Math from {SRC['ws_short']} and Google’s 30.4-day monthly budget rule.",
            },
            "map": {
                "type": "map",
                "title": "Win nearby first, then widen",
                "sub": "A business near Research Forest starting with a $2,000 monthly budget",
                "highlight": ["The Woodlands", "Shenandoah", "Spring", "Conroe"],
                "note": "Illustrative example. Add Tomball, Magnolia or Humble once cost per customer is steady.",
                "alt": "Map of The Woodlands, Shenandoah, Spring and Conroe as a starting ad area for a small marketing budget near Houston",
                "caption": "Concentrated budgets win more auctions where your reviews and drive times are strongest.",
            },
            "season": {
                "type": "columns",
                "title": "A Houston budget follows the weather",
                "sub": "Monthly ad spend for an air conditioning company, as a share of its peak month",
                "labels": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
                "values": [55, 50, 65, 80, 95, 100, 100, 95, 80, 60, 50, 55],
                "highlight": [5, 6],
                "y_label": "% of peak",
                "note": "Illustrative example. Hold 10-15% in reserve for freezes and storms.",
                "alt": "Column chart of seasonal marketing budget weights for a Houston and The Woodlands air conditioning company",
                "caption": "Weight the months to demand, but don’t drop to zero in the slow ones.",
            },
            "review": {
                "type": "checklist",
                "title": "The monthly budget review",
                "sub": "Twenty minutes, same day every month",
                "items": ["Spend by channel vs. plan", "Qualified leads by channel", "New customers by channel", "Cost per new customer by channel", "Close rate this month vs. last", "Calls missed or unanswered", "Reserve used, and why", "One change to test next month"],
                "alt": "Checklist for a monthly marketing budget review for small businesses in Houston and The Woodlands",
                "caption": "Review monthly, move money quarterly.",
            },
        },
    },

    # ------------------------------------------------------------------ post 2: metrics field guide
    {
        "slug": "measure-marketing-success-metrics",
        "date": "2026-02-19",
        "modified": "2026-11-28",
        "title": "How to Measure Marketing Success: The Metrics That Matter for Houston Small Businesses",
        "seo_title": "How to Measure Marketing Success: Metrics That Matter",
        "desc": "The marketing metrics a Houston or The Woodlands small business should track, with formulas, where to find each one in GA4, Google Ads and your profile.",
        "category": "Strategy",
        "icons": ["Google Analytics", "Google Ads", "Tag Manager"],
        "art": "b4",
        "hero": "growth",
        "hero_alt": "Illustration of a rising chart for measuring marketing success and metrics for Houston and The Woodlands businesses",
        "related": ["track-form-submissions-phone-calls-ga4-google-ads", "call-tracking-which-ads-make-phone-ring", "set-a-marketing-budget-small-business"],
        "sections": [
            (None, f"""<p>If your monthly marketing report runs past one page, something in it is probably hiding.</p>
<p>Most reports we see from owners around Houston and The Woodlands are long. Impressions, reach, engagement rate, sessions, average position, follower growth. All real numbers. Almost none of them answer the question the owner is actually asking, which is whether the money came back.</p>
<p><b>The short answer:</b> measure marketing success by qualified leads, cost per qualified lead, lead-to-customer close rate, cost per new customer, and the gross profit those customers bring in. Everything else, from clicks to followers, explains why those numbers moved. Track them by channel, every month.</p>
<p>This guide gives each metric a formula, a place to find it, and a sign it’s going wrong. If you haven’t set a budget yet, start with our {L(BUDGET, 'budget worksheet')}. If you want the return math, it’s in {L(PAYS, 'marketing that pays for itself')}.</p>
<!--fig:ladder-->"""),

            ("What are the most important marketing metrics for a small business?", f"""<p>Think of your numbers as a ladder. The bottom rungs are cheap to move and easy to fake. The top rungs pay the bills.</p>
<p>Clicks and impressions sit at the bottom. They tell you an ad is being seen. Leads sit in the middle. Customers and profit sit at the top, and they’re the only rungs your accountant cares about.</p>
<p>A campaign can look great on one rung and fail on the next. Picture a Facebook lead form for a med spa in Sugar Land that brings in 140 leads at $18 each. Lovely. Then the front desk reaches 40 of them, books 12 and sees 7. Your cost per lead was $18; your cost per patient was closer to $360. Only one of those numbers belongs in the decision.</p>
<!--fig:vanity-->"""),

            ("The metric cards: formula, where to find it, what bad looks like", f"""<p>Seven numbers. Learn these and you can read any agency report, including ours.</p>
<p><b>1. Qualified leads.</b> A lead is a call, form, booking or message from someone who could plausibly buy. A qualified lead is one your team would want to call back. Exclude vendors, job seekers, spam and existing customers calling about something else. Bad sign: lead count up, sales flat.</p>
<p><b>2. Cost per qualified lead.</b> Spend on a channel divided by its qualified leads. For context, {SRC['ws']} put the median cost per lead from Google search at $66.69 across industries, $72.97 for dentists and $30.57 for restaurants. Bad sign: you only know the blended number, not the number per channel.</p>
<p><b>3. Close rate.</b> New customers divided by qualified leads. This one usually lives in a CRM, a booking system or a spreadsheet at the front desk. It’s also the number that changes when the phone isn’t answered fast; our {L('/blog/speed-to-lead-response-time-follow-up-crm/', 'speed-to-lead guide')} has the follow-up side. Bad sign: nobody can tell you what it was last month.</p>
<p><b>4. Cost per new customer (CAC).</b> Channel spend plus its share of management and creative, divided by new customers from that channel. This is the number to compare channels with. Bad sign: the cheapest-lead channel and the cheapest-customer channel are different, and you’re funding the first one.</p>
<p><b>5. Gross profit per customer, first sale and 12 months.</b> Revenue minus the direct cost of delivering it. Use gross profit, not revenue, because a $1,000 job with $600 in parts and labor only gives you $400 to pay for marketing. Bad sign: ROI reports built on revenue.</p>
<p><b>6. Website conversion rate.</b> Leads divided by visits, ideally on each landing page. The 2026 benchmark median for Google Ads traffic was 8.18%. A page converting at 2% is costing you three or four times what a decent one would. Bad sign: all your ads point at the homepage.</p>
<p><b>7. Review velocity and rating.</b> New Google reviews per month and your average over the last 90 days. {SRC['bl']} found 74% of consumers only care about reviews from the last three months, and 68% will only use a business with four stars or more. Reviews move your close rate and your Maps ranking at the same time. Bad sign: your newest review is from spring.</p>
<!--fig:customer-->"""),

            ("Where do you find each number?", f"""<p>Most of these live in four places. Here’s the cheat sheet, with menu paths as they stand in late 2026.</p>
<div class="bp-tbl"><table>
<thead><tr><th>Metric</th><th>Formula</th><th>Where it lives</th><th>How often</th></tr></thead>
<tbody>
<tr><td>Qualified leads</td><td>Calls, forms, bookings minus junk</td><td>Call tracking dashboard plus CRM; Google Ads: Goals, then Conversions, then Summary</td><td>Weekly</td></tr>
<tr><td>Cost per qualified lead</td><td>Channel spend ÷ qualified leads</td><td>Google Ads and Meta Ads Manager for spend; CRM for the count</td><td>Monthly</td></tr>
<tr><td>Close rate</td><td>New customers ÷ qualified leads</td><td>CRM, booking software or a shared spreadsheet</td><td>Monthly</td></tr>
<tr><td>Cost per new customer</td><td>All channel costs ÷ new customers</td><td>Spreadsheet joining ad spend and CRM sales</td><td>Monthly</td></tr>
<tr><td>Gross profit per customer</td><td>Revenue minus direct costs</td><td>Accounting software, by customer or job</td><td>Quarterly</td></tr>
<tr><td>Landing page conversion rate</td><td>Key events ÷ sessions</td><td>GA4: Reports, then Engagement, then Landing page</td><td>Monthly</td></tr>
<tr><td>Profile calls, directions, website clicks</td><td>Counts</td><td>Search your business on Google, then Performance</td><td>Monthly</td></tr>
<tr><td>Review velocity</td><td>New reviews per month</td><td>Business Profile, Reviews</td><td>Monthly</td></tr>
</tbody></table></div>
<p>A few setup notes that trip people up.</p>
<p><b>GA4 calls them key events now.</b> Per {SRC['keyev']}, a key event is an action that matters to your business, and a conversion is a key event you use in Google Ads to measure and bid. Mark your form submits, calls and bookings under Admin, Data display, Events. Then check the retention setting under Admin, Data collection and modification, Data retention. Per {SRC['retention']}, user and event data can be kept 2 or 14 months, and the setting only limits explorations and funnel reports. Pick 14.</p>
<p><b>Profile numbers count taps, not customers.</b> {SRC['gbp']} defines calls as taps on the call button and counts views as unique people, once per day. Useful for trends, but a tap isn’t a conversation. Use a tracked number on the profile’s website link and call tracking to see what happened next.</p>
<p>Our step-by-step for wiring forms and calls into GA4 and Google Ads is {L('/blog/track-form-submissions-phone-calls-ga4-google-ads/', 'here')}.</p>"""),

            ("How do you set up marketing tracking in a week?", f"""<p>You don’t need an analyst. You need five things done in order.</p>
<!--fig:setup-->
<p>Day one is call tracking, because phone calls are still how most Houston service businesses get booked. One number per channel, recorded, with a minimum call length so a 12-second wrong number doesn’t count as a lead. Days two and three are key events in GA4 and conversion actions in Google Ads, with a test form and test call to prove they fire. Day four is UTM tags on every Meta, email and Business Profile link, so GA4 can tell them apart. Day five is a field in your CRM or booking tool for the original source, filled in for every new lead.</p>
<p>Then, when you’re ready, close the loop. With {SRC['ecl']}, Google Ads takes hashed contact details from your form and matches them later to the customers you mark as sold, so bidding learns which leads turn into revenue. Google moved those uploads to its Data Manager API starting June 15, 2026, so if your CRM integration was set up before then, check that it still runs.</p>"""),

            ("Which attribution model should a small business use?", f"""<p>The one your ad platforms already use, read with some suspicion.</p>
<p>{SRC['attr']} in 2023. Google Ads and GA4 now default to data-driven attribution, with last click as the other option. That’s fine for a small business. You don’t have the volume for fancy modeling anyway.</p>
<p>The suspicion is about overlap. Google and Meta both claim credit for the same customer when that customer saw an Instagram ad on Tuesday and searched your name on Thursday. Add up the conversions each platform reports and you’ll often get more customers than you actually had. Meta is also narrowing what it reports through its API; per {SRC['meta_api']}, the 7-day and 28-day view-through windows stopped returning data on January 12, 2026, which changed some third-party dashboards overnight.</p>
<p>Don’t expect the numbers to match perfectly, even with good tracking. Phone calls from the Business Profile, word of mouth, a truck wrap someone saw on Woodlands Parkway and a spouse who did the research all hide in the gaps. That’s normal. You’re looking for direction and size, not to the penny.</p>
<p>The practical fix is a monthly sanity check against your CRM. Count actual new customers by the source you recorded. If platforms claim 60 and your CRM says 38, believe the CRM and adjust what each channel gets credit for. Asking “how did you hear about us?” at booking still earns its keep.</p>"""),

            ("Measuring marketing by ZIP code, not just by channel", f"""<p>Houston is big enough that the where matters as much as the how. A lead from Kingwood and a lead from Katy aren’t the same if your trucks live in Conroe.</p>
<!--fig:zips-->
<p>Add ZIP code or neighborhood to every lead record. After a quarter, sort new customers by area. You’ll usually find two or three areas producing most of the profitable work and a few producing calls you can’t serve well. Tighten location targeting in Google Ads and Meta to match, and build town pages for the areas that win. Our {L('/blog/power-of-local-landing-pages/', 'local landing pages guide')} shows what those pages need.</p>"""),

            ("A one-page marketing scorecard you can copy", f"""<p>Here’s what we’d put on the single page an owner reads each month. Five numbers, last month next to the month before, by channel.</p>
<!--fig:scorecard-->
<p>Notice what isn’t there. Impressions, reach, followers and average position belong in the appendix your marketer uses to explain the five numbers. They’re diagnostic. If cost per customer jumped, the appendix tells you whether clicks got pricier or the landing page broke.</p>
<p>Leading indicators help between monthly reviews. If calls answered within five minutes drop, close rate will follow in a few weeks. If new reviews stall, Maps calls usually soften after. Watching those two gives you time to fix things before the scorecard shows it.</p>
<p>Then a short weekly habit keeps small problems from becoming expensive months.</p>
<!--fig:weekly-->"""),

            ("What should a marketing report from an agency include?", f"""<p>Whoever runs your marketing, the monthly report should answer five questions in plain English before it shows a single chart.</p>
<p>What did we spend, by channel? How many qualified leads did each channel produce, and what did they cost? How many became customers? What did a new customer cost, compared with last month and the same month last year? And what are we changing next month, and why?</p>
<p>Year-over-year matters more in Houston than people expect. A pool builder’s January will always look worse than its April, and an HVAC company’s October will always look worse than its July. Comparing to the same month last year takes the weather out of the argument.</p>
<p>If a report leads with impressions or “engagement,” ask for the five answers. If nobody can give them, that tells you something. Our list of {L('/blog/signs-your-marketing-agency-isnt-working/', 'signs your marketing agency isn’t working')} goes further.</p>
<p>One more thing worth asking for: the raw search terms and the call recordings. You don’t need to read them every month, but whoever runs the account should, and you should be able to spot-check them any time. A report built from data you can’t see is a report you have to take on faith.</p>"""),

            ("Measurement mistakes we see in Houston and The Woodlands", f"""<p><b>Judging a campaign at 30 days when your sales cycle is 90.</b> Roofing insurance claims, custom pools and orthodontics take weeks to close. Measure on the cycle you actually have.</p>
<p><b>Counting existing customers as marketing wins.</b> Somebody who’s been coming to you for six years and searched your name to find the phone number isn’t a new customer from Google Ads.</p>
<p><b>Trusting form fills from Meta lead forms without checking.</b> They’re cheap for a reason; our {L('/blog/facebook-lead-ads-bad-leads-fix-quality/', 'post on bad Facebook leads')} has the fixes.</p>
<p><b>Ignoring spam.</b> Fake form fills and bot clicks inflate lead counts. Our {L('/blog/google-ads-click-fraud-spam-leads/', 'click fraud guide')} covers how to filter them.</p>
<p><b>No baseline.</b> Write down this month’s five numbers before you change anything. Without a before, you can’t prove an after.</p>
<p>If your reports are long and you still can’t say what a customer costs, a senior strategist on our team can build a measurement plan around your business. Just <a href="/contact/">get in touch</a>.</p>"""),
        ],
        "faq": [
            ("What is a good cost per lead for a small business in Houston?",
             "It depends on your category and what a customer is worth. The 2026 national median from Google search ads was $66.69 per lead, about $91 for home improvement, $73 for dentists and $31 for restaurants. Competitive Houston categories like roofing and personal injury often run higher. A good cost per lead is one where cost per new customer stays well below the gross profit that customer brings in."),
            ("How do I know which marketing channel is bringing in customers?",
             "Give each channel its own tracked phone number, tag every link with UTM parameters, and record the original source on every lead in your CRM or booking tool. Then each month count actual new customers by source, not just leads. Compare that count with what Google Ads and Meta report, since both platforms often claim credit for the same person. Your CRM count is the one to trust."),
            ("What is the difference between ROI and ROAS in marketing?",
             "ROAS is revenue divided by ad spend, so $5,000 in sales from $1,000 in ads is a 5x ROAS. ROI subtracts costs and uses profit: if those sales carried $2,000 in gross profit and you spent $1,000 on ads plus $500 on management, ROI is 33%. ROAS is handy inside ad platforms; ROI tells you whether the business actually made money."),
            ("How long should I wait before judging if marketing is working?",
             "Give paid search and Local Services Ads 60 to 90 days, and judge on cost per new customer rather than early lead counts. Meta prospecting campaigns often need a similar stretch plus several rounds of creative. SEO usually takes six months or more to show in leads. If your sales cycle is long, as with pools, roofing claims or custom builds, measure over that full cycle."),
            ("Do I need Google Analytics 4 if I already see results in Google Ads?",
             "Yes, if you run more than one channel. Google Ads only reports on Google Ads. GA4 shows how visitors from Meta, email, your Business Profile and organic search behave on your site and which pages turn them into leads. Set up key events for forms, calls and bookings, set data retention to 14 months, and link GA4 to Google Ads so both use the same conversions."),
        ],
        "figures": {
            "ladder": {
                "type": "funnel",
                "title": "The marketing metric ladder",
                "sub": "Lower rungs explain; upper rungs decide",
                "stages": [["Impressions, reach, clicks", "Activity"], ["Calls, forms, bookings", "Leads"], ["Leads your team would call back", "Qualified"], ["Paying new customers", "Customers"], ["Gross profit from them", "Profit"]],
                "alt": "Funnel of marketing metrics from clicks to leads, customers and profit for Houston and The Woodlands small businesses",
                "caption": "Report the top three rungs. Keep the bottom two for diagnosis.",
            },
            "vanity": {
                "type": "compare",
                "title": "Vanity metrics vs. decision metrics",
                "left": {"title": "Feel good, decide little", "items": ["Impressions and reach", "Followers and likes", "Click-through rate alone", "Total leads, unfiltered", "Revenue “influenced” by ads"]},
                "right": {"title": "Change what you fund", "items": ["Qualified leads by channel", "Cost per qualified lead", "Lead-to-customer close rate", "Cost per new customer", "Gross profit per new customer"]},
                "alt": "Comparison of vanity marketing metrics and decision metrics for measuring marketing success in Houston",
                "caption": "If a number can’t change where next month’s budget goes, move it to the appendix.",
            },
            "customer": {
                "type": "bars",
                "title": "The cheapest lead isn’t the cheapest customer",
                "sub": "Cost per new customer by channel for one service business",
                "items": [["Meta lead form: $30 lead, 8% close", 375, "$375"], ["Google search: $90 lead, 35% close", 257, "$257"], ["Local Services Ads: $60 lead, 40% close", 150, "$150"]],
                "highlight": [2],
                "note": "Illustrative example. Cost per customer = cost per lead ÷ close rate.",
                "alt": "Bar chart comparing cost per lead and cost per new customer across Meta, Google search and Local Services Ads for a Houston business",
                "caption": "Fund channels by cost per customer. Cost per lead alone points you the wrong way.",
            },
            "setup": {
                "type": "steps",
                "title": "Marketing tracking in five working days",
                "sub": "In the order we’d do it",
                "steps": [["Call tracking", "One recorded number per channel, minimum call length set."], ["GA4 key events", "Forms, calls and bookings marked, retention at 14 months."], ["Google Ads conversions", "Imported or tagged, tested with a real form and call."], ["UTM tags", "On Meta, email, Business Profile and QR code links."], ["Source in the CRM", "Original source and ZIP code on every new lead."]],
                "alt": "Five steps to set up marketing tracking with call tracking, GA4 and Google Ads for a small business in The Woodlands or Houston",
                "caption": "Close the loop later with enhanced conversions for leads.",
            },
            "zips": {
                "type": "map",
                "title": "Sort new customers by area, not just channel",
                "sub": "Where profitable work came from for a Conroe-based service company",
                "highlight": ["Conroe", "The Woodlands", "Willis", "Montgomery"],
                "note": "Illustrative example. Calls from Katy and Pearland cost the same but rarely booked.",
                "alt": "Map of Conroe, The Woodlands, Willis and Montgomery showing where marketing leads turned into customers for a Houston-area business",
                "caption": "Tighten ad targeting to the areas that close, and build pages for them.",
            },
            "scorecard": {
                "type": "stats",
                "title": "The one-page scorecard",
                "stats": [["212", "qualified leads"], ["38%", "lead-to-customer rate"], ["$214", "cost per new customer"], ["14", "new Google reviews"]],
                "note": "Illustrative example. Show each by channel, with last month beside it.",
                "alt": "Example marketing scorecard with qualified leads, close rate, cost per customer and reviews for a Houston small business",
                "caption": "Five numbers an owner can read in a minute. Add gross profit per customer each quarter.",
            },
            "weekly": {
                "type": "checklist",
                "title": "The 15-minute weekly check",
                "sub": "Catch problems before they become a bad month",
                "items": ["Tracking still firing on forms and calls", "Missed or unanswered calls", "Search terms report for junk queries", "Spam or duplicate form fills", "Lead response time this week", "New reviews and any to reply to"],
                "alt": "Weekly marketing tracking checklist for small businesses in Houston and The Woodlands",
                "caption": "Broken tracking is the most common reason a good month looks bad.",
            },
        },
    },

    # ------------------------------------------------------------------ post 3: ROI and payback
    {
        "slug": "marketing-that-pays-for-itself",
        "date": "2026-01-29",
        "modified": "2026-11-28",
        "title": "Marketing That Pays for Itself: ROI and Payback Math for Houston Businesses",
        "seo_title": "Marketing That Pays for Itself: ROI and Payback Math",
        "desc": "When does marketing pay for itself? Break-even ROAS, maximum cost per customer and payback periods, with worked examples for Houston and The Woodlands.",
        "category": "Strategy",
        "icons": ["Google Ads", "HubSpot", "Google Analytics"],
        "art": "b6",
        "hero": "scale",
        "hero_alt": "Illustration of a balance scale for marketing ROI and payback for businesses in Houston and The Woodlands",
        "related": ["understanding-cost-per-lead", "set-a-marketing-budget-small-business", "measure-marketing-success-metrics"],
        "sections": [
            (None, f"""<p>Most marketing doesn’t pay for itself in the first month. That’s fine, as long as you know which month it does.</p>
<p>Owners in Houston and The Woodlands usually ask the question two ways. “Is this worth it?” and “How long until I get my money back?” Both have math behind them, and the math is simpler than most agency decks make it look.</p>
<p><b>The short answer:</b> marketing pays for itself when the gross profit from the new customers it brings in is larger than everything you spent to win them, within a payback window your cash flow can handle. You need three numbers: gross margin, what a customer buys over a year, and your cost per new customer.</p>
<p>Below are the formulas, three worked examples, a way to test whether ads are really causing the sales, and the cases where marketing can’t pay for itself yet. For sizing the budget first, see our {L(BUDGET, 'budget worksheet')}; for tracking the inputs, our {L(METRICS, 'marketing metrics guide')}.</p>
<!--fig:breakeven-->"""),

            ("How do you calculate marketing ROI for a small business?", f"""<p>Use profit, not revenue. That one change fixes most bad ROI math.</p>
<p><b>Marketing ROI</b> = (gross profit from new customers − total marketing cost) ÷ total marketing cost.</p>
<p>Total marketing cost means ad spend plus management, creative and tools. Gross profit means revenue minus the direct cost of delivering the work: parts, materials, technician or hygienist time, food cost.</p>
<p>Say you spent $6,000 on ads and $1,500 on management in a month, and the new customers from that month bought $30,000 of work at a 40% gross margin. Gross profit is $12,000. ROI is ($12,000 − $7,500) ÷ $7,500, or 60%. On revenue the same month looks like a 4x return, which sounds better and tells you less.</p>
<p><b>ROAS</b> (return on ad spend) is revenue divided by ad spend, and it’s what Google Ads and Meta report. It’s useful inside the platforms. Just know your <b>break-even ROAS</b>: one divided by your gross margin. At a 40% margin, you need $2.50 of revenue for every ad dollar just to break even on the media, before management.</p>
<div class="bp-tbl"><table>
<thead><tr><th>Gross margin</th><th>Break-even ROAS (media only)</th><th>Typical of</th></tr></thead>
<tbody>
<tr><td>70%</td><td>1.4x</td><td>Many professional services, some med spa treatments</td></tr>
<tr><td>50%</td><td>2.0x</td><td>Plenty of home service repair work</td></tr>
<tr><td>40%</td><td>2.5x</td><td>Installs and replacements with big equipment costs</td></tr>
<tr><td>30%</td><td>3.3x</td><td>Restaurants after food and labor, some retail</td></tr>
<tr><td>20%</td><td>5.0x</td><td>Thin-margin retail and resale</td></tr>
</tbody></table></div>
<p>The “typical of” column is our experience, and your own books beat it. The point is that a 3x ROAS a vendor celebrates can lose money for a business with a 30% margin.</p>"""),

            ("What is the most you can pay for a new customer?", f"""<p>This is the number that decides how aggressive you can be. We call it your maximum cost per customer.</p>
<!--fig:maxcac-->
<p>Start with gross profit from a typical new customer over 12 months, including repeat visits and plan renewals. Subtract the profit you want to keep. What’s left is the most you can spend to win that customer and still be happy.</p>
<p>Twelve months is a deliberate choice. Lifetime value over five or ten years is real, but it lets you justify almost any spend, and few small businesses have the cash to wait that long. Use 12 months for decisions and lifetime value for the optimistic case.</p>
<p>Then compare. If your maximum is $500 and Google search is delivering customers at $260, you’re underspending. If Meta is at $620, fix it or cut it. Our {L('/blog/understanding-cost-per-lead/', 'cost per lead guide')} explains why cost per customer, not per lead, belongs in this comparison.</p>"""),

            ("Three worked examples from around Houston", f"""<p>These are illustrative businesses with round numbers, not clients. Swap in your own.</p>
<div class="bp-tbl"><table>
<thead><tr><th></th><th>AC company, Conroe</th><th>Family dental, Sugar Land</th><th>Restaurant, The Woodlands</th></tr></thead>
<tbody>
<tr><td>First-sale revenue</td><td>$350 repair</td><td>$450 first visit</td><td>$60 first visit</td></tr>
<tr><td>12-month revenue per new customer</td><td>$900 (repair plus maintenance plan)</td><td>$1,200</td><td>$300 (five visits)</td></tr>
<tr><td>Gross margin</td><td>50%</td><td>60%</td><td>30%</td></tr>
<tr><td>12-month gross profit</td><td>$450</td><td>$720</td><td>$90</td></tr>
<tr><td>Maximum cost per customer (keep half)</td><td>$225</td><td>$360</td><td>$45</td></tr>
<tr><td>What that implies</td><td>Search and LSA can work; the maintenance plan is what makes it pay</td><td>Room for Google search, Meta and a strong review program</td><td>Paid search for “restaurants near me” is tough; email, social and events carry more</td></tr>
</tbody></table></div>
<p>Notice the AC company. On the first repair alone, $175 of gross profit wouldn’t cover much paid search in a hot Houston July. The maintenance plan turns a breakeven channel into a profitable one. That’s often the real lever: not cheaper clicks, but a second sale.</p>
<p>The dental office has the most room. A new patient who stays for cleanings, X-rays and the occasional crown is worth enough that several channels can pay for themselves at once, which is why dental marketing in Sugar Land and Katy is so crowded.</p>
<p>The restaurant tells the opposite story. At $45 per new regular, broad paid search rarely pays back. Getting a first-time diner to come back a second time is worth more than another round of ads.</p>"""),

            ("Can paid search pay for itself in a Houston category?", f"""<p>Run the benchmark numbers against your ceiling before you spend a dollar. It takes five minutes.</p>
<p>{SRC['ws']} put the median cost per lead from Google search at $90.92 for home and home improvement, $72.97 for dentists and $30.57 for restaurants, from campaigns running April 2025 through March 2026. Divide by your close rate to get a rough cost per customer.</p>
<p>The AC company booking 40% of its calls is looking at about $227 per customer from search. Its ceiling was $225. That’s right at the line, which matches what many HVAC owners in Montgomery County feel in July: busy, and not sure the ads are making money. Lift the close rate to 50% with faster answering and the cost per customer drops to about $182. Now it works.</p>
<p>The dental office closing 50% of new-patient calls lands near $146 per patient against a $360 ceiling. Plenty of room to grow, and probably underspending.</p>
<p>The restaurant converting a third of its “leads” (reservations, calls, direction taps) lands near $92 per new guest against a $45 ceiling. Paid search for generic restaurant terms won’t pay back unless the second and third visits happen.</p>
<p>Benchmarks are national medians. Competitive Houston categories often run above them; our {L('/blog/google-ads-cost-per-click-houston-benchmarks/', 'Houston cost-per-click benchmarks')} break that down by industry.</p>"""),

            ("How long does it take for marketing to pay for itself?", f"""<p>Long enough that you should plan the cash before you start.</p>
<p>The payback period is the number of months until the gross profit from a month’s new customers covers what you spent to get them. For a one-and-done service, payback is immediate or never. For anything with repeat visits or memberships, it builds.</p>
<!--fig:payback-->
<p>Plan the gap in cash, not hope. Multiply your monthly spend by the months to payback and make sure the business can carry that amount without flinching. A $6,000-a-month program that pays back in month four needs roughly $18,000 to $24,000 of patience before the first month’s customers have covered their cost. If that number makes you nervous, start smaller and tighter, prove the payback, then scale.</p>
<p>For Google Ads, {SRC['planner']} can forecast how clicks and conversions change at different spend levels once a campaign has some conversion history and a stable bid strategy. Treat it as a starting estimate. It doesn’t know your close rate or your margins.</p>
<p>Channels differ too. Here’s how long each one has tended to take to pay back in accounts we’ve run, with lots of variation by category and by how good the follow-up is.</p>
<!--fig:channels-->
<p>Search and Local Services Ads catch people who are ready, so they pay back quickest. SEO and website rebuilds are slow to pay back and then cheap to keep running, which is why they still belong in the budget. Our {L('/blog/seo-cost-houston-the-woodlands/', 'SEO cost guide')} covers what that wait looks like in Houston.</p>"""),

            ("Is the marketing actually causing the sales?", f"""<p>This is the question most ROI reports skip. Some of the customers your ads “won” would have found you anyway.</p>
<p>Branded search is the usual culprit. Someone who already knows you searches your name, clicks your ad and books. The ad gets credit; the referral from their neighbor did the work. Branded campaigns are cheap and often worth running defensively, but report them separately and don’t let them pad your ROI.</p>
<p>Existing customers are the other one. Google’s {SRC['ncag']} let you tell Google Ads who your current customers are, with a customer list and the Google tag, and then either bid higher for new customers or only bid for them. For lead generation, Google suggests the new-customer-only mode with a separate campaign for existing customers.</p>
<p>The cleanest test a small business can run is a geographic holdout. Pick look-alike areas, turn ads on in some and leave them off in others for eight weeks or so, and compare new customers per household.</p>
<!--fig:holdout-->
<p>It isn’t a lab experiment. Houston areas differ, and a storm in one ZIP code can swamp the result. But if new customers jump in the ads-on towns and sit flat in the others, you have much better evidence than any platform report can give you.</p>"""),

            ("Paid ROI vs. compounding ROI", f"""<p>Ads rent attention. Some marketing builds something you keep, and its ROI keeps climbing after the invoice is paid.</p>
<p>A service page that ranks for “water heater repair The Woodlands” keeps producing calls for years. Two hundred recent Google reviews lift close rates on every channel at once; per {SRC['bl']}, 31% of consumers will only use a business with 4.5 stars or more. A past-customer list lets you fill a slow February for the cost of an email.</p>
<!--fig:looks-->
<p>So when you judge ROI, judge paid channels month by month, and owned assets over a year or more. Cutting the owned side because it didn’t pay back in 30 days is how businesses end up renting all their growth. Our {L('/blog/google-business-profile-number-one-asset/', 'Business Profile guide')} covers the cheapest owned asset most local businesses have.</p>"""),

            ("Teach the ad platforms what a profitable customer looks like", f"""<p>Google Ads and Meta optimize toward whatever you tell them is a conversion. Tell them every form fill counts the same and they’ll find you cheap form fills, including the junk ones.</p>
<p>The fix is to send back what happened after the lead. With {SRC['ecl']}, your Google tag captures hashed contact details when someone submits a form, and later you upload the leads that became customers, ideally with a value. Google matches them and starts bidding toward people who look like your buyers instead of your browsers. Google moved those uploads to its Data Manager API on June 15, 2026, so check older CRM integrations.</p>
<p>In GA4, mark only the actions that matter as key events, per {SRC['keyev']}, and keep newsletter sign-ups or page scrolls out of your Google Ads conversion goals. If you sell different services with very different margins, give them different conversion values. A $9,000 system replacement and a $99 tune-up shouldn’t count as the same win.</p>
<p>Done well, this is the closest thing to a shortcut in paid media. Your ROI improves because the platform is finally aiming at the right target.</p>"""),

            ("When marketing can’t pay for itself (yet)", f"""<p>Sometimes the honest answer is that more marketing won’t help until something else changes.</p>
<!--fig:blockers-->
<p>If you’re booked three weeks out, more leads mean longer waits and worse reviews. If half your calls go to voicemail, fix intake first; a lead that waits two hours has often already called the next company on the list. If your price is well above competitors with nothing to show for it, ads only introduce more people to the gap. And if you don’t know your close rate or margin, you can’t calculate any of this, so start there.</p>
<p>How we work at First Byte follows the same order. We start with the result you want, work back to the smallest set of channels that can reach it at a cost per customer you can afford, and measure the whole thing in gross profit. If that sounds like the conversation you want to have, tell us about your business and goals and a senior strategist will build a plan around them. <a href="/contact/">Get in touch</a> when you’re ready.</p>"""),
        ],
        "faq": [
            ("What is a good marketing ROI for a small business in Houston?",
             "Any ROI above zero on gross profit means marketing paid for itself, but most owners want more cushion. We like to see paid channels return at least $1.50 to $2 of gross profit for every marketing dollar over 12 months, after management fees. Rules like 3:1 or 5:1 are usually quoted on revenue and ignore margin, so convert them using your own gross margin first."),
            ("How do I calculate break-even ROAS for my business?",
             "Divide one by your gross margin. At a 50% margin, break-even ROAS is 2.0, meaning you need $2 in revenue per ad dollar to cover media. At 30% it’s about 3.3, and at 20% it’s 5.0. That covers ad spend only, so add management, creative and tools to your costs before you decide a campaign is profitable."),
            ("How long should it take for Google Ads to pay for itself?",
             "For most local service businesses, paid search and Local Services Ads should be paying back within one to three months once tracking and targeting are set up, because they reach people already looking to buy. The first month often runs at a loss while bidding learns. Businesses with long sales cycles, like pool builders or roofers working insurance claims, should measure over the full cycle."),
            ("Is customer lifetime value or first-sale profit better for setting ad budgets?",
             "Use 12-month gross profit for day-to-day decisions. First-sale profit alone undervalues businesses with repeat customers or service plans, and full lifetime value can justify spending you can’t afford to wait on. Twelve months captures repeat visits and renewals while keeping cash flow realistic. Keep lifetime value as the optimistic case when you consider a bigger push."),
            ("How can a small business tell if ads are actually bringing in new customers?",
             "Report branded search and existing customers separately, then run a simple geographic holdout. Turn ads on in a few areas, leave look-alike areas off for about eight weeks, and compare new customers per household. Tools like Google Ads customer acquisition goals also let you tell Google who your current customers are, so it can bid only or mostly for new ones."),
        ],
        "figures": {
            "breakeven": {
                "type": "stats",
                "title": "Break-even ROAS by gross margin",
                "stats": [["1.4x", "at a 70% margin"], ["2.0x", "at a 50% margin"], ["3.3x", "at a 30% margin"], ["5.0x", "at a 20% margin"]],
                "note": "Break-even ROAS = 1 ÷ gross margin. Covers ad spend only, before management fees.",
                "alt": "Stats showing break-even return on ad spend at different gross margins for Houston and The Woodlands businesses",
                "caption": "The lower your margin, the higher the ROAS you need just to stand still.",
            },
            "maxcac": {
                "type": "steps",
                "title": "Find your maximum cost per customer",
                "sub": "The ceiling for what a new customer can cost",
                "steps": [["12-month revenue", "What a typical new customer buys in their first year."], ["Gross profit", "Multiply by your gross margin."], ["Keep your share", "Decide what profit you want left over, often half."], ["Your ceiling", "The rest is the most you can pay to win them."], ["Compare channels", "Fund channels below it, fix or cut those above it."]],
                "alt": "Five steps to calculate maximum customer acquisition cost for a small business in Houston or The Woodlands",
                "caption": "Recalculate after a price change or a new service plan.",
            },
            "payback": {
                "type": "columns",
                "title": "When one month of marketing pays back",
                "sub": "Cumulative gross profit from a month’s new customers, as a share of that month’s spend",
                "labels": ["M1", "M2", "M3", "M4", "M5", "M6"],
                "values": [35, 48, 61, 74, 87, 100],
                "highlight": [5],
                "y_label": "% recovered",
                "note": "Illustrative example: a service business with a maintenance plan, paying back in month six.",
                "alt": "Column chart of marketing payback period by month for a Houston service business with repeat customers",
                "caption": "Plan your cash for the months before the line reaches 100%.",
            },
            "channels": {
                "type": "bars",
                "title": "Typical months to pay back, by channel",
                "sub": "Midpoints of ranges from accounts we’ve run",
                "items": [["Google search and Local Services Ads", 2, "1-3 mo"], ["Meta retargeting", 1.5, "1-2 mo"], ["Meta prospecting", 4, "2-6 mo"], ["Review program", 2, "1-3 mo"], ["SEO and local SEO", 9, "6-12 mo"], ["Website rebuild", 12, "6-18 mo"]],
                "highlight": [0],
                "note": "Illustrative. Varies a lot by category, close rate and follow-up speed.",
                "alt": "Bar chart of typical marketing payback periods by channel for small businesses in Houston and The Woodlands",
                "caption": "Slow-payback channels are often the cheapest to keep running once they pay.",
            },
            "holdout": {
                "type": "map",
                "title": "A simple geographic holdout test",
                "sub": "Ads on in the highlighted areas; look-alikes Magnolia, Humble and Kingwood held out",
                "highlight": ["Spring", "Tomball", "Cypress"],
                "note": "Illustrative example. Run about eight weeks and compare new customers per household.",
                "alt": "Map of a geographic holdout test for marketing ROI with ads in Spring, Tomball and Cypress near Houston",
                "caption": "Not a lab test, but far better evidence than platform-reported conversions.",
            },
            "looks": {
                "type": "compare",
                "title": "Looks like it pays vs. actually pays",
                "left": {"title": "Looks like it pays", "items": ["ROI calculated on revenue", "Branded searches counted as new", "Repeat customers counted as wins", "Platform conversions added together", "Management fees left out"]},
                "right": {"title": "Actually pays", "items": ["ROI calculated on gross profit", "Branded search reported separately", "Only new customers counted", "CRM count of actual customers", "All marketing costs included"]},
                "alt": "Comparison of misleading and accurate ways to measure if marketing pays for itself for Houston businesses",
                "caption": "Run your numbers the right-hand way before deciding to spend more.",
            },
            "blockers": {
                "type": "checklist",
                "title": "Fix these before spending more",
                "sub": "Signs more marketing won’t pay back yet",
                "items": ["Booked out for weeks already", "Calls going to voicemail", "No idea of your close rate", "No idea of your gross margin", "Price far above peers with no proof why", "Few or old Google reviews", "Ads pointing at the homepage", "No follow-up on leads that don’t book"],
                "alt": "Checklist of problems that stop marketing from paying for itself for small businesses in The Woodlands and Houston",
                "caption": "Most of these cost less to fix than a month of ads.",
            },
        },
    },
]
