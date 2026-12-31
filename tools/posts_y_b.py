"""Batch 25 (module y_b): three posts on where leads come from and what a small business should pay for.

1. lead-generation-for-service-businesses: a lead-source scorecard (cost, quality, speed, control) across ten
   sources, with a table and a mix by business stage.
2. brand-awareness-vs-lead-generation: the case for each side, what the research says, then a verdict by stage.
3. customer-journey-map-small-business: a worked journey map for one hypothetical Houston customer, then a blank
   template.

Research: WordStream by LocaliQ 2026 Google Ads benchmarks (13,474 US search campaigns, April 1, 2025 to March 31,
2026; average CPC $5.42, conversion rate 8.18%, cost per lead $66.69, the first overall CPL decline in five years;
Home & Home Improvement CPL $90.92; Dentists & Dental Services CPL $72.97; figures are medians). Google Local Services
Ads help, "How leads work" (charged leads: answered calls, missed business-hours calls over 20 seconds, messages,
voicemails, booking requests; prices vary by location, job type, lead type and bidding mode; automatic credits for
leads judged invalid over a 30-day assessment). BrightLocal Local Consumer Review Survey 2026 (1,002 US adults; 97%
read reviews for local businesses; 41% always do; 68% will only use a business with 4+ stars; 47% won't use one with
fewer than 20 reviews; 49% trust online reviews as much as personal recommendations; after positive reviews 54% visit
the website, 20% contact the business; Google's share of review-site use fell to 71%). Google Business Profile help
on performance metrics (calls, directions, website clicks, searches, messages, bookings; searches update monthly) and
on creating a review link or QR code (Read Reviews > Get more reviews; incentives prohibited). Google Ads help on the
search terms report. ABC13 on Census estimates (Houston metro added 126,720 residents, July 2024 to July 2025, the
largest gain of any US metro). IPA "Eggs in two baskets" (just over 60% brand, a little under 40% activation across
40 years of IPA Effectiveness Awards data; page updated Oct. 23, 2026); IPA blog on the 10th anniversary of The Long
and the Short of It (60:40 in 2013, 62:38 in 2018's Effectiveness in Context); IPA presentation deck (brands with
share of voice above share of market tend to grow). Marketing Week on John Dawes / Ehrenberg-Bass for the LinkedIn
B2B Institute (firms switch providers about every five years, so about 5% are in market in a quarter) and LinkedIn's
95-5 rule page.

Left out: Binet and Field's B2B-specific split (couldn't reach the primary report), Thumbtack and Angi per-lead prices
(not published; we link our own post instead), Apple Business Connect details (page didn't load), any claim that
brand ads cut cost per click for small advertisers (no source we trust).
"""

A = lambda url, name: f'<a href="{url}" target="_blank" rel="noopener">{name}</a>'  # noqa: E731

SRC = {
    "wsb": A("https://www.wordstream.com/blog/2026-google-ads-benchmarks", "WordStream’s 2026 Google Ads benchmarks"),
    "lsa": A("https://support.google.com/localservices/answer/7195435?hl=en", "Google’s Local Services Ads help page"),
    "bl": A("https://www.brightlocal.com/research/local-consumer-review-survey/", "BrightLocal’s 2026 Local Consumer Review Survey"),
    "gbp": A("https://support.google.com/business/answer/9918094?hl=en", "Google’s Business Profile performance help page"),
    "rev": A("https://support.google.com/business/answer/16816815?hl=en", "Google’s help page on review links"),
    "st": A("https://support.google.com/google-ads/answer/2472708?hl=en", "Google’s search terms report help page"),
    "census": A("https://abc13.com/post/houston-area-tops-latest-us-census-growth-estimates-despite-slowing-population-data-shows/18791745/", "ABC13"),
    "ipa": A("https://ipa.co.uk/initiatives/effworks/effworks-ft-reports/eggs-in-two-baskets", "the IPA"),
    "ipa10": A("https://ipa.co.uk/knowledge/ipa-blog/the-next-chapter-for-the-long-and-the-short-of-it/", "the IPA’s look back at the research"),
    "ipadeck": A("https://ipa.co.uk/media/14463/long_and_short_of_it_presentation_final_030424.pdf", "the IPA’s summary deck"),
    "mw95": A("https://www.marketingweek.com/ehrenberg-bass-linkedin-b2b-buyers", "Marketing Week"),
    "li95": A("https://business.linkedin.com/it/it/advertise/resources/b2b-institute/b2b-research/trends/95-5-rule", "LinkedIn’s B2B Institute"),
}

L = lambda href, text: f'<a href="{href}">{text}</a>'  # noqa: E731

