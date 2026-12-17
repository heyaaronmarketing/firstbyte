"""Batch 24 (module x_c): a ranked troubleshooting guide for Facebook/Meta ads that stopped working, and a math
explainer on what a good ROAS is, for Houston and The Woodlands businesses.

Research, troubleshooting post: Meta Business Help Center titles for About learning limited ("an indication that your
budget isn't being spent effectively"), Last Significant Edit metric and Business Support Home; Meta for Developers
creative fatigue webhook doc (fatigue rises with repeated exposure, falling CTR and rising cost per action; LOW/MEDIUM/
HIGH); Jon Loomer on the Creative fatigue (cost per result at least 2x its past level) and Creative limited (higher
but under 2x) Delivery labels (Sept. 15, 2025), on significant edits (Meta's $100 to $101 vs. $100 to $1,000 example),
on 2026 attribution defaults (7-day click, 1-day engage-through, 1-day view; March 2026 change so click-through counts
only link clicks) and on Ads Manager breakdowns (Time, Demographics, Delivery, Audience segments, Attribution;
Jan. 19, 2026 update); Meta for Developers Oct. 16, 2025 post (7-day and 28-day view windows removed from the Ads
Insights API on Jan. 12, 2026; frequency breakdowns limited to 6 months); Relevant Audience (Oct. 26, 2026) on ad
relevance diagnostics (quality, engagement rate, conversion rate ranking; about 500 impressions needed); PPC Land on
Meta's Oct. 21, 2026 peak-season post (roughly 50 conversions a week; under it about 28% more per purchase; weekly
budget / (cost per result x 50) ad set ceiling); Meta Q3 2026 results (impressions +10%, average price per ad +14%,
Oct. 21, 2026); Triple Whale BFCM 2025 Meta data (CPM $22.26, up about 7.8%); Meta payment-failure help; Fox 26 on
RODEOHOUSTON 2027 (March 2-21); NOAA hurricane season (June 1 to Nov. 30).

Research, ROAS post: Google Ads help on Target ROAS (target ROAS = conversion value per dollar of spend, 500% example,
15 conversions in 30 days for Search/Shopping) and conversion windows (30-day click default, 1-day view, 3-day
engaged-view); Triple Whale's Facebook ads benchmarks (median Meta ROAS 1.89, CPM $15.93, CTR 2.51%, Dec. 1, 2025 to
Nov. 30, 2026, 36,532 brands; industry ROAS: apparel 2.27, home and garden 2.30, food and beverage 1.60, pets 1.57,
beauty 1.52, health and wellness 1.42; updated Dec. 9, 2026), Google Ads benchmarks (3.16 overall Nov. 2025 to
Oct. 2026, down from 3.41) and "What's a good ROAS" (breakeven ROAS = 1 / margin before ads; median 2.22 Oct. 1, 2025
to Sept. 30, 2026; updated Oct. 26, 2026); WordStream 2026 Facebook ads benchmarks (lead ads CPL $27.39, CVR 8.54%;
home improvement $42.95, dentists $61.56, physicians $32.14; April 2025 to June 2026; updated Sept. 15, 2026); Texas
Comptroller local sales tax FAQ (6.25% state, up to 2% local, 8.25% max); Jon Loomer on Meta attribution 2026
(Incremental attribution model option); Meta's developer docs on Conversions API for CRM and Google's offline
conversion import help.
Left out: Meta's own wording for the Creative fatigue label (help page would not load; we cite Loomer's summary), any
Meta number for how long an ad "lasts", a local-services ROAS benchmark (none published that we trust), and Q4 CPM
lift vs. non-holiday months (no source gave a clean baseline).
"""

A = lambda url, name: f'<a href="{url}" target="_blank" rel="noopener">{name}</a>'  # noqa: E731

SRC = {
    # troubleshooting post
    "fatigue_loomer": A("https://www.jonloomer.com/creative-fatigue-meta-ads/", "Jon Loomer’s breakdown of the fatigue labels"),
    "fatigue_dev": A("https://developers.facebook.com/documentation/ads-commerce/marketing-api/ads-webhooks/creative-fatigue", "Meta’s developer documentation on creative fatigue"),
    "ranking": A("https://www.relevantaudience.com/facebook-ads/meta-ads-relevance-diagnostics-quality-engagement-conversion-ranking/", "Relevant Audience’s guide to the ranking columns"),
    "breakdowns": A("https://www.jonloomer.com/essential-breakdowns-meta-ads-manager/", "Jon Loomer’s guide to Ads Manager breakdowns"),
    "attr2026": A("https://www.jonloomer.com/meta-ads-attribution-2026/", "Jon Loomer’s 2026 attribution rundown"),
    "apiwin": A("https://developers.facebook.com/blog/post/2025/10/16/ads-insights-api-metric-availability-updates/", "Meta’s developer blog"),
    "edits": A("https://www.jonloomer.com/facebook-ads-edits-learning-phase/", "Meta’s own examples, collected by Jon Loomer"),
    "lse": A("https://www.facebook.com/business/help/942374239243867", "Last Significant Edit"),
    "ll": A("https://en-gb.facebook.com/business/help/269269737396981", "Meta’s help page on learning limited"),
    "peak": A("https://ppc.land/meta-says-ad-sets-under-50-weekly-conversions-cost-28-more-per-purchase/", "PPC Land’s report on Meta’s October 2026 peak-season post"),
    "q3": A("https://investor.atmeta.com/investor-news/press-release-details/2026/Meta-Reports-Third-Quarter-2026-Results/default.aspx", "Meta’s third-quarter 2026 results"),
    "bfcm": A("https://www.triplewhale.com/blog/facebook-ads-bfcm", "Triple Whale’s BFCM 2025 data"),
    "bsh": A("https://business.facebook.com/business-support-home", "Meta’s Business Support Home"),
    "pay": A("https://www.facebook.com/business/help/268196136699959", "Meta’s payment-failure help page"),
    "rodeo": A("https://www.fox26houston.com/news/2027-houston-rodeo-genre-calendar-concert-lineup", "Fox 26"),
    "noaa": A("https://www.noaa.gov/news-release/noaa-predicts-below-normal-2026-atlantic-hurricane-season", "NOAA"),
    # ROAS post
    "troas": A("https://support.google.com/google-ads/answer/6268637?hl=en", "Google’s Target ROAS help page"),
    "gwin": A("https://support.google.com/google-ads/answer/3123169?hl=en", "Google’s conversion window help"),
    "tw_meta": A("https://www.triplewhale.com/blog/facebook-ads-benchmarks", "Triple Whale’s Facebook ads benchmarks"),
    "tw_google": A("https://www.triplewhale.com/blog/google-ads-benchmarks", "Triple Whale’s Google Ads benchmarks"),
    "tw_good": A("https://www.triplewhale.com/blog/whats-a-good-roas", "Triple Whale"),
    "ws": A("https://www.wordstream.com/blog/facebook-ads-benchmarks-2026", "WordStream’s 2026 Facebook ads benchmarks"),
    "tax": A("https://comptroller.texas.gov/taxes/sales/faq/local.php", "the Texas Comptroller"),
    "capi": A("https://developers.facebook.com/docs/marketing-api/conversions-api/conversion-leads-integration", "Meta’s Conversions API for CRM"),
    "oci": A("https://support.google.com/google-ads/answer/2998031?hl=en", "Google’s offline conversion import"),
}