# ---------------------------------------------------------------------- post 1: lead source scorecard
P1 = {
    "slug": "lead-generation-for-service-businesses",
    "title": "Lead Generation for Service Businesses: Where Good Leads Actually Come From",
    "seo_title": "Lead Generation for Service Businesses: 10 Sources Scored",
    "desc": "We scored ten lead sources for Houston and The Woodlands service businesses on cost, quality, speed and control, then show how to mix them by stage.",
    "category": "Strategy",
    "icons": ["Google Ads", "Google Business Profile", "Meta"],
    "art": "b2",
    "hero": "filter",
    "hero_alt": "Illustration of a filter sorting leads for service businesses in Houston and The Woodlands",
    "related": ["how-to-get-more-customers-small-business", "understanding-cost-per-lead", "referral-program-service-business-houston"],
    "sections": [
        (None, f"""<p>$66.69. That’s the median cost per lead across US Google Ads search campaigns in the year to March 2026, per {SRC['wsb']}. For home and home improvement businesses it was $90.92.</p>
<p>Those numbers get quoted a lot, and they answer the wrong question. A $90 lead that books a $9,000 job is cheap. A $12 lead that never answers the phone is expensive. Cost is one score out of four.</p>
<p><b>The short answer:</b> the best leads for a service business come from referrals, repeat customers and your Google Business Profile, because they cost little and close well. Paid search and Local Services Ads are the fastest sources you can turn up on demand. Most healthy service businesses run three to five sources, with one fast paid channel and at least two they own.</p>
<p>Below is the scorecard we use when a Houston or The Woodlands owner asks where their next 50 jobs should come from. Ten sources, four scores each, and a plain view of how to combine them.</p>
<!--fig:numbers-->"""),

        ("How we scored each lead source", f"""<p>Every source gets a score from 1 to 5 on four things. A 5 is always good for you.</p>
<ul>
<li><b>Cost:</b> what a closed job costs you from this source, counting your time. A 5 means cheap.</li>
<li><b>Quality:</b> how often a lead turns into a paying customer at a decent margin. A 5 means most of them do.</li>
<li><b>Speed:</b> how fast you can turn the source on and see leads. A 5 means days.</li>
<li><b>Control:</b> whether you can turn it up, turn it down and keep it if a platform changes its rules. A 5 means you own it.</li>
</ul>
<p>The scores come from accounts we’ve run and audited, not from a study. Your trade will shift a few of them. A roofer after a hailstorm and a family law firm in January live in different worlds. Use the method more than the exact numbers, and score your own sources with the questions below before you trust ours.</p>
<!--fig:score-->"""),

        ("The scorecard: ten lead sources for service businesses", f"""<div class="tbl bp-tbl"><table>
<thead><tr><th>Lead source</th><th>Cost</th><th>Quality</th><th>Speed</th><th>Control</th><th>Total</th><th>Best for</th></tr></thead>
<tbody>
<tr><td>Referrals from past customers</td><td>5</td><td>5</td><td>2</td><td>3</td><td>15</td><td>Everyone, once you have customers</td></tr>
<tr><td>Repeat customers and your list</td><td>5</td><td>5</td><td>3</td><td>5</td><td>18</td><td>Recurring services, maintenance plans</td></tr>
<tr><td>Google Business Profile and Maps</td><td>5</td><td>4</td><td>2</td><td>3</td><td>14</td><td>Anyone who serves a local area</td></tr>
<tr><td>SEO on your own website</td><td>4</td><td>4</td><td>1</td><td>4</td><td>13</td><td>High-value services with steady search demand</td></tr>
<tr><td>Google search ads</td><td>2</td><td>4</td><td>5</td><td>4</td><td>15</td><td>Urgent or high-ticket jobs</td></tr>
<tr><td>Local Services Ads</td><td>3</td><td>4</td><td>4</td><td>2</td><td>13</td><td>Eligible home and professional services</td></tr>
<tr><td>Meta and Instagram ads</td><td>3</td><td>2</td><td>4</td><td>3</td><td>12</td><td>Visual, planned or seasonal services</td></tr>
<tr><td>Lead marketplaces (Angi, Thumbtack)</td><td>2</td><td>2</td><td>5</td><td>1</td><td>10</td><td>Filling gaps in a new territory</td></tr>
<tr><td>Trade partners (realtors, builders, property managers)</td><td>4</td><td>4</td><td>2</td><td>3</td><td>13</td><td>Trades with natural hand-offs</td></tr>
<tr><td>Direct mail (EDDM, new movers)</td><td>2</td><td>3</td><td>3</td><td>4</td><td>12</td><td>Neighborhood-dense services</td></tr>
</tbody></table></div>
<p>Two things jump out. The sources with the highest totals are the ones owners neglect, because they don’t come with an account manager calling every week. And no single source scores well on speed and control at the same time, which is the whole argument for running more than one.</p>"""),

        ("Sources you own: referrals, repeat customers, your profile and your site", f"""<p><b>Repeat customers and your list</b> top the table because you already paid to get them. A plumber who emails 1,800 past customers before the first freeze of the winter is booking jobs at the cost of an email. The catch is that most service businesses don’t keep a usable list. If customer names live in a technician’s phone, start there. Our post on {L('/blog/how-to-get-repeat-customers/', 'how to get repeat customers')} covers the follow-up rhythm, and {L('/blog/crm-for-small-business/', 'choosing a CRM')} covers where the list should live.</p>
<p><b>Referrals</b> close better than anything else, and they’re slow and lumpy. You can’t buy more of them next Tuesday. You can ask at the right moment (the day the job is finished and the customer is happy), make it easy, and thank people properly. Our {L('/blog/referral-program-service-business-houston/', 'referral program guide')} has scripts and reward ideas that stay on the right side of the rules.</p>
<p><b>Your Google Business Profile</b> is the cheapest lead source most local businesses have, and the reviews on it decide whether the other sources work. In {SRC['bl']}, 97% of consumers read reviews for local businesses, 68% will only use a business rated four stars or higher, and 47% won’t use one with fewer than 20 reviews. A Spring HVAC company with 14 reviews is paying for ads that send people to a profile that loses half of them. The fix is boring: ask every happy customer, using the review link Google provides under Read Reviews, then Get more reviews, per {SRC['rev']}. Don’t offer anything in return; Google prohibits it.</p>
<p><b>SEO on your own site</b> is the slowest source to start and the hardest to lose once it’s working. For a service business it mostly means a strong page per service and per area you actually serve. Our post on {L('/blog/how-long-does-seo-take-houston-the-woodlands/', 'how long SEO takes in Houston')} is honest about the timeline.</p>"""),

        ("Sources you rent: Google Ads, Local Services Ads, Meta and the marketplaces", f"""<p><b>Google search ads</b> are the fastest dependable source we know. Someone types “water heater repair Kingwood” and you can be in front of them tomorrow. They score low on cost because every click is paid, and high on control because you choose the keywords, the hours, the area and the budget. The difference between a good account and a money pit is usually the search terms report, which shows what people actually typed, per {SRC['st']}. Check it weekly and add negatives like “jobs”, “salary”, “DIY”, “parts” and “how to”. Our {L('/blog/negative-keywords-list-houston-service-businesses/', 'negative keyword list for Houston service businesses')} is a decent starting file.</p>
<p><b>Local Services Ads</b> charge per lead instead of per click. Per {SRC['lsa']}, a charged lead can be an answered call, a missed call during business hours where the caller stayed on the line more than 20 seconds, a message, a voicemail or a booking request. Prices vary by location, job type, lead type and bidding mode, and Google credits leads it later judges invalid. Quality is usually good. Control is weak: Google decides your ranking, largely from reviews and responsiveness, and you can’t write ad copy. We compare the two in {L('/blog/local-services-ads-vs-google-ads-home-services/', 'Local Services Ads vs. Google Ads')}.</p>
<p><b>Meta and Instagram ads</b> find people before they search. That’s great for services people plan (a pool, a kitchen remodel, a med spa package) and weak for emergencies. Instant forms produce cheap leads and a lot of junk; a few qualifying questions fix much of it, as we explain in {L('/blog/facebook-lead-ads-bad-leads-fix-quality/', 'our post on bad Facebook leads')}.</p>
<p><b>Lead marketplaces</b> are fast to start and terrible on control. You’re renting someone else’s customer, often shared with competitors, and the platform owns the relationship. They make sense for a new territory or a slow month, and rarely as the main source. Our {L('/blog/angi-vs-thumbtack-leads-worth-it-contractors/', 'Angi vs. Thumbtack breakdown')} goes through the math.</p>
<!--fig:speed-->"""),

        ("Sources you borrow: trade partners and direct mail", f"""<p><b>Trade partners</b> are other businesses that meet your customer first. Realtors and home inspectors meet buyers before the move. Property managers and HOA management companies control maintenance budgets for hundreds of doors. General contractors need reliable subs. One good partner in The Woodlands or Katy can send more work in a year than a modest ad budget, and the leads arrive pre-trusted. The cost is time: lunches, follow-through and never embarrassing the person who referred you.</p>
<p><b>Direct mail</b> sounds old and still works for services that sell house by house. Every Door Direct Mail lets you pick carrier routes, so a pest control company can mail every home in a few Cypress subdivisions without buying a list. New-mover mail works well across Greater Houston, which added 126,720 residents between July 2024 and July 2025, more than any other US metro, per {SRC['census']}. Those people need a dentist, a plumber and a lawn service, and they don’t have one yet. Our guides to {L('/blog/eddm-direct-mail-cost-the-woodlands-houston/', 'EDDM costs')} and {L('/blog/new-mover-marketing-the-woodlands-houston/', 'new-mover marketing')} have the details.</p>
<!--fig:map-->"""),

        ("Which lead source is best for a service business?", f"""<p>If we had to pick one, it would be a well-run Google Business Profile with steady reviews, because it feeds every other source. People who hear about you from a neighbor, a mailer or an Instagram ad still look you up on Google before they call.</p>
<p>But “best” changes with what you need this quarter. If you need calls next week, it’s Google search ads. If you need cheaper leads over two years, it’s SEO and referrals. If you’re worried about depending on one platform, it’s your customer list.</p>
<!--fig:ownrent-->
<p>The trap we see most often is a business running entirely on rented sources. It works until the cost per lead creeps up, an account gets suspended, or a marketplace changes its pricing. Then there’s nothing underneath.</p>"""),

        ("How should a service business mix lead sources?", f"""<p>By stage. A two-truck company in Magnolia and a 40-technician company covering the whole I-45 corridor shouldn’t split their effort the same way. This is the rough split of marketing budget and time we suggest, and it’s a starting point, not a rule.</p>
<!--fig:mix-->
<div class="tbl bp-tbl"><table>
<thead><tr><th>Stage</th><th>Lean on</th><th>Build in the background</th><th>Skip for now</th></tr></thead>
<tbody>
<tr><td>New (under a year, few reviews)</td><td>Google search ads, Business Profile, asking every customer for a review</td><td>A customer list from day one, two trade partners</td><td>Brand campaigns, wide Meta prospecting</td></tr>
<tr><td>Established (steady work, 50+ reviews)</td><td>Search ads, Local Services Ads, repeat and referral asks</td><td>Service-area pages for SEO, a maintenance plan</td><td>Marketplaces as a main source</td></tr>
<tr><td>Growing (adding trucks or locations)</td><td>Paid search in new areas, Meta for planned work, direct mail to new subdivisions</td><td>Local pages per area, partner program</td><td>Spreading thin across every new channel at once</td></tr>
</tbody></table></div>
<p>The pattern under the table: start with the fast, controllable source to pay the bills, and put a fixed slice of time every week into the sources you own. The owned share should grow every year. If after three years most of your leads still come from paid clicks, something in the referral and repeat engine is broken. Our {L('/blog/set-a-marketing-budget-small-business/', 'guide to setting a marketing budget')} covers how much to spend in total.</p>"""),

        ("Track lead sources by closed jobs, not by leads", f"""<p>A scorecard is only useful if you fill it in with your own numbers. That means tracking each source past the lead, through booked appointments to closed revenue. A spreadsheet works if it’s kept up. A CRM works better.</p>
<!--fig:leak-->
<p>At minimum, record for every lead: the source, the date, whether you reached them, whether they booked and what the job was worth. Ask “how did you hear about us?” on the phone and in the form, and check it against call tracking, because people misremember. Our posts on {L('/blog/call-tracking-which-ads-make-phone-ring/', 'call tracking')} and {L('/blog/track-form-submissions-phone-calls-ga4-google-ads/', 'tracking forms and calls in GA4')} walk through setup. Your Business Profile reports calls, direction requests, website clicks and the searches that surfaced you, per {SRC['gbp']}, so add those to the sheet monthly.</p>
<p>One more number to watch: how fast you respond. Every source on this list closes worse when you call back the next morning. If that’s your gap, start with {L('/blog/speed-to-lead-response-time-follow-up-crm/', 'our speed-to-lead guide')} before you spend another dollar on leads.</p>"""),

        ("Where we’d start for a Houston service business", f"""<p>Pull 90 days of jobs. Tag each one by source. Score each source on the four columns using your own numbers. Then cut or fix the lowest scorer, and move that money or time into the highest-scoring source that can take more volume. Repeat every quarter.</p>
<p>Our {L('/services/search-marketing/', 'search marketing team')} runs the paid search, Local Services Ads and Business Profile side for service businesses across Houston and The Woodlands, and our {L('/services/paid-social-advertising/', 'paid social team')} handles Meta. For the broader picture of growing a customer base, see {L('/blog/how-to-get-more-customers-small-business/', 'how to get more customers for a small business')}.</p>
<p>If you’d like a senior strategist to score your current lead sources and build a mix that fits your trucks, your service area and your margins, <a href="/contact/">get in touch</a> and tell us where your leads come from today.</p>"""),
    ],
    "faq": [
        ("What is a good cost per lead for a home service business?",
         "It depends on the job value and your close rate, so work backward from cost per closed job. As a reference point, WordStream’s 2026 benchmarks put the median Google Ads cost per lead for home and home improvement at $90.92. If you close one in three leads on a $2,000 average job, that’s about $273 in ad cost per job, which most trades can afford comfortably."),
        ("Are Angi and Thumbtack leads worth it for contractors?",
         "Sometimes, as a supplement. Marketplace leads arrive fast and need no setup, but they are often shared with other contractors, the platform owns the customer relationship, and prices can change without notice. They make the most sense when entering a new area or filling a slow month. Track cost per closed job carefully, because a low price per lead can hide a very low close rate."),
        ("How many lead sources should a small service business have?",
         "Three to five is a healthy range for most. You want at least one fast source you control, usually Google search ads, plus at least two you own, such as your Business Profile and your customer list. More than five often means none of them gets enough attention. Fewer than three leaves you exposed if one platform changes its rules or prices."),
        ("Do Google Local Services Ads charge for spam calls?",
         "Google says it assesses lead quality over a 30-day period and automatically credits leads it judges to be poor quality, duplicate or invalid. You can also report a lead through the feedback option on the Leads page. Credits are not available in every category, including health care verticals and tax specialists. Review your lead list weekly so problems are caught inside that window."),
        ("How do I find out which marketing is bringing in customers?",
         "Ask every new customer how they heard about you, and confirm it with tracking: call tracking numbers per source, form fields that capture the source, and conversion tracking in Google Ads and GA4. Then follow each lead through to whether it booked and what the job was worth. Judge sources by closed revenue, because the source with the most leads is often not the one with the most profit."),
    ],
    "figures": {
        "numbers": {
            "type": "stats",
            "title": "What a lead costs, and what decides if it closes",
            "stats": [["$66.69", "median Google Ads cost per lead, all industries"], ["$90.92", "median for home and home improvement"], ["68%", "of consumers only use businesses rated 4+ stars"], ["126,720", "people added to metro Houston in a year"]],
            "note": "Sources: WordStream 2026 benchmarks, BrightLocal 2026, Census via ABC13",
            "alt": "Lead generation stats for service businesses in Houston and The Woodlands: cost per lead, review thresholds and population growth",
            "caption": f"Cost per lead from {SRC['wsb']}. The review threshold is why cheap leads can still lose.",
        },
        "score": {
            "type": "checklist",
            "title": "Score your own lead sources",
            "sub": "Answer these for each source, using the last 90 days",
            "items": ["What did a closed job from this source cost, including staff time?", "What share of its leads booked a paid job?", "How many days from turning it on to the first lead?", "Can you raise or cut volume this week?", "If the platform shut you off tomorrow, what would you keep?", "Do these customers come back or refer others?"],
            "alt": "Checklist for scoring lead generation sources for a service business in Houston or The Woodlands",
            "caption": "If you can’t answer the first two questions for a source, fix tracking before you judge it.",
        },
        "speed": {
            "type": "bars",
            "title": "Time from launch to steady leads",
            "sub": "Typical ranges in accounts we’ve run",
            "items": [["Google search ads", 1, "Days"], ["Lead marketplaces", 1, "Days"], ["Local Services Ads", 3, "1-3 weeks"], ["Meta and Instagram ads", 3, "2-4 weeks"], ["Direct mail", 5, "4-6 weeks"], ["Trade partners", 10, "2-4 months"], ["Reviews and Maps", 12, "3-6 months"], ["SEO", 20, "6-12 months"]],
            "highlight": [0, 7],
            "note": "Illustrative example based on our experience; your trade and market will vary",
            "alt": "Bar chart of how fast each lead generation source produces leads for Houston and The Woodlands service businesses",
            "caption": "The slow sources at the bottom are the ones still paying off three years later.",
        },
        "map": {
            "type": "map",
            "title": "Where each source fits on the map",
            "sub": "Mail and partners in dense new subdivisions, paid search across the service area",
            "highlight": ["The Woodlands", "Spring", "Cypress", "Katy", "Kingwood", "Magnolia", "Conroe", "Tomball"],
            "alt": "Map of Greater Houston service areas showing where lead generation sources like direct mail and search ads fit, from The Woodlands to Katy",
            "caption": "New-build areas along the Grand Parkway suit mail and new-mover lists. Search ads cover the whole radius.",
        },
        "ownrent": {
            "type": "compare", "neutral": True,
            "title": "Rented leads vs. owned leads",
            "left": {"title": "Rented sources", "items": ["Fast to start", "Stop the day you stop paying", "Platform sets the rules and prices", "Shared or competitive leads", "Easy to measure"]},
            "right": {"title": "Owned sources", "items": ["Slow to start", "Keep working after you stop pushing", "You keep the list and the reviews", "Customers who already trust you", "Need a habit to measure"]},
            "alt": "Comparison of rented and owned lead generation sources for service businesses in Houston and The Woodlands",
            "caption": "You need both. The mistake is letting the left column carry everything for years.",
        },
        "mix": {
            "type": "columns",
            "title": "Share of effort on owned sources, by stage",
            "sub": "Rough share of marketing time and budget",
            "labels": ["New", "Established", "Growing", "Mature"],
            "values": [20, 40, 45, 60],
            "highlight": [3],
            "y_label": "Percent owned",
            "note": "Illustrative example; our suggested starting points, not a benchmark",
            "alt": "Column chart of how a Houston or The Woodlands service business should shift lead generation toward owned sources as it grows",
            "caption": "Paid search pays the bills early. The owned share should rise every year after.",
        },
        "leak": {
            "type": "funnel",
            "title": "100 leads from one source, a month later",
            "stages": [["Leads in", "100"], ["Reached by phone", "72"], ["Appointment booked", "41"], ["Job sold", "22"], ["Left a review", "6"]],
            "note": "Illustrative example",
            "alt": "Funnel showing how service business leads in Houston and The Woodlands drop off between first contact and a sold job",
            "caption": "Most sources look worse than they are because of the second row: leads nobody reached.",
        },
    },
}

# ---------------------------------------------------------------------- post 2: brand vs leads
P2 = {
    "slug": "brand-awareness-vs-lead-generation",
    "title": "Brand Awareness vs. Lead Generation: Which Should a Small Business Pay For?",
    "seo_title": "Brand Awareness vs. Lead Generation for Small Business",
    "desc": "Brand awareness or lead generation? Both sides argued fairly, what the research shows, and our verdict by stage for Houston and The Woodlands businesses.",
    "category": "Strategy",
    "icons": ["Meta", "YouTube", "Google Ads"],
    "art": "b3",
    "hero": "billboard",
    "hero_alt": "Illustration of a billboard for brand awareness versus lead generation for Houston and The Woodlands small businesses",
    "related": ["what-is-a-brand-really", "set-a-marketing-budget-small-business", "streaming-tv-ads-worth-it-small-business"],
    "sections": [
        (None, f"""<p>There’s a line that gets repeated in marketing circles: brand advertising is for big companies, and small businesses should only pay for things that make the phone ring. It’s about half right, and the wrong half costs money.</p>
<p><b>Our answer:</b> most small businesses should pay for lead generation first, because it’s measurable and it funds everything else. Once your ads are capturing most of the people already searching for you, more lead-gen spend stops working, and that’s the point to move a growing share into brand awareness. For many established Houston businesses that share lands somewhere between 20% and 40%.</p>
<p>That answer has a lot of conditions in it, so this post does it properly. First the best case for each side, argued as fairly as we can. Then what the research actually shows, what it doesn’t, and a verdict for each stage of business.</p>"""),

        ("What’s the difference between brand awareness and lead generation?", f"""<p>Lead generation is marketing aimed at people ready to act now: they search “emergency plumber Pearland”, click, and call. You measure it in leads, cost per lead and closed jobs. Brand awareness is marketing aimed at people who aren’t buying yet, so that when they are, your name is the one they think of and trust. You measure it in recall, branded searches and how often new customers say “I’ve seen you around.”</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th></th><th>Lead generation</th><th>Brand awareness</th></tr></thead>
<tbody>
<tr><td>Who it reaches</td><td>People ready to buy now</td><td>People who will buy later</td></tr>
<tr><td>Typical channels</td><td>Google search ads, Local Services Ads, lead forms, retargeting</td><td>Streaming TV, radio, billboards, video, sponsorships, broad social</td></tr>
<tr><td>What you measure</td><td>Calls, forms, cost per lead, revenue</td><td>Reach, recall, branded search, direct traffic</td></tr>
<tr><td>When it pays</td><td>Days to weeks</td><td>Months to years</td></tr>
<tr><td>Houston example</td><td>A search ad for “AC repair Spring TX” on a July afternoon</td><td>A streaming spot in north Harris County in March, before the heat</td></tr>
</tbody></table></div>
<p>The line is blurrier than the table suggests, and we’ll come back to that. For a longer take on what a brand is beyond the logo, see {L('/blog/what-is-a-brand-really/', 'what a brand really is')}.</p>"""),

        ("The case for lead generation", f"""<p>Argued at its strongest, it goes like this.</p>
<p><b>You can see it working.</b> A search campaign tells you what was spent, which keywords produced calls and, with decent tracking, which calls turned into jobs. A small business owner signing every check deserves that visibility.</p>
<p><b>Cash flow comes first.</b> A business with three months of runway can’t wait two years for a brand to compound. Leads this month pay payroll this month.</p>
<p><b>Small budgets don’t buy enough reach.</b> Brand advertising works through repetition across lots of people. Spread $2,000 a month across all of Greater Houston and almost nobody sees it often enough to remember. The same $2,000 on search ads reaches a few hundred people who were actively looking.</p>
<p><b>Search captures demand that already exists.</b> Even in a slow month, someone in The Woodlands is looking for an orthodontist. Being there when they look is the least risky dollar in marketing. Costs aren’t trivial: the median Google Ads cost per lead was $66.69 in the year to March 2026, per {SRC['wsb']}, the first overall decline in five years. But you can see exactly what you get.</p>
<!--fig:sides-->"""),

        ("The case for brand awareness", f"""<p>Now the other side, also at its strongest.</p>
<p><b>Most buyers aren’t buying right now.</b> Research by John Dawes of the Ehrenberg-Bass Institute for LinkedIn’s B2B Institute found that companies switch providers of services like banking, legal and telecoms about every five years, so only around 5% are in the market in a given quarter, per {SRC['mw95']}. {SRC['li95']} calls this the 95-5 rule. The idea isn’t limited to B2B: a family replaces its roof or picks a new dentist rarely. Lead gen only talks to the 5%. Brand reaches the 95% before they become the 5%.</p>
<p><b>The best-studied campaigns split their money toward brand.</b> Across 40 years of IPA Effectiveness Awards case studies, the split linked with the best business results was just over 60% on brand building and a little under 40% on activation, per {SRC['ipa']}. The 2013 report found 60:40 and the 2018 update found 62:38, per {SRC['ipa10']}.</p>
<p><b>Share of voice predicts growth.</b> Brands whose share of advertising voice runs above their share of market tend to grow, and those below tend to shrink, per {SRC['ipadeck']}.</p>
<p><b>Lead gen gets more expensive without it.</b> Once you’re bidding on every relevant search, more budget mostly buys worse clicks. The only way to grow beyond that ceiling is to create more people who want you specifically.</p>
<p><b>Trust decides who gets the call.</b> When the 5% start searching, they pick from a page of options. In {SRC['bl']}, 49% of consumers said they trust online reviews as much as personal recommendations. A name they’ve seen on a jersey at a Klein youth soccer game or heard on the radio on I-45 starts the search a step ahead.</p>
<!--fig:research-->"""),

        ("What the research doesn’t tell a Houston small business", f"""<p>We take the brand research seriously. We also think it gets misapplied to small businesses, for three reasons.</p>
<p>First, the IPA data comes from award entries, and those come mostly from large advertisers with big budgets and national reach. A 60:40 split of $20 million and a 60:40 split of $4,000 a month are different decisions. At small budgets, the brand 60% can fall below the threshold where anyone notices it.</p>
<p>Second, the payoff window. Brand effects build over years. A business that may not be here in 18 months, or an owner planning to sell soon, gets less of that payoff.</p>
<p>Third, local businesses already get free brand exposure most national brands pay for: trucks, yard signs, the storefront on FM 1960, the owner at the chamber lunch, and a Business Profile that shows up when people search the category. That isn’t a campaign, but it does part of the job.</p>
<p>None of that makes brand spend wrong for small businesses. It means the right share is usually lower than 60%, it should rise as the business matures, and it should be concentrated in a tight area rather than spread thin across five counties.</p>"""),

        ("Where the two sides agree", f"""<p>Plenty of marketing does both jobs, and these are usually the best value for a small business.</p>
<p>Your Google Business Profile captures searches today and builds reputation for later. Reviews do both. Retargeting brings back people who visited but didn’t call, and it keeps your name in front of them. A good-looking truck parked in a Sugar Land driveway generates calls from neighbors and recognition for years. Sponsoring a youth team in Tomball builds familiarity with exactly the families you serve, and our {L('/blog/local-sponsorships-youth-sports-the-woodlands-houston/', 'guide to local sponsorships')} covers how to get more than a logo out of it.</p>
<p>Even search ads carry a bit of brand: someone who sees your name at the top of three different searches remembers it. And brand ads lift lead gen, because people who’ve seen you are more likely to click you when they finally search. That’s why measuring brand only by direct leads undersells it.</p>
<!--fig:both-->"""),

        ("Verdict: what to pay for at each stage", f"""<p>Here is how we’d split a small business’s paid media between lead generation and brand, by stage. The percentages are our recommendations from running accounts, not research findings.</p>
<!--fig:stages-->
<p><b>Starting out (year one, or under about $3,000 a month in media):</b> nearly all lead generation. Google search ads, Local Services Ads if your category qualifies, and a Business Profile you work on weekly. Your brand work is free: ask for reviews, put your name on the truck, show up in the community.</p>
<p><b>Established (steady leads, search budget hitting its ceiling):</b> when raising your search budget brings mostly worse clicks, or you already show for most relevant searches, start putting 15% to 25% into awareness. Pick one channel and one area, for example Meta video and YouTube to homeowners within ten miles of your shop in Kingwood or Cypress, and run it long enough to matter.</p>
<p><b>Growing (new locations, new services, or a crowded category):</b> 25% to 40% on brand. This is where streaming TV, radio and billboards start to make sense, and where a consistent look across everything starts paying off. Our posts on {L('/blog/streaming-tv-ads-worth-it-small-business/', 'streaming TV ads')}, {L('/blog/billboard-advertising-cost-houston/', 'billboard costs in Houston')} and {L('/blog/radio-tv-advertising-cost-houston/', 'radio and TV costs')} have real numbers.</p>
<p><b>Mature or multi-location:</b> closer to the 60:40 the research points to, because you now have enough budget for brand to reach people often and enough time for it to pay back.</p>
<!--fig:steps-->
<p>Two exceptions. If your service is purely emergency (lockouts, burst pipes, tow trucks), lean harder on lead gen for longer; nobody plans a lockout. If your service is a considered purchase (pools, remodels, plastic surgery, private school), brand earns its share earlier because the decision takes months.</p>"""),

        ("Where to spend brand money in Houston", f"""<p>Greater Houston is enormous, and that’s the main way small brand budgets get wasted. A plumber in Conroe gains nothing from a billboard on the Southwest Freeway. Concentrate brand spend where your customers live and drive: the zip codes you serve, the roads they commute on, the events their kids go to.</p>
<!--fig:map-->
<p>For a business in The Woodlands, that might mean the I-45 and Grand Parkway corridors, streaming spots targeted to a handful of zip codes from Spring to Conroe, and one community event a quarter. For a business in Katy, it’s I-10 and the Grand Parkway, plus Fulshear and Cypress. A smaller area, hit often, beats a big area hit once.</p>"""),

        ("What a first brand test can look like", f"""<p>Say you run an established pest control company in Cypress, search is near its ceiling, and you want to try brand without betting the year on it. A sensible first test, in our experience, looks something like this.</p>
<p><b>Channel:</b> 15-second vertical video on Meta and Instagram, plus the same cut as a YouTube in-stream ad. <b>Audience:</b> adults in the eight or nine zip codes you already serve most, no interest targeting. <b>Length:</b> six months, without changing the creative every two weeks. <b>Budget:</b> a fixed monthly amount you’d be comfortable losing entirely, taken from the top of the search budget where clicks were getting worse.</p>
<p>The script matters more than the targeting. Brand ads should be about the customer’s situation and your name, said early and more than once. Something like:</p>
<p><i>“Cypress summers bring the bugs inside. [Business name] has been treating homes off 290 since [year]. One call, a tech you’ll see again, and a guarantee in writing. [Business name]. Look us up.”</i></p>
<p>No discount, no countdown, no form. The goal is that in October, when a homeowner in Bridgeland finds ants in the pantry and searches, your name is the one they already know. Judge it at month six by branded searches, how-did-you-hear answers and whether your search cost per job dropped, not by clicks on the video.</p>"""),

        ("How do you measure brand awareness on a small budget?", f"""<p>You won’t get a perfect number, but you can see the direction. These are the measures we use for local businesses:</p>
<!--fig:measure-->
<p>Branded searches are the most useful. In Google Search Console, filter queries containing your business name and watch the monthly trend. Your Business Profile’s performance report also shows the searches that surfaced your profile, updated at the start of each month, per {SRC['gbp']}. If brand spend is working, searches for your name should climb within a few months of a steady campaign.</p>
<p>Then ask. Add “How did you hear about us?” to your forms and your phone script, and include “saw you around / ad / TV / radio” as an option. Track it monthly. If you want help with the wider measurement setup, see {L('/blog/measure-marketing-success-metrics/', 'how to measure marketing success')}.</p>"""),

        ("Our take", f"""<p>Lead generation keeps you alive. Brand awareness decides how big you get. Pay for the first until it stops scaling, then fund the second steadily, in a tight area, for long enough to see it.</p>
<p>Our {L('/services/creative-branding/', 'creative and branding team')} and {L('/services/search-marketing/', 'search team')} work on both sides for businesses around Houston and The Woodlands, which means we don’t have a reason to push one over the other. If you’re stuck deciding whether your next dollar should go to more leads or more awareness, <a href="/contact/">get in touch</a>, tell us your stage and budget, and a senior strategist will build a split that fits.</p>"""),
    ],
    "faq": [
        ("Is brand awareness worth it for a small business?",
         "Often, but not first. A new business should put nearly all its paid media into lead generation until its search ads are capturing most of the available demand. After that, a steady brand budget concentrated in a small area usually pays back through more branded searches, better click rates and easier sales. Spreading a small brand budget across a whole metro is where it tends to fail."),
        ("What is the 60/40 rule in marketing?",
         "It comes from Les Binet and Peter Field’s work for the IPA. Across decades of IPA Effectiveness Awards cases, the split linked with the best business results was roughly 60% of budget on brand building and 40% on sales activation. Their 2018 update found 62:38. It is based largely on big advertisers, so smaller businesses usually start with less brand and move toward that split as they grow."),
        ("How do I know if my brand awareness ads are working?",
         "Watch searches for your business name in Google Search Console and your Business Profile reports, direct visits to your website, and answers to the question how did you hear about us. If those rise a few months into a steady campaign while lead costs hold or fall, it is working. Meta and YouTube also report reach and frequency, which tell you whether enough people saw the ads often enough."),
        ("Should a new business spend money on brand awareness?",
         "Very little, in paid media. In year one, most money should go to sources that produce leads you can measure, like Google search ads and your Business Profile. A new business still builds brand for free by asking for reviews, wrapping vehicles, using a consistent logo and colors, and showing up at local events. Paid brand campaigns make more sense once there is steady revenue to fund them."),
        ("What is the difference between demand generation and lead generation?",
         "Demand generation creates interest among people who are not shopping yet, through content, video, social and brand advertising. Lead generation captures contact details or calls from people who are ready to buy, mainly through search ads, forms and offers. A small business needs both eventually: demand generation fills the pipeline for next year, while lead generation turns this month’s searches into booked jobs."),
    ],
    "figures": {
        "sides": {
            "type": "compare", "neutral": True,
            "title": "Each side, at its strongest",
            "left": {"title": "Pay for leads", "items": ["Every dollar is traceable", "Pays this month’s payroll", "Works at small budgets", "Captures demand that exists", "Ceiling once you show everywhere"]},
            "right": {"title": "Pay for awareness", "items": ["Reaches the 95% not buying yet", "Linked to faster long-term growth", "Lowers lead costs over time", "Wins the shortlist before search", "Slow, and hard to measure"]},
            "alt": "Comparison of the arguments for lead generation and brand awareness spending for Houston and The Woodlands small businesses",
            "caption": "Both columns are true. The question is which matters more at your stage.",
        },
        "research": {
            "type": "stats",
            "title": "What the brand research found",
            "stats": [["60:40", "brand to activation split linked with best results"], ["62:38", "the same analysis, updated in 2018"], ["~5%", "of buyers in market in a given quarter"], ["49%", "trust online reviews like personal advice"]],
            "note": "Sources: IPA, Ehrenberg-Bass for LinkedIn B2B Institute, BrightLocal 2026",
            "alt": "Research statistics on brand awareness versus lead generation relevant to small businesses in Houston and The Woodlands",
            "caption": f"Split figures from {SRC['ipa']}; mostly large advertisers, which matters for how you use them.",
        },
        "both": {
            "type": "checklist",
            "title": "Marketing that does both jobs",
            "sub": "Usually the best value for a small business",
            "items": ["Google Business Profile, updated weekly", "Steady stream of new reviews", "Retargeting to recent site visitors", "Branded trucks and yard signs", "Youth sports and school sponsorships", "Consistent logo, colors and voice everywhere", "Email to past customers"],
            "alt": "Checklist of marketing tactics that build brand awareness and generate leads for Houston and The Woodlands businesses",
            "caption": "Get these right before paying for either side alone.",
        },
        "stages": {
            "type": "columns",
            "title": "Suggested brand share of paid media",
            "sub": "Midpoint of our recommended range at each stage",
            "labels": ["Starting", "Established", "Growing", "Mature"],
            "values": [5, 20, 33, 55],
            "highlight": [1],
            "y_label": "Percent brand",
            "note": "Illustrative example; our recommendations, not research findings",
            "alt": "Column chart of how much of a Houston or The Woodlands small business ad budget should go to brand awareness at each stage",
            "caption": "The research’s 60:40 sits at the far right. Most small businesses start well left of it.",
        },
        "steps": {
            "type": "steps",
            "title": "When to start paying for brand",
            "sub": "A simple test you can run on your own account",
            "steps": [["Track leads by source", "Know your cost per closed job from search."], ["Raise search budget 20%", "Hold everything else steady for a month."], ["Check what it bought", "More jobs at similar cost? Keep scaling search."], ["Costs jumped?", "You’re near the ceiling. Start a small brand test."], ["Run brand 6+ months", "One channel, one area. Watch branded searches."]],
            "alt": "Steps for deciding when a Houston or The Woodlands small business should shift budget from lead generation to brand awareness",
            "caption": "If an extra 20% on search still buys jobs at a fair price, brand can wait.",
        },
        "map": {
            "type": "map",
            "title": "Keep brand spend where customers live",
            "sub": "Example: a home services business based in The Woodlands",
            "highlight": ["The Woodlands", "Spring", "Conroe", "Shenandoah", "Magnolia", "Tomball"],
            "alt": "Map of a tight brand awareness area around The Woodlands, Spring and Conroe within Greater Houston",
            "caption": "Six nearby communities seen often beat 30 seen once.",
        },
        "measure": {
            "type": "bars",
            "title": "Brand signals worth tracking",
            "sub": "How useful each is for a local business, in our experience",
            "items": [["Searches for your name", 5, "Best"], ["How did you hear about us", 4, "Strong"], ["Direct website visits", 3, "Useful"], ["Ad reach and frequency", 3, "Useful"], ["Social followers", 1, "Weak"]],
            "highlight": [0],
            "note": "Illustrative example based on our experience",
            "alt": "Bar chart ranking ways to measure brand awareness for small businesses in Houston and The Woodlands",
            "caption": "Followers are the easiest to grow and tell you the least.",
        },
    },
}