L = lambda href, text: f'<a href="{href}">{text}</a>'  # noqa: E731

POSTS = [
    # ------------------------------------------------------------------ post 1: troubleshooting, ranked
    {
        "slug": "why-facebook-ads-stopped-working",
        "title": "Why Did My Facebook Ads Stop Working? How to Diagnose and Fix It",
        "seo_title": "Why Did My Facebook Ads Stop Working? How to Fix It",
        "desc": "Facebook ads stopped working? Seven causes ranked by likelihood, with the exact Ads Manager columns that confirm each one and the fix, for Houston businesses.",
        "category": "Paid ads",
        "icons": ["Meta", "Facebook", "Instagram"],
        "art": "b3",
        "hero": "wrench",
        "hero_alt": "Illustration of a wrench for diagnosing Facebook ads that stopped working for Houston and The Woodlands businesses",
        "related": ["meta-ads-ecommerce-creative-testing-scaling", "facebook-lead-ads-bad-leads-fix-quality", "meta-ad-account-disabled-restricted-fix"],
        "sections": [
            (None, f"""<p>Our verdict, before you read anything else: it’s probably the creative. Not always, but more often than any other cause in the Meta accounts we’ve taken over in Houston and The Woodlands, and it’s the cheapest thing to check.</p>
<p><b>The short answer:</b> Facebook ads usually stop working for one of seven reasons, roughly in this order of likelihood: creative fatigue, a saturated audience, a tracking or attribution change, learning-phase resets from edits, a broken offer or landing page, seasonal auction costs, or an account or policy problem. Each one leaves a different fingerprint in Ads Manager.</p>
<p>That’s the useful part. You don’t have to guess. Each cause shows up in a specific column, breakdown or status, and once you know where to look, most diagnoses take under an hour. The fixes are different enough that guessing wrong costs real money: a new audience won’t fix a broken checkout, and new creative won’t fix a disabled payment method.</p>
<p>We ranked the causes by how often we find them, then put the quick checks first within each. Work down the list. Stop when one fits.</p>"""),

            ("Before anything else: did your ads stop working, or did the reporting change?", f"""<p>Three quick checks save a lot of wasted fixing.</p>
<p><b>Compare the right periods.</b> In Ads Manager, open the date picker, choose the last 14 days and tick Compare to set it against the 14 days before. Then do the same against the same two weeks last year if the account is old enough. A week of bad numbers inside a normal month is noise. Two weeks of steady decline is a trend.</p>
<p><b>Check what you’re measuring against.</b> Pull leads from your CRM, calls from your call tracking, or orders from Shopify for the same dates. If Ads Manager shows results falling by half while your phone rang the same as always, you have a reporting problem, which is cause three below. If both fell together, the ads really did slow down.</p>
<p><b>Check the volume.</b> Ten leads a week dropping to seven is not a collapse. At small numbers, random swings look dramatic. We don’t make big calls on an ad set with fewer than about 20 to 30 results in the window unless the drop is total.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>What you see in Ads Manager</th><th>Most likely cause</th><th>Where to confirm</th></tr></thead>
<tbody>
<tr><td>CTR falling week over week, CPM flat, frequency climbing</td><td>Creative fatigue</td><td>Delivery column, Breakdown by Time</td></tr>
<tr><td>Reach flattening, frequency climbing, CPM rising</td><td>Audience saturation</td><td>Reach and Frequency columns, Audience segments</td></tr>
<tr><td>Results down, but leads or sales in your CRM unchanged</td><td>Tracking or attribution change</td><td>Events Manager, Compare attribution settings</td></tr>
<tr><td>Delivery says Learning or Learning limited after changes</td><td>Learning-phase reset</td><td>Last significant edit column</td></tr>
<tr><td>Clicks steady, conversions collapse</td><td>Offer or landing page</td><td>Landing page views vs. link clicks, your website</td></tr>
<tr><td>CPM up across every ad set at once, CTR normal</td><td>Seasonal auction costs</td><td>CPM by week, same period last year</td></tr>
<tr><td>Spend near zero, ads not delivering</td><td>Account, payment or policy</td><td>Delivery column, Business Support Home</td></tr>
</tbody></table></div>"""),

            ("1. Creative fatigue: the most common reason Facebook ads stop working", f"""<p>The same people have seen the same ad too many times, so fewer of them click and Meta charges you more for each result. Meta’s own documentation says fatigue rises as an audience sees the same creative repeatedly and “usually shows up as a falling click-through rate and a rising cost per action,” per {SRC['fatigue_dev']}.</p>
<p><b>How to tell.</b> Start with the Delivery column at the ad level. Ads Manager can label an ad <i>Creative fatigue</i> when its cost per result is at least about twice what it has been, and <i>Creative limited</i> when it’s higher but less than double, per {SRC['fatigue_loomer']}. Those labels don’t always appear, so confirm it yourself:</p>
<ul>
<li>Open the Breakdown menu, choose Time, then Week, per {SRC['breakdowns']}.</li>
<li>Add the columns CTR (link click-through rate), CPM, Frequency and Cost per result. In the Columns menu, choose Customize columns and search for each.</li>
<li>Fatigue looks like this: CPM roughly flat, link CTR sliding for three or more weeks, frequency creeping up, cost per result following CTR up.</li>
</ul>
<p>The three ranking columns help too. Quality ranking, Engagement rate ranking and Conversion rate ranking compare your ad with others competing for the same audience, and they only show after an ad has about 500 impressions, per {SRC['ranking']}. An ad that slipped from Average to Below average on engagement is telling you people have stopped caring.</p>
<p><b>The fix.</b> New creative, and different creative, not the same video with a new headline. Change the hook, the format or the angle. A Spring roofing company that has run the same drone shot for four months might test a 20-second phone video of the owner on a roof explaining what hail damage looks like. For eCommerce brands, our {L('/blog/meta-ads-ecommerce-creative-testing-scaling/', 'Meta creative testing and scaling system')} covers how many ads to run and when to retire them, so we won’t repeat it here.</p>
<!--fig:fatigue-->"""),

            ("2. Audience saturation: you’ve reached everyone who’s going to respond", f"""<p>This one is related to fatigue but different. Fatigue is about one ad. Saturation is about the audience: there aren’t enough new people left in it, so every new ad is shown to the same crowd.</p>
<p>It’s common for local businesses with a tight radius. Say you run a med spa in Kingwood and target women 30 to 60 within eight miles. That pool, covering Kingwood, Humble, Atascocita and Porter, is a real number of people, but at a few thousand dollars a month you can reach a big share of them within weeks. Once you have, every extra dollar buys repeats.</p>
<!--fig:radius-->
<p><b>How to tell.</b> Add Reach, Impressions and Frequency, then break down by Week. Saturation shows as reach that stops growing while impressions keep going, so frequency climbs at the ad set level and across every ad in it, new ones included. CPM often drifts up too, because Meta has fewer cheap impressions left to find. If you run a sales campaign with audience segments set up, the Audience segments breakdown shows whether spend has slid toward existing customers, per {SRC['breakdowns']}.</p>
<p><b>The fix.</b> Widen the radius, loosen age limits or switch to broader targeting and let the creative do the qualifying. A business in The Woodlands stuck inside a 5-mile ring can usually go out to Spring, Conroe and Magnolia without hurting lead quality, since people already drive the Grand Parkway and I-45 for the right provider. If you genuinely can’t serve farther away, lower the budget to what the audience can absorb. Spending more into a saturated audience is how a $40 lead becomes a $110 lead.</p>"""),

            ("3. Tracking or attribution changed: the ads may be fine", f"""<p>This is the cause owners least expect and the one that leads to the worst decisions, because people pause ads that were working.</p>
<p>Meta changed how it counts results more than once in 2026. In March, click-through attribution was narrowed to conversions after a click on an ad <i>link</i>. Conversions after likes, comments or other clicks moved into a new engage-through window, per {SRC['attr2026']}. The default setting is now 7-day click, 1-day engage-through and 1-day view. Separately, Meta stopped returning 7-day view and 28-day view numbers through its reporting API on January 12, 2026, per {SRC['apiwin']}, so any dashboard tool built on those windows showed a drop that had nothing to do with customers.</p>
<p>The more common version is simpler: something broke. A website rebuild dropped the Meta pixel. A Shopify app update stopped sending purchase values. A form plugin changed and the thank-you page no longer loads.</p>
<p><b>How to tell.</b></p>
<ul>
<li>Open Events Manager and look at the event volume chart for your Lead or Purchase event. A cliff on one day usually means a site change, not a customer change.</li>
<li>Compare Ads Manager results with your CRM, booking system or store orders for the same dates.</li>
<li>In Ads Manager, use the Attribution breakdown (Breakdown by attribution settings) or the Compare attribution settings option to see how many results are click-through versus view-through. A big swing in that mix points to reporting.</li>
</ul>
<p><b>The fix.</b> Repair the tracking, then judge the ads on your own numbers for a few weeks. Our guide to {L('/blog/track-form-submissions-phone-calls-ga4-google-ads/', 'tracking form submissions and phone calls')} covers the setup, and if calls are your main lead source, {L('/blog/call-tracking-which-ads-make-phone-ring/', 'call tracking')} is the piece most Houston service businesses are missing.</p>"""),

            ("4. Learning-phase resets from your own edits", f"""<p>Meta’s system needs data to learn who converts. Meta says ad sets need roughly 50 conversions a week to learn, and in an October 2026 post said ad sets under that threshold ran about 28% more expensive per purchase, per {SRC['peak']}. Meta didn’t publish its method for that figure, so treat it as directional. Every significant edit restarts the clock.</p>
<p>What counts as significant? Meta’s own example: raising a budget from $100 to $101 isn’t likely to send an ad set back into learning, while $100 to $1,000 may, per {SRC['edits']}. Changes to targeting, creative, the optimization event, adding a new ad or a long pause are the usual triggers.</p>
<p><b>How to tell.</b> Look at the Delivery column at the ad set level. <i>Learning</i> means it’s still gathering data. <i>Learning limited</i> is, in Meta’s words, “an indication that your budget isn’t being spent effectively,” per {SRC['ll']}. Then add the {SRC['lse']} column. If performance dropped the same week someone edited things, you have your answer.</p>
<p>Use Meta’s own formula to see whether your structure can ever exit learning: weekly budget divided by (cost per result × 50) is about the most ad sets your budget can support, per the same {SRC['peak']}. At $1,500 a week and a $30 cost per lead, that’s one ad set. We see plenty of local accounts with that budget running five.</p>
<p><b>The fix.</b> Consolidate ad sets. Batch your edits into one day a week instead of tweaking daily. Raise budgets in steps rather than jumps. If you have too few conversions to ever reach 50 a week, optimize for an earlier, more frequent event and switch once volume allows. And then leave it alone for a week, which is the hardest part.</p>
<!--fig:decision-->"""),

            ("5. The offer or landing page broke, and the ads took the blame", f"""<p>Ads get blamed for problems that happen after the click. If people still click at the same rate but stop converting, the ad is doing its job.</p>
<p><b>How to tell.</b> Add Link clicks, Landing page views and your result columns. Divide landing page views by link clicks. If that ratio drops, people are clicking and leaving before the page loads, which usually means a slow or broken page. If landing page views hold but results fall, the page loads and doesn’t persuade, or the form fails.</p>
<!--fig:leak-->
<p>Then go look. Fill out your own form on your phone, on cellular data, not office Wi-Fi. Check whether the price changed, the product sold out, the promo code expired or the booking calendar shows no openings until February. We’ve seen all of these in accounts we’ve audited, and none of them show up in Ads Manager as anything but “worse results.”</p>
<p><b>The fix.</b> Fix the page or the offer before touching the ads. Our {L('/blog/landing-pages-101/', 'landing page basics')} cover what the page needs. If the leads still come in but they’re junk, that’s a different problem with its own fixes, covered in our guide to {L('/blog/facebook-lead-ads-bad-leads-fix-quality/', 'bad Facebook leads')}. And if leads come in and nobody calls them back for a day, {L('/blog/speed-to-lead-response-time-follow-up-crm/', 'speed to lead')} matters more than any ad change.</p>"""),

            ("6. Seasonality and auction costs: everyone else showed up", f"""<p>Sometimes nothing in your account changed. More advertisers entered the auction and every impression got more expensive. Meta’s average price per ad rose 14% year over year in the third quarter of 2026, while ad impressions grew 10%, per {SRC['q3']}. Around Black Friday the jump is sharper: across Triple Whale’s brands, Meta CPMs during BFCM 2025 averaged $22.26, up about 7.8% from the year before, per {SRC['bfcm']}.</p>
<!--fig:auction-->
<p>Houston has its own calendar on top of the national one. RODEOHOUSTON runs March 2 to 21, 2027, per {SRC['rodeo']}, and it pulls evenings and attention away from a lot of service businesses. Hurricane season runs June 1 to Nov. 30, per {SRC['noaa']}, and a storm in the Gulf can swamp every feed with news for a week. August heat changes who’s shopping for what, and a boutique on Market Street in The Woodlands feels December very differently from a plumber in Pearland. A pool builder in Cypress and an HVAC company in Tomball don’t have the same slow months.</p>
<p><b>How to tell.</b> CPM rises across every campaign at the same time, while link CTR and on-site conversion rate stay about where they were. Compare the same weeks last year. If CPM rose about the same amount then and recovered in January, you’re looking at the calendar.</p>
<p><b>The fix.</b> Don’t rebuild a working account because December got expensive. Decide whether the higher cost per result still pays. Sometimes the right move is to spend less until mid-January, and sometimes, for a retailer in Q4, it’s worth paying more because buyers are actually buying. Our {L('/blog/seasonal-marketing-greater-houston/', 'guide to Houston’s marketing seasons')} lays out the busy and slow months by industry.</p>"""),

            ("7. Account, payment or policy problems", f"""<p>The least likely cause, and the easiest to spot, because spend drops to near zero instead of drifting.</p>
<p><b>How to tell.</b> The Delivery column says something other than Active: Rejected, Not delivering, Ad account disabled or a billing message. Check {SRC['bsh']} for restrictions on the ad account, the Page or your own profile. A failed card can disable an ad account; Meta’s steps are on {SRC['pay']}.</p>
<p>A policy flag can also cut delivery without stopping it. Ads in special categories, like housing, employment, credit and some health topics, get narrower targeting, and an edit that adds a restricted claim can send a once-approved ad back to review.</p>
<p><b>The fix.</b> Payment problems usually clear within a day once the card works. Restrictions take longer. Our walkthrough of {L('/blog/meta-ad-account-disabled-restricted-fix/', 'a disabled or restricted Meta ad account')} covers the review process and what an appeal can and can’t fix.</p>"""),

            ("How long should you wait before changing a Facebook ad that isn’t working?", f"""<p>Long enough to know the drop is real, short enough to stop the bleeding. Our rule of thumb: give a new ad set about a week and around 50 results before judging it, which matches Meta’s learning guidance. For an established ad set that suddenly drops, look at the last 7 days against the prior 7 and the same week last year. If the drop holds for a full week and you can name the cause from the list above, act.</p>
<p>What you shouldn’t do is change five things on a Tuesday afternoon. If you swap the creative, widen the audience and double the budget at the same time, you’ve reset learning and you’ll never know which change helped.</p>
<!--fig:panic-->"""),

            ("Which fix to try first, and when to get help", f"""<p>Work in this order: confirm the drop is real, check for account problems (two minutes), check tracking (fifteen), then look at creative and audience, then edits, then the page, then the calendar. The early checks are quick and rule out the causes that make every later fix pointless.</p>
<!--fig:triage-->
<p>Most owners can run this list themselves in an afternoon. Where it gets harder is when two causes overlap, which is common: a tired ad and a broken tracking event at the same time, or a seasonal CPM spike landing on an account already stuck in learning. That’s where an outside read helps. Our {L('/services/paid-social-advertising/', 'paid social team')} runs Meta accounts for businesses across Houston and The Woodlands, and the diagnosis above is how we start every account we take over.</p>
<p>If you’ve worked through the list and still can’t tell why your Facebook ads went quiet, <a href="/contact/">get in touch</a>, tell us what changed and when, and a senior strategist will put together a plan to fix it.</p>"""),
        ],
        "faq": [
            ("Why did my Facebook ads suddenly stop getting leads?",
             "Check the Delivery column first. If ads are rejected, not delivering or the account has a billing issue, spend drops to near zero. If spend is normal, open Events Manager and see whether your Lead event stopped firing, which usually follows a website or form change. If tracking works, compare link CTR, frequency and CPM week by week to see whether the creative or the audience has worn out."),
            ("How often should I change my Facebook ad creative?",
             "There’s no fixed schedule. Change it when the data says so: link CTR falling for two or three weeks, frequency rising and cost per result climbing while CPM stays flat. Small local audiences wear out creative faster than broad ones. In accounts we run, we try to add new creative before the old ads fade, so the ad set always has something fresh to shift budget toward."),
            ("What is a good frequency for Facebook ads?",
             "Meta doesn’t publish a target, and the right number depends on the audience and the offer. A retargeting audience of recent website visitors can handle a much higher frequency than a cold audience. Watch the trend instead of the number: if frequency keeps climbing while link CTR falls and cost per result rises, the audience has seen the ad too often and it’s time for new creative or a wider audience."),
            ("Does editing a Facebook ad reset the learning phase?",
             "Significant edits do. Changing targeting, the creative, the optimization event or the bid strategy, adding a new ad, or a large budget jump can send an ad set back into learning. Meta’s own example says a $100 to $101 budget change likely won’t, while $100 to $1,000 may. Batch your edits into one day a week and leave the ad set alone afterward so it can settle."),
            ("Why are my Facebook ad costs going up in December?",
             "More advertisers compete for the same feeds during the holidays, so CPMs rise. Triple Whale measured average Meta CPMs of $22.26 during BFCM 2025, and Meta reported a 14% year-over-year rise in average price per ad in the third quarter of 2026. If CTR and conversion rate are steady while CPM climbs, the calendar is the cause. Decide whether the higher cost still pays before rebuilding anything."),
        ],
        "figures": {
            "fatigue": {
                "type": "columns",
                "title": "What creative fatigue looks like, week by week",
                "sub": "Link CTR on one ad, as a share of its first week",
                "labels": ["Wk 1", "Wk 2", "Wk 3", "Wk 4", "Wk 5", "Wk 6", "Wk 7"],
                "values": [100, 96, 88, 79, 70, 61, 55],
                "highlight": [4, 5, 6],
                "y_label": "CTR index",
                "note": "Illustrative example",
                "alt": "Column chart showing link click-through rate declining over seven weeks on a fatigued Facebook ad for a Houston business",
                "caption": "A slow slide with flat CPM is fatigue. A one-day cliff is something else, usually tracking.",
            },
            "radius": {
                "type": "map",
                "title": "Small radius, fast saturation",
                "sub": "An 8-mile ring around Kingwood covers a few towns and runs out of new people quickly",
                "highlight": ["Kingwood", "Humble", "Atascocita", "Porter", "New Caney"],
                "alt": "Map of northeast Houston showing a small Facebook ad targeting radius around Kingwood, Humble and Atascocita that saturates quickly",
                "caption": "Tight local targeting caps how much you can spend before frequency climbs. Widening toward Spring or The Woodlands is often the cheaper fix.",
            },
            "decision": {
                "type": "steps",
                "title": "A quick decision path for a sudden drop",
                "sub": "Answer each question in order and stop at the first yes",
                "steps": [["Spend near zero?", "Check Delivery and Business Support Home for rejections, billing or restrictions."], ["CRM steady, Meta down?", "Tracking or attribution. Check Events Manager and attribution breakdowns."], ["Edited in the last week?", "Learning reset. Check Last significant edit and the Delivery status."], ["CTR falling, CPM flat?", "Creative fatigue. Ship new creative with a different hook."], ["Reach flat, frequency up?", "Audience saturation. Widen targeting or lower budget."], ["Clicks fine, results down?", "Offer or landing page. Test the form yourself on a phone."]],
                "alt": "Decision steps for diagnosing why Facebook ads stopped working for a Houston or The Woodlands business",
                "caption": "If none of these fit and CPM rose everywhere at once, it’s the season.",
            },
            "leak": {
                "type": "funnel",
                "title": "Where a landing page problem shows up",
                "stages": [["Impressions", "40,000"], ["Link clicks", "600"], ["Landing page views", "330"], ["Form starts", "40"], ["Leads", "12"]],
                "note": "Illustrative example",
                "alt": "Funnel showing Facebook ad clicks lost before the landing page loads for a The Woodlands service business",
                "caption": "Only 55% of clicks became page views here. That’s a page speed or redirect problem, and no new ad fixes it.",
            },
            "auction": {
                "type": "stats",
                "title": "The auction got pricier, for everyone",
                "stats": [["+14%", "Meta average price per ad, Q3 2026 vs. Q3 2025"], ["+10%", "Meta ad impressions over the same period"], ["$22.26", "average Meta CPM during BFCM 2025"], ["~50", "conversions a week Meta says an ad set needs"]],
                "note": "Sources: Meta Q3 2026 results, Triple Whale, PPC Land",
                "alt": "Statistics on rising Meta ad costs in 2026 that affect Facebook ad performance for Houston businesses",
                "caption": "When cost rises everywhere at once, compare against last year before you blame your ads.",
            },
            "panic": {
                "type": "compare",
                "title": "Panic fixes vs. diagnosed fixes",
                "left": {"title": "Panic fixes", "items": ["Change audience, creative and budget at once", "Pause the account for two weeks", "Duplicate the ad set five times", "Judge on two days of data", "Trust Ads Manager over your CRM"]},
                "right": {"title": "Diagnosed fixes", "items": ["Change one thing tied to one cause", "Keep spend steady while you check", "Consolidate into fewer ad sets", "Judge on a week and enough results", "Reconcile Meta with real leads and sales"]},
                "alt": "Comparison of panic changes and diagnosed fixes for Facebook ads that stopped working in Houston and The Woodlands",
                "caption": "Panic fixes reset learning and hide which change mattered. One change at a time is slower and almost always cheaper.",
            },
            "triage": {
                "type": "checklist",
                "title": "Your one-hour Ads Manager triage",
                "sub": "Run it in this order before changing anything",
                "items": ["Date picker set to last 14 days with Compare on", "Results matched against CRM, calls or orders", "Delivery column checked at campaign, ad set and ad level", "Events Manager event volume checked for a cliff", "Breakdown by Time, then Week, on CTR, CPM and frequency", "Reach and frequency checked at the ad set level", "Last significant edit column added", "Landing page views divided by link clicks", "Your own form tested on a phone over cellular", "CPM compared with the same weeks last year"],
                "alt": "Checklist for diagnosing Facebook and Instagram ads that stopped working, for Houston and The Woodlands business owners",
                "caption": "Save this as a column preset in Ads Manager and the next diagnosis takes 20 minutes.",
            },
        },
    },

    # ------------------------------------------------------------------ post 2: ROAS math explainer
    {
        "slug": "what-is-a-good-roas",
        "title": "What Is a Good ROAS? Return on Ad Spend Explained With Real Math",
        "seo_title": "What Is a Good ROAS? Return on Ad Spend, With Real Math",
        "desc": "What is a good ROAS? Break-even ROAS by margin, worked examples for eCommerce, lead gen and local services, why platform ROAS lies, and 2026 benchmarks.",
        "category": "Paid ads",
        "icons": ["Meta", "Google Ads", "Google Analytics"],
        "art": "b2",
        "hero": "scale",
        "hero_alt": "Illustration of a balance scale for return on ad spend math for Houston and The Woodlands businesses",
        "related": ["marketing-that-pays-for-itself", "understanding-cost-per-lead", "meta-ads-ecommerce-creative-testing-scaling"],
        "sections": [
            (None, f"""<p>1.6. That’s a ROAS that can make one Houston business rich and put another out of business. The number alone tells you almost nothing until you know the margin behind it.</p>
<p><b>The short answer:</b> a good ROAS is one above your break-even ROAS, which is 1 divided by your profit margin before ad costs. A business with a 50% margin breaks even at 2.0. One with a 25% margin needs 4.0. Across 36,532 eCommerce brands, the median Meta ROAS over the past year was 1.89, per {SRC['tw_meta']}.</p>
<p>So when someone tells you “a good ROAS is 4,” they’re quoting a rule of thumb that fits some businesses and is badly wrong for others. This post is the math, with three worked examples by business type, the reasons the ROAS in Ads Manager isn’t the ROAS in your bank account, and the benchmarks we’d actually trust.</p>
<p>If you’re after the bigger question of how much you can pay for a customer over their lifetime, our post on {L('/blog/marketing-that-pays-for-itself/', 'marketing that pays for itself')} covers it. This one stays on ROAS.</p>"""),

            ("What is ROAS, and how do you calculate it?", f"""<p>ROAS is revenue from ads divided by what you spent on those ads.</p>
<p style="text-align:center"><b>ROAS = revenue attributed to ads ÷ ad spend</b></p>
<p>Spend $1,000, get $3,000 in sales, and your ROAS is 3.0, sometimes written 3:1 or 300%. Google Ads uses the percentage version. Its own example: $5 in sales for every $1 in ad spend is a 500% target ROAS, per {SRC['troas']}.</p>
<p>Where to find it:</p>
<ul>
<li><b>Meta Ads Manager:</b> the Purchase ROAS column. Open Columns, then Customize columns, and search “ROAS.”</li>
<li><b>Google Ads:</b> the Conv. value / cost column. Multiply by 100 for the percentage Google uses in Target ROAS bidding.</li>
<li><b>Shopify or your store:</b> it doesn’t calculate ROAS for you. You divide revenue by spend yourself, which is the better number anyway.</li>
</ul>
<p>Two things ROAS ignores, and they’re why the formula fools people: your costs, and whether the ads caused the sale. The rest of this post deals with both.</p>"""),

            ("What is break-even ROAS?", f"""<p>Break-even ROAS is the point where ad-driven sales exactly cover the cost of the goods, the costs of fulfilling the order and the ads. Below it, every sale loses money. Triple Whale writes it as <b>break-even ROAS = 1 ÷ margin before ads</b>, per {SRC['tw_good']}, and it’s the single most useful number in this post.</p>
<p>“Margin before ads” means what’s left from a sale after product cost, shipping, payment processing, packaging, discounts and returns. Not after rent and salaries. Those are fixed costs, and they’re paid from the profit above break-even.</p>
<!--fig:breakeven-->
<div class="tbl bp-tbl"><table>
<thead><tr><th>Margin before ads</th><th>Break-even ROAS</th><th>Typical of</th></tr></thead>
<tbody>
<tr><td>20%</td><td>5.0</td><td>Electronics, resold name brands, thin-margin retail</td></tr>
<tr><td>30%</td><td>3.3</td><td>Furniture, appliances, some home goods</td></tr>
<tr><td>40%</td><td>2.5</td><td>Apparel and accessories, gift shops</td></tr>
<tr><td>50%</td><td>2.0</td><td>Private-label products, many boutiques</td></tr>
<tr><td>65%</td><td>1.5</td><td>Supplements, skincare, own-brand beauty</td></tr>
<tr><td>80%</td><td>1.25</td><td>Digital products, many services</td></tr>
</tbody></table></div>
<p>The “typical of” column is our rough read, not a benchmark; your margin is the only one that matters. Work it out from your last 90 days of orders, not from your list price.</p>"""),

            ("Worked example 1: a Woodlands eCommerce brand", f"""<p>Say you run an online boutique out of The Woodlands selling women’s apparel, with most orders shipping across Texas. Here’s one average order, worked line by line.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Line</th><th>Amount</th><th>Running margin</th></tr></thead>
<tbody>
<tr><td>Average order, before tax</td><td>$90.00</td><td>$90.00</td></tr>
<tr><td>Product cost</td><td>−$31.50</td><td>$58.50</td></tr>
<tr><td>Shipping and packaging you pay</td><td>−$9.00</td><td>$49.50</td></tr>
<tr><td>Payment processing, about 3%</td><td>−$2.70</td><td>$46.80</td></tr>
<tr><td>Returns, 10% of orders refunded</td><td>−$9.00</td><td>$37.80</td></tr>
<tr><td>Margin before ads</td><td></td><td>$37.80 (42%)</td></tr>
</tbody></table></div>
<p>Those are illustrative numbers, so plug in your own. With these, break-even ROAS is 1 ÷ 0.42 = 2.38. At 2.38, ads pay for themselves and nothing more. At 3.0, every $1,000 in ad spend produces $3,000 in sales, $1,260 in margin and $260 in profit toward rent and payroll. At 2.0, the same $1,000 loses $160.</p>
<p>Now compare with the benchmark. Triple Whale’s median Meta ROAS for apparel and accessories was 2.27, per {SRC['tw_meta']}. That median brand, with our example’s margin, would be losing a little on every order its Meta ads claim. That’s more common than people admit, and it’s often fine if the first order brings a repeat customer. It’s not fine if you don’t know it’s happening.</p>
<p>One Texas wrinkle. Sales tax here is 6.25% state plus up to 2% local, a maximum of 8.25%, per {SRC['tax']}, which is the rate in Houston. Depending on how your store sends purchase values to Meta and Google, the reported revenue can include tax and shipping you collected but never keep. On a $90 order with 8.25% tax and $8 shipping charged to the customer, that’s about $15 of “revenue” that isn’t yours, enough to make a 2.4 look like a 2.8.</p>"""),

            ("Worked example 2: lead generation, where there’s no revenue in the ad account", f"""<p>Most lead-gen businesses can’t see ROAS in Ads Manager at all, because the ad produces a form fill, not a sale. You have to build the revenue side yourself.</p>
<p>Say you’re a Houston injury chiropractor, a remodeler or a B2B services firm running Meta lead ads. The math:</p>
<ul>
<li><b>Value per lead = close rate × average first-sale revenue × margin.</b></li>
<li>If 1 in 8 leads becomes a client (12.5%), the average first engagement is $2,400 and your margin on it is 55%, each lead is worth 0.125 × $2,400 × 0.55 = $165 in margin.</li>
<li>Your break-even cost per lead is $165. Your break-even ROAS on revenue is 1 ÷ 0.55 = 1.8.</li>
</ul>
<p>Now test it against real costs. The median Facebook lead ads cost per lead was $27.39 across industries, $42.95 for home improvement and $61.56 for dentists, per {SRC['ws']}. At $43 a lead, our example spends $344 to win one $2,400 client: a ROAS of 7.0 on first-sale revenue. Comfortable. At a 1-in-25 close rate, the same leads cost $1,075 per client and the ROAS is 2.2. Barely above water.</p>
<p>That’s why close rate moves lead-gen ROAS more than cost per lead does. For what a lead should cost in your category, see our breakdown of {L('/blog/understanding-cost-per-lead/', 'cost per lead')}.</p>
<p>To get real ROAS into the ad platforms, send closed deals back. Meta’s {SRC['capi']} and {SRC['oci']} both let you report which leads became revenue, so bidding can learn from sales instead of form fills.</p>
<!--fig:leadmath-->"""),

            ("Worked example 3: a local service business in Spring or Cypress", f"""<p>Local service businesses have a different trap: the first ticket is small and the customer is worth a lot more over time.</p>
<p>Picture an HVAC company serving Spring, Cypress and Tomball. A Google Ads campaign for “AC repair near me” brings in a repair call worth $380 on average, at about a 50% margin after parts and labor. Break-even ROAS on that first job is 2.0. If the campaign’s ROAS on first tickets is 1.6, it looks like a loser.</p>
<p>But some of those customers sign up for a $180-a-year maintenance plan, and some replace the system within a few years. Say 30% join the plan and keep it for three years, and 1 in 20 buys a $9,000 replacement within that time. Per 100 repair customers:</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Revenue source</th><th>Per 100 customers</th><th>Per customer</th></tr></thead>
<tbody>
<tr><td>First repair, $380 each</td><td>$38,000</td><td>$380</td></tr>
<tr><td>Maintenance plans, 30 × $180 × 3 years</td><td>$16,200</td><td>$162</td></tr>
<tr><td>Replacements, 5 × $9,000</td><td>$45,000</td><td>$450</td></tr>
<tr><td>Three-year revenue</td><td>$99,200</td><td>$992</td></tr>
</tbody></table></div>
<p>Illustrative example. On three-year revenue, the same campaign’s ROAS is about 4.2, not 1.6. Margins differ by line (replacements usually carry less margin than plans), so don’t treat 4.2 as profit, but the direction is clear: judging a Houston HVAC, plumbing or pest control campaign on first-ticket ROAS will make you cut the campaigns that build the business. Track which customers came from which campaign in your field software, so you can measure this instead of guessing.</p>
<!--fig:ltv-->"""),

            ("Why is my ROAS in Ads Manager different from my real ROAS?", f"""<p>Because the platform is grading its own homework, with generous rules. Five gaps show up in almost every account we audit.</p>
<ol>
<li><b>Attribution windows.</b> Meta’s default credits a sale within 7 days of a click, 1 day of an engagement or 1 day of simply seeing the ad, per {SRC['attr2026']}. Google’s default click window is 30 days, with a 1-day view window and a 3-day engaged-view window for video, per {SRC['gwin']}. Some of those buyers would have bought anyway.</li>
<li><b>Double counting.</b> A customer sees your Instagram ad, later searches your name on Google and buys. Meta claims the sale. Google claims it too. Add up platform revenue and you’ll often find more than your store actually sold.</li>
<li><b>Tax, shipping and gift cards.</b> As in the example from The Woodlands, reported values can include money you don’t keep.</li>
<li><b>Returns and cancellations.</b> The pixel fires at checkout. It doesn’t un-fire when the dress comes back.</li>
<li><b>Existing customers.</b> Retargeting and broad campaigns reach people who already buy from you. Platform ROAS counts their repeat orders as ad-driven.</li>
</ol>
<!--fig:gap-->
<p>The fix isn’t to ignore platform ROAS. It’s still the best signal for comparing one ad or campaign against another inside the same platform. For judging whether ads are making money overall, use <b>blended ROAS</b>, sometimes called MER: total store revenue divided by total ad spend across every platform, from your own books. If blended ROAS holds steady while Meta’s number climbs, Meta is taking credit, not adding sales. Meta also offers an Incremental attribution setting that tries to count only conversions the ads caused, per {SRC['attr2026']}, which is worth comparing against the standard view.</p>"""),

            ("What is a good ROAS by platform and industry?", f"""<p>Benchmarks are useful for one thing: telling you if your number is in the normal range. They are not targets, because they don’t know your margin. With that said, here are the most current numbers we trust.</p>
<!--fig:headline-->
<p>Across 36,532 brands from Dec. 1, 2025 to Nov. 30, 2026, median Meta ROAS was 1.89, per {SRC['tw_meta']}. Google Ads ran higher at 3.16 for November 2025 through October 2026, down from 3.41 the year before, per {SRC['tw_google']}. Google’s number is higher partly because search catches people already looking to buy, and partly because branded searches (people typing your name) are cheap and convert well. Strip branded campaigns out and Google ROAS usually falls.</p>
<p>Three caveats. These are eCommerce brands using one analytics tool, many of them larger than a typical small business in Houston or The Woodlands. They’re platform-reported, so every gap in the previous section applies. And they’re medians: half the brands did worse.</p>
<!--fig:bench-->
<p>For lead-gen and local service businesses, published ROAS benchmarks barely exist, because most of those businesses never connect revenue to the ad account. Use cost per lead and cost per customer instead, as in worked example 2.</p>"""),

            ("Should you use ROAS, blended ROAS or cost per lead?", f"""<p>It depends on what your business sells and how fast.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Business type</th><th>Primary metric</th><th>Check it against</th></tr></thead>
<tbody>
<tr><td>eCommerce, Shopify or WooCommerce</td><td>Platform ROAS by campaign</td><td>Blended ROAS from store revenue, weekly</td></tr>
<tr><td>Retail with a physical store in Houston</td><td>Blended ROAS, online plus in-store</td><td>Store traffic and POS sales by week</td></tr>
<tr><td>Lead gen (legal, medical, B2B, remodeling)</td><td>Cost per lead and cost per client</td><td>ROAS on closed revenue from your CRM</td></tr>
<tr><td>Local home services</td><td>Cost per booked job</td><td>Revenue per customer over 1 to 3 years</td></tr>
<tr><td>Restaurants and hospitality</td><td>Cost per reservation or order</td><td>Blended sales vs. the same weeks last year</td></tr>
</tbody></table></div>
<p>If you run Google Shopping, the setup side is in our {L('/blog/google-shopping-ads-shopify-setup-guide/', 'Shopify and Google Shopping guide')}. Email and text flows often produce the highest ROAS a store has, because the audience is already yours; our post on {L('/blog/ecommerce-email-sms-flows-klaviyo/', 'Klaviyo flows')} covers the ones worth building. And if you’re still deciding how much to spend at all, start with {L('/blog/set-a-marketing-budget-small-business/', 'setting a marketing budget')}.</p>"""),

            ("How to set your own ROAS target", f"""<p>Five steps, about an hour with your last 90 days of numbers.</p>
<!--fig:target-->
<p>A note on using the target in Google’s Target ROAS bidding. Google needs at least 15 conversions in the past 30 days for Search and Shopping campaigns, per {SRC['troas']}. Set the target near what the campaign already achieves, then move it in small steps. Setting it at your dream number on day one usually means the campaign stops spending.</p>
<p>We work through this math with every eCommerce and lead-gen client before we touch bids, for brands in Houston, The Woodlands and well beyond Texas. Our {L('/services/search-marketing/', 'search')} and {L('/services/paid-social-advertising/', 'paid social')} teams set targets from your margins, not from a blog benchmark.</p>
<p>If your ad platforms say the ads are working and your bank account isn’t so sure, <a href="/contact/">get in touch</a>, share your margins and spend, and a senior strategist will build a plan around the ROAS your business actually needs.</p>"""),
        ],
        "faq": [
            ("Is a ROAS of 2 good?",
             "It depends on your margin. A ROAS of 2 means $2 in sales for every $1 in ads, which breaks even at a 50% margin before ad costs. For a skincare brand with 65% margins it’s profitable. For an electronics store at 20% margins it loses money on every sale. Work out your break-even ROAS, 1 divided by your margin, and compare against that rather than a general rule."),
            ("What is the difference between ROAS and ROI?",
             "ROAS divides revenue by ad spend and ignores every other cost. ROI subtracts all costs, including product, shipping, fees and the ads, then divides the profit by what you invested. A campaign can show a ROAS of 3 and a negative ROI if margins are thin. ROAS is good for comparing campaigns quickly; ROI tells you whether the business made money."),
            ("How do you calculate break-even ROAS?",
             "Divide 1 by your margin before ad costs. Start with average order revenue, subtract product cost, shipping, packaging, payment fees, discounts and expected returns, then divide what’s left by the revenue. If that margin is 40%, break-even ROAS is 1 divided by 0.40, or 2.5. Any ROAS above 2.5 contributes profit; anything below loses money on each order."),
            ("What is blended ROAS or MER?",
             "Blended ROAS, often called marketing efficiency ratio or MER, is total revenue divided by total ad spend across all platforms, using your own sales records instead of each platform’s reporting. It avoids double counting when Meta and Google both claim the same sale. Many eCommerce brands watch platform ROAS to compare campaigns and blended ROAS to judge whether advertising overall is paying."),
            ("Why does Google Ads show a higher ROAS than Facebook?",
             "Search ads reach people already looking for what you sell, and branded searches for your business name convert very well at low cost, which lifts Google’s average. Triple Whale’s 2026 data shows a median Google Ads ROAS of 3.16 against 1.89 on Meta. Meta often creates demand that later converts through search, so judging Meta on its own reported ROAS can undercount what it contributes."),
        ],
        "figures": {
            "breakeven": {
                "type": "bars",
                "title": "Break-even ROAS by margin",
                "sub": "1 ÷ margin before ads. Below the bar, each sale loses money.",
                "items": [["20% margin", 5.0, "5.0"], ["30% margin", 3.33, "3.33"], ["40% margin", 2.5, "2.5"], ["50% margin", 2.0, "2.0"], ["65% margin", 1.54, "1.54"], ["80% margin", 1.25, "1.25"]],
                "highlight": [2, 3],
                "note": "Formula from Triple Whale; margins are examples",
                "alt": "Bar chart of break-even ROAS at different profit margins for Houston and The Woodlands eCommerce and service businesses",
                "caption": "Halve your margin and the ROAS you need doubles. That’s why the same ad result can be great for one store and a loss for another.",
            },
            "leadmath": {
                "type": "steps",
                "title": "Turning leads into a ROAS number",
                "sub": "The math for lead-gen businesses that can’t see revenue in Ads Manager",
                "steps": [["Count leads", "Pull 90 days of leads by source from your CRM or call tracking."], ["Find close rate", "Clients won ÷ leads, by source. Meta and Google usually differ."], ["Price the client", "Average first-sale revenue, then multiply by your margin."], ["Get value per lead", "Close rate × revenue × margin. This is your break-even CPL."], ["Send sales back", "Report closed deals to Meta and Google so bidding learns from revenue."]],
                "alt": "Steps for calculating return on ad spend from leads for Houston and The Woodlands lead generation businesses",
                "caption": "Close rate is the lever. Doubling it does more for ROAS than halving cost per lead.",
            },
            "ltv": {
                "type": "columns",
                "title": "Same campaign, two ROAS numbers",
                "sub": "An HVAC campaign judged on first tickets vs. three-year revenue",
                "labels": ["First-ticket ROAS", "Break-even", "3-year ROAS"],
                "values": [32, 40, 84],
                "highlight": [2],
                "y_label": "ROAS x 20",
                "note": "Illustrative example: 1.6 first-ticket, 2.0 break-even, about 4.2 over three years",
                "alt": "Column chart comparing first-ticket and three-year ROAS for a Spring and Cypress HVAC company advertising in Houston",
                "caption": "Judged on the first ticket, this campaign gets cut. Judged on the customer, it’s one of the best things the company runs.",
            },
            "gap": {
                "type": "funnel",
                "title": "From platform ROAS to real ROAS",
                "stages": [["Meta-reported revenue", "$30,000"], ["Minus tax and shipping", "$26,400"], ["Minus returns", "$23,800"], ["Minus Google double counts", "$19,000"], ["Sales ads actually caused", "$14,000"]],
                "note": "Illustrative example on $10,000 of Meta spend",
                "alt": "Funnel showing how platform-reported ROAS shrinks to real ROAS for a Houston eCommerce brand advertising on Meta",
                "caption": "A reported 3.0 can end up closer to 1.4. The last step is the hardest to measure, which is why holdout tests and blended ROAS exist.",
            },
            "bench": {
                "type": "bars",
                "title": "Median Meta ROAS by industry",
                "sub": "eCommerce brands, Dec. 1, 2025 to Nov. 30, 2026",
                "items": [["Home and garden", 2.30, "2.30"], ["Apparel and accessories", 2.27, "2.27"], ["All brands", 1.89, "1.89"], ["Food and beverage", 1.60, "1.60"], ["Pets and animals", 1.57, "1.57"], ["Beauty", 1.52, "1.52"], ["Health and wellness", 1.42, "1.42"]],
                "highlight": [2],
                "note": "Source: Triple Whale Facebook ads benchmarks, 36,532 brands, platform-reported",
                "alt": "Bar chart of median Meta ROAS by industry in 2026 for comparison by Houston and The Woodlands eCommerce businesses",
                "caption": "Beauty and wellness brands post low ROAS and can still be profitable because their margins are high.",
            },
            "headline": {
                "type": "stats",
                "title": "2026 ROAS numbers worth knowing",
                "stats": [["1.89", "median Meta ROAS, Dec. 2025 to Nov. 2026"], ["3.16", "median Google Ads ROAS, Nov. 2025 to Oct. 2026"], ["$27.39", "median Facebook lead ads cost per lead"], ["8.25%", "max Texas sales tax that can inflate revenue"]],
                "note": "Sources: Triple Whale, WordStream, Texas Comptroller",
                "alt": "Key 2026 return on ad spend statistics for Houston and The Woodlands businesses on Meta and Google Ads",
                "caption": "Benchmarks tell you if you’re in range. Your margin tells you if you’re making money.",
            },
            "target": {
                "type": "compare",
                "title": "Two ways to set a ROAS target",
                "left": {"title": "Borrowed target", "items": ["“A good ROAS is 4” from a webinar", "Same target for every product", "Judged on platform-reported revenue", "First order only", "Changed after a bad week"]},
                "right": {"title": "Target from your margin", "items": ["Break-even = 1 ÷ margin before ads", "Separate targets for low-margin lines", "Checked weekly against blended ROAS", "Repeat purchases counted where proven", "Moved in small steps, monthly"]},
                "alt": "Comparison of a borrowed ROAS target and a margin-based ROAS target for Houston and The Woodlands advertisers",
                "caption": "The second target takes an hour of spreadsheet work and usually changes which campaigns get the budget.",
            },
        },
    },
]