# ---------------------------------------------------------------------- post 3: customer journey map
P3 = {
    "slug": "customer-journey-map-small-business",
    "title": "How to Map Your Customer Journey (Small Business Version)",
    "seo_title": "How to Map Your Customer Journey: Small Business Version",
    "desc": "A worked customer journey map for one hypothetical Houston customer, from first search to repeat visit, plus a blank template your small business can fill in.",
    "category": "Strategy",
    "icons": ["Google Business Profile", "Google", "Instagram"],
    "art": "b4",
    "hero": "pins",
    "hero_alt": "Illustration of map pins for a small business customer journey map in Houston and The Woodlands",
    "related": ["how-to-get-repeat-customers", "new-mover-marketing-the-woodlands-houston", "clicks-to-customers-conversion-funnel"],
    "sections": [
        (None, f"""<p>Picture a hypothetical family, the Reyeses, who have just closed on a house in Cypress after moving from Chicago. Boxes everywhere. Their seven-year-old chips a tooth on the second Saturday. They have no dentist, no neighbors they know well and a phone. What happens next is a customer journey, and most businesses have never written theirs down.</p>
<p><b>A customer journey map</b> is a step-by-step record of how one type of customer goes from first noticing a need to buying, and then buying again. To make one, pick a single real customer type, list every step they take, note what they do, think and touch at each step, then mark where people drop out and fix the biggest leak first.</p>
<p>Big companies run journey-mapping workshops with sticky notes and personas. A small business needs one honest page. Below is a worked example, the Reyes family and a hypothetical family dental practice near the Grand Parkway, followed by a blank template you can fill in for your own business in an afternoon.</p>"""),

        ("What is a customer journey map, and why the small-business version is different", f"""<p>The enterprise version tries to capture every channel, every persona and every emotion. It produces a beautiful poster nobody uses. The small-business version has three rules.</p>
<p><b>One customer type per map.</b> A dental practice’s new-mover family and its emergency walk-in take different journeys. Map the one that brings the most revenue first.</p>
<p><b>Real evidence, not guesses.</b> Use what customers actually told you, what your Business Profile and website data show, and what your front desk hears on the phone.</p>
<p><b>It ends in fixes.</b> Every stage gets a line for “where it breaks” and “what we change.” If the map doesn’t change something you do next week, it was decoration.</p>
<p>It also runs past the sale. Most funnels stop at the purchase. The journey keeps going to the second visit, the review and the referral, which is where a local business makes most of its money. Our post on {L('/blog/clicks-to-customers-conversion-funnel/', 'turning clicks into customers')} covers the top half in more depth; this map is about seeing the whole thing at once.</p>
<!--fig:stages-->"""),

        ("Stages 1 and 2: the trigger and the first search", f"""<p><b>The trigger.</b> For the Reyeses it’s the chipped tooth. For other new movers it might be a school form asking for a dental exam, or simply the reminder that they haven’t been in a year. Triggers matter because they decide the words people search. A chipped tooth on a Saturday searches “emergency dentist open Saturday Cypress.” A school form searches “family dentist near me.”</p>
<p>The Reyeses aren’t rare. Metro Houston added 126,720 residents between July 2024 and July 2025, more than any other US metro, per {SRC['census']}, and a lot of them landed in master-planned communities along the Grand Parkway like Bridgeland and Towne Lake. Every one of those households starts with no dentist, no plumber and no vet.</p>
<p><b>The search.</b> Dana Reyes types on her phone in the kitchen. She sees ads at the top, then the map pack with three practices, then websites. She doesn’t scroll far.</p>
<p>Those top spots cost real money in Houston’s suburbs, where every new subdivision brings a new dental office. The median Google Ads cost per lead for dentists was $72.97 in the year to March 2026, per {SRC['wsb']}. A practice paying that for Dana’s click and then losing her at stage 5 has paid full price for nothing.</p>
<p><b>Where it breaks:</b> the practice’s Business Profile lists Saturday as closed, though they take emergency calls. Or its primary category is right but it has no mention of children, so it doesn’t feel like a fit. <b>Fix:</b> accurate special hours, services listed in the profile, and a search ad for emergency terms during weekend hours. Our guide to {L('/blog/get-found-near-me-google/', 'showing up for “near me” searches')} covers the profile side.</p>
<!--fig:map-->"""),

        ("Stages 3 and 4: the shortlist and the check", f"""<p><b>The shortlist.</b> Dana taps two practices from the map pack and one from an ad. She’s now comparing three tabs. This is where most of the decision happens, and the business isn’t in the room.</p>
<p><b>The check.</b> She reads reviews first. That’s normal: in {SRC['bl']}, 97% of consumers read reviews for local businesses, 68% only use businesses rated four stars or higher, and 47% won’t use one with fewer than 20 reviews. After reading positive reviews, 54% go to the business’s website. So the website is the second test, and Dana is checking for a few specific things.</p>
<!--fig:stat-->
<!--fig:check-->
<p><b>Where it breaks:</b> one practice has 4.9 stars but only 11 reviews. Another’s website takes long enough to load on her phone that she gives up. The third answers “Do you see kids?” and “Do you take my insurance?” on the first screen, with photos of the actual office. Guess which one she calls.</p>
<p><b>Fix:</b> a steady review habit, using Google’s own review link and QR code from Read Reviews, then Get more reviews in your profile, per {SRC['rev']}, and never offering anything in exchange. And a mobile page that answers the top three questions above the fold. Our posts on {L('/blog/complete-guide-google-reviews/', 'Google reviews')} and {L('/blog/what-makes-a-homepage-convert/', 'what makes a homepage convert')} go further.</p>"""),

        ("Stages 5 and 6: the contact and the first visit", f"""<p><b>The contact.</b> Dana taps Call. It’s 10:40 on a Saturday. Here the journey either continues or ends. If the phone goes to a general voicemail, she hangs up and calls the next tab. If someone answers, or a message comes back within minutes, she books.</p>
<p>Your Business Profile reports calls, website clicks, direction requests and messages, per {SRC['gbp']}, so you can see roughly how many people reach this stage. What it can’t tell you is how many you lost after they dialed. Call tracking and a missed-call log can, and they’re usually where the biggest leak in the whole map shows up. If that’s your gap, read {L('/blog/speed-to-lead-response-time-follow-up-crm/', 'our guide to speed-to-lead and follow-up')} before anything else.</p>
<p><b>The first visit.</b> The practice sees her son that afternoon, which on a 98-degree August Saturday in Houston means the waiting room had better be cool and the parking lot short. The work matters most, obviously. But the journey also includes parking, the check-in tablet, whether anyone explains the bill and whether the hygienist remembers the boy’s name at the end. These are the moments a review is written about.</p>
<p><b>Where it breaks:</b> paperwork that should have been sent by text before the visit, a surprise charge, a rushed checkout. <b>Fix:</b> pre-visit forms by text, a printed price sheet for common treatments, and a checkout script that books the next visit before they leave.</p>"""),

        ("Stages 7 and 8: the follow-up and the repeat visit", f"""<p><b>The follow-up.</b> Two hours after the visit, Dana gets a text: a thank-you, a check on her son and a link to leave a Google review. She leaves one that evening because the experience is fresh. A week later she gets an email with the whole family’s cleaning slots offered on the same morning.</p>
<p>Health care has extra rules on what you can send and how; our post on {L('/blog/hipaa-compliant-marketing-healthcare-houston/', 'HIPAA-compliant marketing')} covers the lines, and {L('/blog/sms-marketing-small-business-texas-rules/', 'our post on texting rules in Texas')} covers consent for any business.</p>
<p><b>The repeat visit and referral.</b> The family returns for cleanings. Dana mentions the practice in the neighborhood Facebook group when someone new asks for a dentist. That one post is worth more than a month of ads, and it only happens because every earlier stage held.</p>
<p><b>Where it breaks:</b> no next visit booked at checkout, reminders that go out once and stop, no easy way to refer. <b>Fix:</b> book before they leave, send reminders on a schedule, and give happy patients a line they can share. Our post on {L('/blog/how-to-get-repeat-customers/', 'how to get repeat customers')} has the full rhythm.</p>
<!--fig:leak-->"""),

        ("The full map, on one page", f"""<p>Here’s the whole worked example as a table. This is the version you’d print and tape to the wall behind the front desk.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Stage</th><th>Customer does</th><th>Customer thinks</th><th>Touchpoint</th><th>Where it breaks</th><th>What we change</th></tr></thead>
<tbody>
<tr><td>1. Trigger</td><td>Son chips a tooth</td><td>“We don’t even have a dentist here.”</td><td>None yet</td><td>Business is invisible before the need</td><td>New-mover mail, neighborhood presence</td></tr>
<tr><td>2. Search</td><td>Searches on her phone</td><td>“Who’s open today and close?”</td><td>Ads, map pack</td><td>Wrong hours, kids not mentioned</td><td>Special hours, services, weekend ads</td></tr>
<tr><td>3. Shortlist</td><td>Opens three tabs</td><td>“Which one looks right for us?”</td><td>Business Profiles</td><td>Too few reviews, no photos</td><td>Review habit, real office photos</td></tr>
<tr><td>4. Check</td><td>Reads reviews, opens site</td><td>“Do they take our insurance?”</td><td>Website on mobile</td><td>Slow page, answers buried</td><td>Top three answers above the fold</td></tr>
<tr><td>5. Contact</td><td>Calls at 10:40 Saturday</td><td>“If no one picks up, next.”</td><td>Phone, text</td><td>Voicemail, slow callback</td><td>Answer or text back within minutes</td></tr>
<tr><td>6. First visit</td><td>Brings her son in</td><td>“Is this going to cost a fortune?”</td><td>Front desk, chair, checkout</td><td>Paperwork, surprise bill</td><td>Forms by text, clear prices</td></tr>
<tr><td>7. Follow-up</td><td>Gets a text, leaves a review</td><td>“That was easier than expected.”</td><td>Text, email</td><td>No ask, or ask comes too late</td><td>Same-day thank-you with review link</td></tr>
<tr><td>8. Repeat and refer</td><td>Books family cleanings, tells neighbors</td><td>“This is our dentist now.”</td><td>Reminders, Facebook group</td><td>No next visit booked</td><td>Book at checkout, steady reminders</td></tr>
</tbody></table></div>
<!--fig:views-->"""),

        ("How do you make a customer journey map for your own business?", f"""<p>Give it one afternoon and work through these steps in order.</p>
<!--fig:process-->
<p><b>Pick the customer.</b> Choose the type that brings the most revenue or the one you want more of. A plumber in Humble or Kingwood might pick “homeowner with a water heater failure.” A boutique in The Woodlands might pick “gift shopper from out of town.” One map per type.</p>
<p><b>Talk to five recent customers.</b> Ask how they first realized they needed you, what they searched, who else they looked at, what almost made them choose someone else and what made them come back. Five short calls tell you more than a survey.</p>
<p><b>Pull the data you already have.</b> Your Business Profile shows the searches that surfaced you and the calls and website clicks it produced. Google Ads shows the exact words people typed in the search terms report, per {SRC['st']}. GA4 shows which pages people leave from. Your phone system shows missed calls. Our post on {L('/blog/how-to-find-your-target-audience/', 'finding your target audience')} helps with the who.</p>
<p><b>Walk it yourself.</b> On your phone, search the way your customer would. Read your own reviews. Fill out your own form. Call after hours. It’s often uncomfortable, and it’s the fastest way to find the leak.</p>
<p><b>Fill in the template, then pick one fix per month.</b> Start with the stage closest to the money. A leak at the contact stage costs more than one at the trigger stage, because those people were already choosing you.</p>"""),

        ("Blank customer journey template", f"""<p>Copy this into a spreadsheet or print it. Fill in one row per stage. Rename or merge stages if they don’t fit your business; a restaurant’s “check” stage might be the menu and photos, while a contractor’s might be an in-home estimate.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Stage</th><th>Customer does</th><th>Customer thinks or asks</th><th>Where they touch us</th><th>Evidence we have</th><th>Where it breaks</th><th>What we change, and who owns it</th></tr></thead>
<tbody>
<tr><td>1. Trigger</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>2. Search</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>3. Shortlist</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>4. Check</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>5. Contact</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>6. First purchase</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>7. Follow-up</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>8. Repeat and refer</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
</tbody></table></div>
<p>The “evidence” column is what keeps it honest. If a row’s evidence is “we think,” go get a real answer before you spend money fixing it.</p>"""),

        ("Where to start once the map is done", f"""<p>Most small businesses in Houston and The Woodlands that map their journey find the same pattern: the money spent at stage 2 is fine, and the leaks are at stages 4, 5 and 8. Too few reviews, a slow mobile page, unanswered calls and no plan for the second purchase. Those are cheaper to fix than buying more traffic, and they make every ad dollar after them work harder.</p>
<p>Our {L('/services/web-design-seo-pr/', 'web and SEO team')} works on the search and website stages, and our {L('/services/search-marketing/', 'search team')} handles the ads and Business Profile side. For businesses targeting the region’s newcomers, our {L('/blog/new-mover-marketing-the-woodlands-houston/', 'new-mover marketing guide')} covers stage 1 in detail.</p>
<p>If you’ve filled in the template and can see the leak but not the fix, or you’d like someone outside the business to walk the journey with fresh eyes, <a href="/contact/">get in touch</a>. Tell us who your best customer is and a senior strategist will build a plan around where they’re dropping off.</p>"""),
    ],
    "faq": [
        ("What are the stages of a customer journey for a local business?",
         "A practical version has eight stages: the trigger that creates the need, the first search, the shortlist, the check of reviews and website, the contact, the first purchase or visit, the follow-up, and the repeat purchase or referral. Some businesses merge stages, such as shortlist and check. The important part is that the map continues past the sale, because repeat business and referrals are where most local profit comes from."),
        ("What is the difference between a customer journey map and a sales funnel?",
         "A sales funnel counts how many people move from one step to the next, usually ending at the sale. A customer journey map describes what the customer does, thinks and touches at each step, and where the experience breaks, and it continues into repeat purchases and referrals. Use the funnel to find which stage loses the most people, then the journey map to understand why."),
        ("How long does it take to create a customer journey map?",
         "For one customer type, a small business can draft a useful map in an afternoon: an hour of short calls with five recent customers, an hour pulling Business Profile, website and phone data, and an hour walking the journey yourself and filling in the template. Plan to revisit it every six months, or after any big change like a new website, new location or new booking system."),
        ("What tools do I need to make a customer journey map?",
         "A spreadsheet or a printed table is enough. The useful inputs are free or already paid for: your Google Business Profile performance report, Google Analytics, the search terms report if you run Google Ads, your phone system’s missed-call log, and conversations with recent customers. Dedicated journey mapping software is built for large companies and rarely adds anything a small business needs."),
        ("How many customer journey maps does a small business need?",
         "Start with one, for the customer type that brings the most revenue or the one you most want more of. Once its biggest leaks are fixed, add a second for a different type, such as emergency customers versus planned ones, or residential versus commercial. Two or three maps cover most small businesses. More than that usually means the stages are similar enough to combine."),
    ],
    "figures": {
        "stages": {
            "type": "steps",
            "title": "Eight stages, one customer",
            "sub": "The small-business version of the customer journey",
            "steps": [["Trigger and search", "A need appears; they search on a phone."], ["Shortlist and check", "Two or three options; reviews, then websites."], ["Contact", "A call, form or message. Answered or lost."], ["First visit", "The work, the bill, the checkout."], ["Follow-up", "Thank-you, review ask, next step."], ["Repeat and refer", "Second purchase, a neighbor told."]],
            "alt": "Steps of a small business customer journey map for Houston and The Woodlands, from first search to repeat purchase",
            "caption": "Most funnels stop at the fourth box. Local businesses make their money in the last two.",
        },
        "map": {
            "type": "map",
            "title": "The Reyes family’s journey, on the map",
            "sub": "Hypothetical new movers in Cypress searching for a family dentist",
            "highlight": ["Cypress", "Katy", "Tomball", "Memorial", "Houston"],
            "alt": "Map of Greater Houston showing a hypothetical customer journey from a new home in Cypress to nearby businesses along 290 and the Grand Parkway",
            "caption": "New movers search within a few miles of home, along the roads they already drive.",
        },
        "check": {
            "type": "checklist",
            "title": "What a customer checks before calling",
            "sub": "Stage 4 for a family looking for a dentist",
            "items": ["Star rating of 4 or higher", "At least 20 reviews, some recent", "Real photos of the office and staff", "Do they see kids?", "Do they take our insurance?", "Open when we need them", "Page loads fast on a phone", "A way to call or book in one tap"],
            "alt": "Checklist of what customers check on reviews and websites before contacting a small business in Houston or The Woodlands",
            "caption": f"The first two lines come from {SRC['bl']}. The rest come from asking customers.",
        },
        "leak": {
            "type": "funnel",
            "title": "Where 100 searchers go",
            "stages": [["See the business", "100"], ["Shortlist it", "38"], ["Pass the review check", "24"], ["Call and get an answer", "15"], ["Book a second visit", "9"]],
            "note": "Illustrative example",
            "alt": "Funnel showing where customers drop out of a small business customer journey in Houston and The Woodlands",
            "caption": "Each drop is a row in the map. The steepest one is where to start.",
        },
        "views": {
            "type": "compare",
            "title": "How the business sees it vs. the customer",
            "left": {"title": "Business view", "items": ["We got a lead", "We did great work", "Visit complete", "They’ll come back if happy"]},
            "right": {"title": "Customer view", "items": ["I called three places", "I noticed the wait and the bill", "Nobody booked my next visit", "I forgot your name by spring"]},
            "alt": "Comparison of the business and customer views of the same customer journey for a Houston or The Woodlands small business",
            "caption": "The map is written from the right-hand column. That’s the whole trick.",
        },
        "process": {
            "type": "stats",
            "title": "One afternoon, one map",
            "stats": [["1", "customer type per map"], ["5", "recent customers to call"], ["8", "stages from trigger to referral"], ["1/mo", "fix to make, starting nearest the money"]],
            "note": "Our recommended method, not a benchmark",
            "alt": "Key numbers for creating a small business customer journey map in Houston or The Woodlands",
            "caption": "Small enough to finish this week, which is the point.",
        },
        "stat": {
            "type": "stats",
            "title": "What happens at the check stage",
            "stats": [["97%", "of consumers read reviews for local businesses"], ["47%", "won’t use one with under 20 reviews"], ["54%", "visit the website after good reviews"], ["20%", "contact the business directly"]],
            "note": "Source: BrightLocal Local Consumer Review Survey 2026",
            "alt": "Statistics on how customers check reviews and websites in the customer journey for Houston and The Woodlands businesses",
            "caption": "Half of the people who like your reviews still need your website to close the deal.",
        },
    },
}

POSTS = [P1, P2, P3]
