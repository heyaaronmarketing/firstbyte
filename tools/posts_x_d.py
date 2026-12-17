"""Batch 24 (module x_d): a staircase guide to scaling ad spend on Google and Meta, and a Q&A on competitors bidding
on your business name in Google Ads.

Research, scaling post: Google Ads Help "About Smart Bidding learning" (rewritten October 2026: Learning status never
lasts more than 7 days; triggered by a new or reactivated bid strategy, composition changes or goal changes; budget,
target, creative and targeting changes do not trigger it; evaluate over 2 conversion cycles or 2 weeks, whichever is
longer; avoid multiple target changes within one conversion cycle); Search Engine Roundtable on that rewrite
(Oct. 21, 2026); Google Ads Help on daily budgets (up to 2x the average daily budget on a given day, no more than
30.4x per month); Google Ads Help on Performance Planner; Jon Loomer quoting Meta's Business Help Center on budget edits
and the learning phase ($100 to $101 unlikely to re-enter learning, $100 to $1,000 may); Social Media Today and PPC
Land on Meta's Oct. 21, 2026 peak-season guidance (roughly 50 conversions a week per ad set; ad sets below that about
28% more expensive per purchase; weekly budget / (cost per result x 50) as the ad-set ceiling). Meta's own learning
phase help page would not load from here, so Meta's position is cited through those reports. The popular "20% rule"
is presented as practitioner convention, not platform guidance. Spend ranges per stage are labeled as our experience.

Research, brand-bidding post: Google Ads Trademarks policy (keywords not restricted; competitor use in ad text and
confusing use restricted; reseller and informational exceptions; complaints through Google's form); Google's July 24,
2023 policy update (complaints only against specific advertisers or ads); Google Ads complaints and feedback page
(trademark complaint form URL); Google Ads Help on auction insights and on brand exclusions; Google's Ads Transparency
Center launch post (March 29, 2023) and Ads transparency help page; Goodwin on 1-800 Contacts v. Warby Parker (Second
Circuit, 2024: buying a competitor's mark as a keyword is not infringement by itself); Wilson Sonsini on 1-800 Contacts
v. FTC (Second Circuit, June 11, 2021); Simonov, Nosko and Rao, Marketing Science 2018 (one competitor in the top slot
takes about 18% of a brand's clicks when the brand doesn't advertise; up to 42% with four; brand ads add about 2.27%
clicks with no competitors); VoxEU column on Blake, Nosko and Tadelis (eBay's brand ads ~99.5% substitutable by organic);
Texas Secretary of State trademark FAQ (common-law rights from use; LLC and assumed names give no trademark rights;
5-year term; must be in use in Texas; only federal allows the (R) symbol); 1 Tex. Admin. Code 93.151 ($50 per class,
$25 renewal per class); USPTO 2025 fee summary ($350 per class base, $100/$200 surcharges, effective Jan. 18, 2025).
Brand-campaign CPCs are described only as "usually cheap in accounts we've run," with no number.
"""

A = lambda url, name: f'<a href="{url}" target="_blank" rel="noopener">{name}</a>'  # noqa: E731

SRC = {
    # scaling post
    "gsb": A("https://support.google.com/google-ads/answer/13020501", "Google’s help page on Smart Bidding learning"),
    "ser": A("https://www.seroundtable.com/google-ads-updates-smart-bidding-doc-42345.html", "Search Engine Roundtable"),
    "gbudget": A("https://support.google.com/google-ads/answer/2375423", "Google’s budget help page"),
    "planner": A("https://support.google.com/google-ads/answer/9230124", "Performance Planner"),
    "loomer": A("https://www.jonloomer.com/facebook-ads-edits-learning-phase/", "Meta’s help center, as quoted by Jon Loomer"),
    "smt": A("https://www.socialmediatoday.com/news/meta-says-advertisers-should-let-campaigns-gather-data/", "Social Media Today"),
    "ppcland": A("https://ppc.land/meta-says-ad-sets-under-50-weekly-conversions-cost-28-more-per-purchase/", "PPC Land"),
    # brand bidding post
    "tmpolicy": A("https://support.google.com/adspolicy/answer/6118?hl=en", "Google Ads trademarks policy"),
    "tm2023": A("https://support.google.com/adspolicy/answer/13594188?hl=en", "Google’s 2023 trademark policy update"),
    "tmform": A("https://support.google.com/google-ads/answer/176378", "Google Ads complaints page"),
    "auction": A("https://support.google.com/google-ads/answer/2579754", "auction insights report"),
    "preview": A("https://support.google.com/google-ads/answer/148778", "Google’s help page"),
    "brandex": A("https://support.google.com/google-ads/answer/14505308", "brand exclusions"),
    "atc": A("https://blog.google/technology/ads/announcing-the-launch-of-the-new-ads-transparency-center/", "Ads Transparency Center"),
    "atchelp": A("https://support.google.com/adspolicy/answer/13733850", "Google’s ads transparency help page"),
    "warby": A("https://www.goodwinlaw.com/en/insights/publications/2024/11/alerts-technology-second-circuit-sees-eye-to-eye", "1-800 Contacts v. Warby Parker"),
    "ftc": A("https://wsgr.com/en/insights/second-circuit-upholds-settlement-agreements-among-competitors-not-to-bid-on-rivals-names-as-keywords.html", "the 2021 1-800 Contacts v. FTC decision"),
    "simonov": A("https://business.columbia.edu/sites/default/files-efs/pubfiles/26238/competition_crowdout.pdf", "a 2018 Marketing Science study"),
    "ebay": A("https://cepr.org/voxeu/columns/experiment-estimate-effectiveness-branded-search-ads", "eBay’s experiment"),
    "txfaq": A("https://www.sos.texas.gov/corp/tradefaqs.shtml", "the Texas Secretary of State"),
    "txfee": A("https://www.law.cornell.edu/regulations/texas/1-Tex-Admin-Code-SS-93-151", "the Texas Administrative Code"),
    "uspto": A("https://www.uspto.gov/trademarks/fees-payment-information/summary-2025-trademark-fee-changes", "the USPTO’s fee schedule"),
}

L = lambda href, text: f'<a href="{href}">{text}</a>'  # noqa: E731

POSTS = [
    # ------------------------------------------------------------------ post 1: scaling staircase
    {
        "slug": "how-to-scale-ad-spend",
        "title": "How to Scale Ad Spend Without Wrecking Your Results",
        "seo_title": "How to Scale Ad Spend Without Wrecking Results",
        "desc": "A staircase for raising Google and Meta ad budgets: what must be true before each step, how much to raise, what breaks, and when Houston owners should stop.",
        "category": "Paid ads",
        "icons": ["Google Ads", "Meta", "Google Analytics"],
        "art": "b4",
        "hero": "growth",
        "hero_alt": "Illustration of a rising growth chart for scaling ad spend for Houston and The Woodlands businesses",
        "related": ["set-a-marketing-budget-small-business", "understanding-cost-per-lead", "meta-ads-ecommerce-creative-testing-scaling"],
        "sections": [
            (None, f"""<p>Twenty percent. Ask anyone how fast to raise an ad budget and you’ll hear “no more than 20% at a time,” said as if Google printed it on the box. Google didn’t. Its current help page says budget changes don’t even put Smart Bidding back into learning, and Meta has never published a percentage at all.</p>
<p><b>The short answer:</b> scale ad spend in steps. Before each step, confirm your tracking counts real leads, the current budget is actually capping volume, and cost per qualified lead has held steady for two weeks. Then raise 20-30%, wait two conversion cycles, and judge the cost of the <i>extra</i> leads, not the average.</p>
<p>The percentage turns out to be the least interesting part. What wrecks results when a Houston or The Woodlands business scales is usually something off the dashboard: nobody answering the phone at 6 p.m., a landing page built for one service, a radius that drifted into Katy when the crews live in Conroe. So this guide is a staircase. Each step has a rough spend range, what has to be true before you climb it, and what tends to break once you’re standing on it.</p>
<!--fig:stairs-->
<p>The dollar ranges come from accounts we’ve run, not from any study, and they move a lot by industry. A personal injury firm in Houston can spend a whole “step one” budget in a week. Read the ranges as rough sizes, and pay more attention to the conditions.</p>"""),

            ("Is there a rule for how much to raise an ad budget?", f"""<p>Not an official one. Most of the folklore is out of date, so start with what the platforms actually say.</p>
<p><b>Google.</b> In October 2026 Google rewrote its help page on Smart Bidding learning, per {SRC['ser']}. According to {SRC['gsb']}, the Learning status now shows only for a new or reactivated bid strategy, a change in what the strategy covers (campaigns, ad groups or keywords added or removed) or a significant change to conversion goals. Budget, target, creative and targeting changes “never remove your historical data or trigger Learning status,” and Learning never lasts more than seven days. Google’s advice is to judge results over two conversion cycles or two weeks, whichever is longer, and to avoid stacking several target changes inside one conversion cycle.</p>
<p>Also worth knowing before you raise anything: Google can spend up to twice your average daily budget on a given day, but no more than 30.4 times the daily budget across a month, per {SRC['gbudget']}. A doubled day after a budget increase isn’t a malfunction.</p>
<p><b>Meta.</b> Meta’s help center gives one example instead of a rule. Going from $100 to $101 isn’t likely to send ad sets back into learning; going from $100 to $1,000 may, per {SRC['loomer']}. In October 2026 Meta added a number that matters more for scaling: ad sets need roughly 50 conversions a week, and in Meta’s own analysis ad sets below that ran about 28% more expensive per purchase, per {SRC['smt']}. Meta’s formula for how many ad sets a budget can feed is weekly budget ÷ (cost per result × 50), per {SRC['ppcland']}.</p>
<!--fig:platform-->
<p>So why step at all, if Google won’t punish a big jump? Two reasons. The next dollars buy worse auctions: lower-intent searches, the edges of your service area, the 11 p.m. clicks. And you need to be able to read the result. Double the budget, change the landing page and add a city in the same week, and when the cost per lead jumps you won’t know which one did it.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Question</th><th>What the platform says</th><th>What we do</th></tr></thead>
<tbody>
<tr><td>How much can I raise at once?</td><td>Google: no limit stated. Meta: small changes are fine, large ones may restart learning.</td><td>20-30% per step on Google, 15-25% on Meta ad sets that already exit learning</td></tr>
<tr><td>How long until I judge it?</td><td>Google: 2 conversion cycles or 2 weeks, whichever is longer</td><td>Two weeks minimum; longer if leads take days to show up as sales</td></tr>
<tr><td>Does a budget change reset learning?</td><td>Google: no. Meta: maybe, if the change is large</td><td>One change at a time, so we can read it</td></tr>
<tr><td>How many ad sets can my budget feed?</td><td>Meta: weekly budget ÷ (cost per result × 50)</td><td>Fewer ad sets than you think; usually one or two at small budgets</td></tr>
</tbody></table></div>"""),

            ("Before any step: the four checks", f"""<p>Every step on the staircase starts with the same four questions. If any answer is no, raising the budget just buys more of the problem.</p>
<p><b>Does tracking count real leads?</b> Calls and forms should be separate conversions, spam and duplicate submissions filtered out, and a 30-second call should not count the same as a booked estimate. If you’re not sure, our guide to {L('/blog/track-form-submissions-phone-calls-ga4-google-ads/', 'tracking form submissions and phone calls in GA4 and Google Ads')} walks through it.</p>
<p><b>Is the budget actually the limit?</b> In Google Ads, go to Campaigns, then Columns, Modify columns, Competitive metrics, and add <i>Search lost IS (budget)</i>. If that number is near zero, the campaign is already showing for almost every search it qualifies for. More money won’t buy more of those searches; it will mostly buy higher bids. Meta has no clean equivalent, so watch whether the ad set spends its full budget every day.</p>
<p><b>Has cost per qualified lead held?</b> Two weeks, steady, judged on leads that were real people asking for something you sell. One good week in a Houston heat wave proves nothing for an AC company.</p>
<p><b>Can the business absorb more?</b> Phones answered, crews or appointment slots open, a follow-up process that doesn’t depend on one person remembering. If speed is the weak spot, start with {L('/blog/speed-to-lead-response-time-follow-up-crm/', 'speed to lead')} before the budget.</p>
<!--fig:checks-->"""),

            ("Step 1: prove it works (roughly $1,500 to $3,000 a month)", f"""<p>One campaign, one core service, one area. A plumber in The Woodlands starts with water heater repair and drain cleaning in The Woodlands and Spring, not “all plumbing, all of Montgomery and Harris counties.” If you haven’t set up a campaign before, the {L('/blog/small-business-guide-google-ads-2026/', 'small business guide to Google Ads')} covers the setup itself.</p>
<p>Keywords stay tight: phrase and exact match on what people type when they need you now, like “water heater repair the woodlands,” “drain cleaning spring tx,” “plumber near me.” The negative keyword list is already long on day one: jobs, salary, hiring, training, school, DIY, how to, parts, Home Depot, Lowe’s, free.</p>
<p><b>What has to be true to climb:</b> at least 20-30 tracked conversions in the past month (our threshold, not Google’s), cost per qualified lead you can live with, and real calls you’ve listened to. Search lost IS (budget) above roughly 10% tells you there’s more demand at today’s price.</p>
<p><b>What breaks here:</b> not much. The usual failure at step one is quitting after three weeks, or spreading the same $2,000 across five services so none of them collects enough data to learn from. What a lead should cost is in our post on {L('/blog/understanding-cost-per-lead/', 'understanding cost per lead')}, and {L('/blog/google-ads-cost-per-click-houston-benchmarks/', 'Houston cost-per-click benchmarks')} show why some industries need a bigger first step.</p>"""),

            ("Step 2: fill the core ($3,000 to $6,000)", f"""<p>Spend more on the thing that already works before you add anything new. Raise the proven campaign 20-30%, wait two weeks, read it, repeat. This is the cheapest growth you’ll ever buy, because the searches are the same ones that already convert.</p>
<p>At this step it usually makes sense to let Smart Bidding drive (Maximize conversions, then a target CPA once volume is steady), because the campaign finally has enough conversions to learn from. Change the target and the budget in different weeks.</p>
<p><b>What breaks here:</b></p>
<ul>
<li><b>The phones.</b> Twenty more calls a month means twenty more chances to miss one. Missed calls look like a lead-quality problem in the ad account when they’re a staffing problem.</li>
<li><b>Search terms.</b> As budget rises, Google reaches further into loosely related searches, especially with broad match. Check the search terms report weekly at this step, not monthly.</li>
<li><b>Day-parting assumptions.</b> More budget means the ads stay on later. If nobody answers after 6 p.m., schedule the ads to match the phones or send evening clicks to a booking form.</li>
</ul>
<p><b>What has to be true to climb:</b> Search lost IS (budget) is now small, cost per qualified lead held through two steps, and you’ve run out of easy room in the core area.</p>"""),

            ("Step 3: widen the reach ($6,000 to $12,000)", f"""<p>This is the step where most accounts get hurt, because it’s the first time new money goes to something unproven. There are two ways to widen: a new service or a new area. Do one at a time.</p>
<p>Geography first, for most Houston service businesses. Start where your trucks already drive. From The Woodlands that usually means Spring, Conroe, Tomball and Magnolia before Kingwood, and Kingwood well before Katy or Sugar Land, where the I-45 and Grand Parkway drive time eats a crew’s day. Give each new area its own campaign or at least its own location report, so a bad cost per lead in Humble doesn’t hide inside a good average.</p>
<!--fig:map-->
<p>Before you move into a new area, look at who’s already bidding there. The same keyword can cost very different amounts in Cypress and Conroe because the competitors are different; our {L('/blog/how-to-do-a-competitor-analysis/', 'competitor analysis guide')} shows how to size them up. Each new area or service also needs a page that matches it. A Spring homeowner clicking an ad for “ac repair spring tx” should land on a page about Spring, which is the case we make in {L('/blog/power-of-local-landing-pages/', 'the power of local landing pages')}.</p>
<p>This is also where Meta usually joins, starting with retargeting site visitors and then prospecting. Run Meta’s formula before you split anything. At $1,400 a week and a $60 cost per lead, one ad set gets about 23 leads a week, well short of 50. That budget feeds one ad set, not four. If you split it, every ad set stays in learning and pays the premium Meta described.</p>
<!--fig:widen-->
<p><b>What breaks here:</b> blended numbers. The average cost per lead can look fine while the new area loses money, because the old core is carrying it. Read the new piece on its own.</p>"""),

            ("Step 4: two channels at full speed ($12,000 to $30,000)", f"""<p>Google search is close to its ceiling in your areas and Meta is pulling its weight. Now the problems are measurement and creative.</p>
<p><b>Double counting.</b> Google and Meta will both claim the same lead. A homeowner sees a Facebook ad on Tuesday, searches your name on Thursday, clicks the Google ad and fills out the form. Both platforms report a conversion. Add the dashboards together and you’ll think you got two leads. Count leads in one place, your CRM or a simple sheet, and compare platform claims against it every month.</p>
<p><b>Creative fatigue.</b> At small budgets one good Meta ad can run for months. At this spend the same people see it again and again and results slide. Plan new ads every few weeks; our post on {L('/blog/meta-ads-ecommerce-creative-testing-scaling/', 'creative testing and scaling on Meta')} covers how to test without restarting everything.</p>
<p><b>Sales follow-up.</b> If close rate drops as volume rises, the ads may be fine and the team overloaded. Track lead to booked job by source.</p>
<p><b>What has to be true to climb:</b> you trust your lead counts, you know your close rate by channel, and you have more capacity than the current ads can fill.</p>"""),

            ("Step 5: past $30,000 a month", f"""<p>At this size the question changes from “is this campaign working?” to “would these sales have happened anyway?” Brand searches grow because more people know you, and both platforms take credit for them. The honest answer comes from tests: a Meta Conversion Lift study or A/B test, or turning a channel off in one area for a few weeks and watching what happens to total leads.</p>
<p>This is usually when upper-funnel channels start to make sense: YouTube, streaming TV and billboards along I-45 or 290. Our posts on {L('/blog/youtube-ads-cost-local-business-houston/', 'YouTube ads for local businesses')} and {L('/blog/streaming-tv-ads-worth-it-small-business/', 'streaming TV ads')} cover the costs. Those channels make people search for you later, so the brand has to be recognizable when they do. If the logo and look were built on a shoestring, the {L('/blog/branding-logo-design-cost-houston/', 'branding and logo design cost guide for Houston')} is worth a read before you put it on a 30-second spot.</p>"""),

            ("How do I know when to stop scaling ad spend?", f"""<p>Stop when the extra leads cost more than they’re worth. That sounds obvious, and almost nobody calculates it, because dashboards show the average cost per lead. The average hides the problem.</p>
<p>The calculation: take the added spend and divide it by the added leads. Say a The Woodlands roofing company spends $4,000 a month and gets 50 leads, an $80 average. It raises to $5,000 and gets 56. The new average is about $89, which looks tolerable. But the extra $1,000 bought 6 leads: about $167 each. If a lead is worth $120 to that business, the last step lost money even though the average still looks fine.</p>
<!--fig:marginal-->
<p>The other signals we watch:</p>
<ul>
<li>Search lost IS (budget) near zero and cost per click rising. You’re now buying the same searches at higher prices.</li>
<li>The search terms report filling up with research and DIY queries.</li>
<li>Meta frequency creeping up while cost per lead rises. The same people are seeing the ads too often.</li>
<li>Close rate falling by source, or crews booked three weeks out.</li>
</ul>
<p>Houston weather complicates all of this. An AC company’s cost per lead in July and a plumber’s during a hard freeze tell you about the weather, not about your last budget step. Compare a step against a period with similar weather, or wait it out. Hurricane season (June through November) does the same thing to roofers and generator dealers. For a forecast of what more money might buy before you spend it, Google’s {SRC['planner']} tool in Google Ads projects monthly results at different spend levels. Treat it as a rough guide, not a promise.</p>
<p>Stepping back down is allowed. Under Google’s current rules a budget cut doesn’t wipe the campaign’s history, per {SRC['gsb']}, so dropping one step after a bad read is a cheap fix.</p>"""),

            ("What one step looks like, week by week", f"""<p>Most of the work in scaling is waiting without fiddling. A single step, the way we run it:</p>
<!--fig:cadence-->
<p>Notice what’s missing: new ads, new keywords, a new landing page. Those are their own steps. If you need all three, give each its own two weeks. It feels slow, and it’s still faster than spending a quarter trying to figure out which of five changes broke the account.</p>
<p>If you’re stuck on one step and can’t tell whether the next one will pay, that’s the moment to bring in a second set of eyes. Tell us where your spend sits, what a customer is worth and what your crew can handle, and a senior strategist on our {L('/services/search-marketing/', 'search')} and {L('/services/paid-social-advertising/', 'paid social')} team will build the next step with you. <a href="/contact/">Get in touch</a>.</p>"""),
        ],
        "faq": [
            ("How much should I increase my Google Ads budget at a time?",
             "Google doesn’t set a limit, and its October 2026 help page says budget changes don’t trigger Smart Bidding’s learning status. We still raise budgets 20 to 30 percent per step, then wait two weeks or two conversion cycles, whichever is longer, before judging. Smaller steps make it possible to see what the extra money bought. A budget that doubles overnight mostly buys more expensive clicks at the edges of your market."),
            ("Does changing the budget reset the learning phase on Facebook ads?",
             "It can. Meta’s help center says a tiny change, like $100 to $101, is unlikely to send an ad set back into learning, while a large one, like $100 to $1,000, may. Meta doesn’t publish a percentage. Most advertisers raise Meta budgets 15 to 25 percent at a time on ad sets that have already left learning, and avoid changing creative or targeting in the same week."),
            ("Why did my cost per lead go up when I increased my ad budget?",
             "Because the extra money buys the auctions you weren’t winning before: lower-intent searches, the edges of your service area, late-night clicks and people who have already seen your ads. That’s normal. The question is whether the extra leads are still worth more than they cost. Divide the added spend by the added leads and compare that number, not the average, to what a customer is worth."),
            ("What is a good monthly ad budget to start scaling from?",
             "There’s no single number, because cost per click varies so much by industry. In the Houston accounts we’ve run, local service businesses usually need roughly $1,500 to $3,000 a month in one campaign before there’s enough data to scale on. Expensive categories like legal or medical need more. The better test is volume: at least 20 to 30 tracked conversions a month before you step up."),
            ("How many conversions does a Meta ad set need?",
             "Meta’s October 2026 guidance says roughly 50 conversions a week per ad set, and that ad sets below that ran about 28 percent more expensive per purchase in its analysis. To see how many ad sets your budget can support, divide the weekly budget by your cost per result times 50. For most small Houston businesses, the honest answer is one or two."),
        ],
        "figures": {
            "stairs": {
                "type": "columns",
                "title": "The ad spend staircase",
                "sub": "Rough monthly spend per step, in accounts we’ve run (top of each range)",
                "labels": ["Prove", "Fill core", "Widen", "2 channels", "Step 5"],
                "values": [8, 15, 30, 75, 100],
                "highlight": [2],
                "y_label": "Monthly spend",
                "note": "Illustrative example. Steps run to roughly $3K, $6K, $12K, $30K and beyond; your industry may shift them.",
                "alt": "Staircase chart of monthly ad spend stages for Houston and The Woodlands businesses, from proving a campaign to running two channels",
                "caption": "Step three, widening, is where most accounts get hurt. It’s the first time new money goes somewhere unproven.",
            },
            "platform": {
                "type": "stats",
                "title": "What Google and Meta actually say",
                "stats": [["7 days", "Longest Google Learning status lasts, per its October 2026 help page"], ["2x", "Google can spend up to twice your daily budget on one day"], ["30.4x", "Most Google charges for a month, as a multiple of daily budget"], ["50/wk", "Conversions Meta wants per ad set before it stops guessing"]],
                "note": "Sources: Google Ads Help; Meta guidance via Social Media Today",
                "alt": "Google Ads and Meta platform numbers that matter when scaling ad spend for Houston and The Woodlands businesses",
                "caption": "None of these is a percentage limit on budget increases. That number is folklore.",
            },
            "checks": {
                "type": "checklist",
                "title": "Check before every step up",
                "sub": "If any line is a no, fix it before adding money",
                "items": ["Calls and forms tracked as separate conversions", "Spam and duplicate leads filtered out", "20-30+ conversions in the past month", "Search lost IS (budget) above about 10%", "Cost per qualified lead steady for 2 weeks", "Calls answered within a few minutes", "A landing page for each service and area", "Crew or calendar has room for more work"],
                "alt": "Checklist to complete before increasing ad spend for Houston and The Woodlands businesses",
                "caption": "The last two lines aren’t in any ad platform, and they cause more failed scale-ups than bids do.",
            },
            "map": {
                "type": "map",
                "title": "Widen in rings, not leaps",
                "sub": "A The Woodlands-based service business, expanding by drive time",
                "highlight": ["The Woodlands", "Spring", "Conroe", "Tomball", "Magnolia", "Kingwood"],
                "note": "Illustrative example",
                "alt": "Map of Greater Houston showing ad targeting expanding from The Woodlands to Spring, Conroe, Tomball, Magnolia and Kingwood",
                "caption": "Katy and Sugar Land can wait. A cheap lead is expensive if the crew spends two hours on the Grand Parkway getting there.",
            },
            "widen": {
                "type": "compare",
                "title": "Two ways to spend the next $1,000",
                "left": {"title": "Split it across new ad sets", "items": ["Each ad set gets a few leads a week", "All of them stay in learning", "Results too thin to read", "Meta’s 28% premium on every one"]},
                "right": {"title": "One ad set, one new area", "items": ["Enough volume to leave learning", "Its own report, its own cost per lead", "Easy to judge in two weeks", "Easy to undo if it fails"]},
                "alt": "Comparison of splitting a bigger Meta ad budget across ad sets versus adding one area for Houston and The Woodlands businesses",
                "caption": "Run Meta’s formula first. Most small budgets can feed one or two ad sets, not five.",
            },
            "marginal": {
                "type": "bars",
                "title": "The average hides the last step",
                "sub": "A roofing company raising spend from $4,000 to $5,000 a month",
                "items": [["Average cost per lead before", 80, "$80"], ["Average after the step", 89, "$89"], ["Cost of the 6 extra leads", 167, "$167"], ["What a lead is worth", 120, "$120"]],
                "highlight": [2],
                "note": "Illustrative example",
                "alt": "Bar chart comparing average and marginal cost per lead after an ad budget increase for a The Woodlands roofing company near Houston",
                "caption": "The average rose 11%. The leads the extra money bought cost twice as much, and more than they were worth.",
            },
            "cadence": {
                "type": "steps",
                "title": "One step, start to finish",
                "sub": "How we run a single budget increase",
                "steps": [["Day 0", "Raise one budget 20-30%. Write down the date and the reason."], ["Days 1-3", "Don’t touch it. A doubled spend day is normal on Google."], ["Week 1", "Check pacing, search terms and that calls are being answered."], ["Weeks 2-3", "Read the added leads against the added spend, allowing for lag."], ["Decide", "Hold, take the next step, or drop back one. Then pick the next single change."]],
                "alt": "Five-step timeline for raising an ad budget for Houston and The Woodlands businesses",
                "caption": "Most of scaling is waiting without fiddling. The waiting is what makes the result readable.",
            },
        },
    },

    # ------------------------------------------------------------------ post 2: brand bidding Q&A
    {
        "slug": "competitors-bidding-on-your-brand-name",
        "title": "Is a Competitor Bidding on Your Business Name in Google Ads? What to Do",
        "seo_title": "Competitor Bidding on Your Business Name? What to Do",
        "desc": "Is it legal for a competitor to bid on your name in Google Ads? How to check, whether to bid on your own name, and how to file a trademark complaint in Texas.",
        "category": "Search marketing",
        "icons": ["Google Ads", "Google", "Search Console"],
        "art": "b3",
        "hero": "shield",
        "hero_alt": "Illustration of a shield protecting a business name in Google search for Houston and The Woodlands businesses",
        "related": ["small-business-guide-google-ads-2026", "how-to-do-a-competitor-analysis", "branding-logo-design-cost-houston"],
        "sections": [
            (None, f"""<p>Yes, it’s usually legal, and no, you can’t make it stop entirely. That’s the verdict most Houston business owners don’t want when they search their own name and find a competitor’s ad sitting on top.</p>
<p><b>The short answer:</b> Google lets anyone bid on your business name as a keyword. What it restricts is a competitor using your trademark in the ad text, or using it to confuse people. You can check who’s bidding in Google’s Ads Transparency Center, file a trademark complaint if they use your name in the ad, and run your own brand campaign so you hold the top spot.</p>
<p>That leaves plenty to do. Below are the questions owners in The Woodlands and across Greater Houston actually ask about this, in the order they usually ask them. Nothing here is legal advice; if real money or a lawsuit is on the table, talk to a trademark attorney.</p>
<!--fig:verdict-->"""),

            ("Is it legal for a competitor to bid on my business name?", f"""<p>Under Google’s rules, yes. The {SRC['tmpolicy']} says Google won’t restrict trademarks used as keywords. It will restrict trademarks used in the ad text by a direct competitor, and ads that use a trademark in a “confusing, deceptive, or misleading way.” Notice that the restriction is about what the ad <i>says</i>, not what triggers it.</p>
<p>The courts have mostly landed in the same place. In 2024 the federal appeals court in New York ruled in {SRC['warby']} that buying a competitor’s trademark as a search keyword isn’t infringement by itself. What mattered was that Warby Parker’s ads didn’t use 1-800 Contacts’ name, were labeled as ads and showed Warby Parker’s own web address. Texas sits in a different federal circuit, but we haven’t seen any court treat the keyword purchase alone as infringement.</p>
<p>Where it crosses the line:</p>
<ul>
<li>The competitor’s ad headline or description uses your business name.</li>
<li>The ad or landing page implies they <i>are</i> you, or are affiliated with you.</li>
<li>The landing page copies your logo, photos or look closely enough to confuse people.</li>
</ul>
<p>There are exceptions in Google’s policy. Resellers of a trademarked product can use the name if the landing page actually sells it, and informational sites can use it if the page is mainly about that product. Those rarely apply to a local competitor bidding on a Houston contractor’s or dentist’s name.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>What the competitor does</th><th>Allowed by Google?</th><th>What you can do</th></tr></thead>
<tbody>
<tr><td>Bids on your name as a keyword, ad text is about them</td><td>Yes</td><td>Run your own brand campaign</td></tr>
<tr><td>Uses your name in the headline or description</td><td>Restricted if you hold trademark rights and complain</td><td>File a trademark complaint with Google</td></tr>
<tr><td>Ad or page implies they are you</td><td>No; confusing use is restricted</td><td>Complaint, plus a talk with a trademark attorney</td></tr>
<tr><td>Copies your logo or site design</td><td>Restricted as confusing use</td><td>Complaint and attorney; possible trade dress claim</td></tr>
</tbody></table></div>"""),

            ("How do I check if someone is bidding on my business name?", f"""<p>Searching your own name on your phone works, but it’s a weak test. Ads depend on location, time of day, device and budget, and you see one moment from one spot. Three better ways:</p>
<p><b>The Ads Transparency Center.</b> Google’s {SRC['atc']} is a public, searchable library of ads from verified advertisers. Per {SRC['atchelp']}, you can search by advertiser or website name and filter by date and location. Search the competitor you suspect, set the region to Texas, and look for search ads. It shows what ran, not which keyword triggered it, so pair it with the next two checks.</p>
<p><b>Auction insights.</b> If you run any Search campaign that includes your brand name, the {SRC['auction']} lists every advertiser competing in those same auctions, with overlap rate and how often they showed above you. In Google Ads, open Campaigns, check the brand campaign or keywords, then select Auction insights. This is the most reliable list of who’s bidding on your name, and one more reason to run a small brand campaign even if you don’t care about the clicks.</p>
<p><b>Ad Preview and Diagnosis.</b> In Google Ads, open Tools, then Troubleshooting, then Ad preview and diagnosis. It shows live results for a chosen location and device and, per {SRC['preview']}, doesn’t add impressions to your stats. Check from a few places. A competitor might only target Spring and Tomball, so your search from The Woodlands shows nothing while customers ten minutes north see their ad every time.</p>
<!--fig:checkmap-->
<!--fig:howto-->
<p>Write down what you find, with screenshots and dates. You’ll need them if you file a complaint. Watching who bids where is also a cheap form of competitive research; our {L('/blog/how-to-do-a-competitor-analysis/', 'competitor analysis guide')} covers what else to look at.</p>"""),

            ("Should I bid on my own business name?", f"""<p>If competitors show up on your name, almost always yes. If nobody does, it’s a closer call, and the research supports both sides.</p>
<p>The case against comes from {SRC['ebay']}. When eBay turned off its brand search ads, almost all of that traffic came through the free listing instead; the authors put the substitution at about 99.5%. But eBay is eBay. Nobody was crowding the page above it, and nearly everyone searching “ebay” was going there anyway.</p>
<p>The case for comes from {SRC['simonov']} by Simonov, Nosko and Rao, which looked at a large sample of brand searches on Bing. When a brand didn’t advertise on its own name, a single competitor in the top ad slot took about 18% of the clicks from high-traffic brands, and with up to four competitors the brand’s share fell about 42%. When the brand did advertise, competitors took only 1-5%. With no competitors at all, brand ads still added about 2.27% more clicks on average, more for smaller and less-known brands.</p>
<!--fig:research-->
<!--fig:clicks-->
<p>For a local business in Houston, the comparison is easy. You’re not eBay. Someone searching “[your business] The Woodlands” may have seen your truck or heard your name from a neighbor, and the competitor’s ad above your listing is a real chance for them to call someone else. Brand clicks are usually cheap in accounts we’ve run, because your ad is the most relevant one for that search and your {L('/blog/google-ads-quality-score-lower-cost-per-click/', 'Quality Score')} on your own name tends to be high.</p>
<p>How we set up a brand campaign:</p>
<ul>
<li>Its own campaign and budget, so brand clicks don’t eat the budget for non-brand searches or inflate their results.</li>
<li>Exact and phrase match on your name and its common misspellings: “first byte,” “firstbyte,” “first bite marketing” for us, for example.</li>
<li>Negatives for anything that isn’t a customer: jobs, careers, salary, reviews if you prefer customers read them on your profile, login.</li>
<li>Ad copy only you can write: “Serving The Woodlands Since [your year],” “Call Our Office Direct,” your actual review count. Make it obvious this is the real business.</li>
<li>If you also run Performance Max or AI Max, use {SRC['brandex']} so those campaigns don’t take credit for brand searches that the brand campaign should handle.</li>
</ul>
<p>Then report brand and non-brand separately, always. Brand clicks convert far better, and mixing them in makes every other campaign look better than it is. If you’re new to the setup itself, start with the {L('/blog/small-business-guide-google-ads-2026/', 'small business guide to Google Ads')}.</p>"""),

            ("How do I file a trademark complaint with Google Ads?", f"""<p>Google takes trademark complaints through a form linked from its {SRC['tmform']}. A few things to know before you fill it out.</p>
<p>Since July 24, 2023, Google only accepts complaints against specific advertisers or specific ads, per {SRC['tm2023']}. You can no longer file one complaint that blocks your name across your whole industry. Name the competitor and the ads.</p>
<p>You need trademark rights in the place the ad runs. Google says it reviews complaints “within the countries and industries in which trademark owners have demonstrated trademark rights.” A federal or Texas registration is the cleanest proof. The policy page doesn’t say whether Google will act on common-law rights alone, so expect a harder time without a registration.</p>
<p>And the complaint only covers what the ad says. If the competitor bids on your name but their ad text is about them, Google won’t do anything, because that use is allowed.</p>
<!--fig:complaint-->
<p>Google reviews the ad and, if it finds a violation, restricts the ad’s use of the trademark. If you have resellers or partners who should be allowed to use your name, Google has a separate authorization process for them; mention it when you file so their ads aren’t caught in the same restriction.</p>"""),

            ("What if I don’t have a registered trademark?", f"""<p>You may still have rights. According to {SRC['txfaq']}, you get trademark rights just by using a mark in commerce for your goods or services. Registration isn’t required. But common-law rights are limited to where you actually do business, and they’re harder to prove to Google or a court.</p>
<p>One thing that surprises owners: forming your LLC or filing an assumed name (DBA) with the state or Harris or Montgomery County gives you no trademark rights. The Secretary of State says so directly. Your business name being on file in Austin doesn’t stop someone from using it in ads.</p>
<p>The two registration options for a Texas business:</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th></th><th>Texas registration</th><th>Federal (USPTO) registration</th></tr></thead>
<tbody>
<tr><td>Filing fee</td><td>$50 per class</td><td>$350 per class, plus possible $100-$200 surcharges</td></tr>
<tr><td>Where it protects</td><td>Texas</td><td>Nationwide</td></tr>
<tr><td>Must already be in use?</td><td>Yes, in Texas</td><td>No; intent-to-use filings are possible</td></tr>
<tr><td>Term</td><td>5 years, renewal $25 per class</td><td>Ongoing with periodic maintenance filings</td></tr>
<tr><td>Can use the ® symbol?</td><td>No</td><td>Yes</td></tr>
</tbody></table></div>
<p>Texas fees are from {SRC['txfee']}, and the federal base fee and surcharges, in effect since Jan. 18, 2025, are from {SRC['uspto']}. A Texas registration lasts five years, must be in use in Texas when you apply and gives notice across the state. Federal registration gives nationwide notice and the right to use ®, per {SRC['txfaq']}.</p>
<!--fig:tmcompare-->
<p>For most local businesses serving Houston and The Woodlands, the Texas filing is cheap insurance and the federal one is worth it if you plan to grow beyond Texas, franchise or sell the business someday. Search before you file: the USPTO has a free search, and the Secretary of State can check Texas registrations. A trademark attorney can tell you whether your name is distinctive enough to register at all. Generic names like “Woodlands Plumbing” are hard to protect, which is one reason naming belongs in the {L('/blog/branding-logo-design-cost-houston/', 'branding and logo budget')} conversation, not after the sign is printed. If you’re considering a name change anyway, read {L('/blog/how-to-rebrand-without-losing-customers/', 'how to rebrand without losing customers')} first.</p>"""),

            ("Should I bid on their name back, or call them?", f"""<p>You can bid on a competitor’s name; the same rules apply to you. Keep their name out of your ad text, make it obvious who you are, and expect it to cost more and convert worse than your own brand terms, since those searchers wanted someone else. We rarely recommend it as revenge. Spend the money on your own brand campaign first.</p>
<p>Calling the other owner is a real option, especially in a town the size of Conroe or Tomball where everyone knows each other. Some competitors agree to add each other’s names as negative keywords. Be careful how that gets written down: the Federal Trade Commission once challenged agreements like this as anticompetitive. The court threw that challenge out in {SRC['ftc']}, but it’s still worth a lawyer’s look before you sign anything.</p>
<p>Whatever else you do, make the free listing hard to beat. A complete {L('/blog/google-business-profile-number-one-asset/', 'Google Business Profile')} with recent reviews sits right next to those ads on a brand search, and it often wins the click on its own. A clear, recognizable brand helps too; we wrote about {L('/blog/what-is-a-brand-really/', 'what a brand really is')} for owners who think of it as just a logo.</p>
<p>If a competitor is showing up on your name and you want it handled properly, the brand campaign built, the auction data pulled and the complaint filed with the evidence Google asks for, tell us about your business and our {L('/services/search-marketing/', 'search marketing')} team will put together a plan. <a href="/contact/">Get in touch</a>.</p>"""),
        ],
        "faq": [
            ("Can a competitor use my business name in their Google ad?",
             "They can bid on your name as a keyword, but Google restricts a direct competitor from using your trademark in the ad text itself if you hold trademark rights and file a complaint. Ads that use your name in a confusing or misleading way are restricted too. If their ad only talks about their own business, Google treats that as allowed, and courts have mostly agreed that the keyword purchase alone isn’t infringement."),
            ("How much does it cost to bid on my own business name in Google Ads?",
             "Usually much less than your other keywords. Your ad is the most relevant result for a search on your own name, so Quality Score tends to be high and the cost per click low in accounts we’ve run. The total depends on how many people search your name each month. Many local businesses spend a small fraction of their search budget on brand terms, and it’s usually their cheapest conversions."),
            ("How long does a Google Ads trademark complaint take?",
             "Google doesn’t publish a timeline. It reviews the specific advertisers or ads you name and restricts trademark use in ad text if it finds a violation. Complaints go faster when they’re complete: proof of trademark rights, the exact ads with screenshots and dates, and the countries and services involved. A registered trademark makes the case much easier than common-law rights alone."),
            ("Does an LLC or DBA protect my business name in Texas?",
             "No. The Texas Secretary of State says filing a certificate of formation or an assumed name certificate gives you no rights to use a name in commerce and doesn’t stop anyone else from using it. Trademark rights come from actually using the name to sell goods or services. A Texas trademark registration costs $50 per class, and a federal registration starts at $350 per class."),
            ("Why do I see a competitor’s ad when I search my company name but my customers don’t?",
             "Ads vary by location, time of day, device and the competitor’s budget. A competitor may target only certain ZIP codes, run ads during business hours or run out of daily budget by mid-afternoon. Use the Ad Preview and Diagnosis tool in Google Ads to check from different towns, and the auction insights report on a brand campaign to see how often each competitor actually appears."),
        ],
        "figures": {
            "verdict": {
                "type": "stats",
                "title": "Competitors on your name: the quick verdict",
                "stats": [["Legal", "Bidding on your name as a keyword, under Google’s policy"], ["Limited", "Using your trademark in their ad text, once you complain"], ["Banned", "Ads that pretend to be you or confuse people"], ["$50", "Per class to register a Texas trademark"]],
                "note": "Sources: Google Ads trademarks policy; 1 Tex. Admin. Code 93.151",
                "alt": "Summary of rules on competitors bidding on a business name in Google Ads for Houston and The Woodlands businesses",
                "caption": "The rules care about what the ad says, not which search triggered it.",
            },
            "checkmap": {
                "type": "map",
                "title": "Check from more than one town",
                "sub": "A competitor may only target part of your service area",
                "highlight": ["The Woodlands", "Spring", "Tomball", "Conroe", "Kingwood", "Cypress"],
                "note": "Illustrative example",
                "alt": "Map of Greater Houston towns to check when looking for competitor ads on your business name, from The Woodlands to Cypress",
                "caption": "Your search from the office isn’t your customers’ search. Preview from the towns where your calls come from.",
            },
            "howto": {
                "type": "steps",
                "title": "Find out who’s bidding on your name",
                "sub": "Twenty minutes, no ad account needed for the first two",
                "steps": [["Search it yourself", "Your name, your name plus town, common misspellings. Don’t click the ads."], ["Ads Transparency Center", "Search the suspect by name, set region to Texas, look at search ads and dates."], ["Ad Preview tool", "In Google Ads, preview results for The Woodlands, Spring, Katy and more."], ["Auction insights", "Run a small brand campaign and read who overlaps with you and how often."], ["Save the evidence", "Screenshots with dates and the exact ad text, for a complaint later."]],
                "alt": "Five steps to check whether competitors are bidding on your business name in Google Ads, for Houston and The Woodlands businesses",
                "caption": "Auction insights is the only one that shows how often a competitor really appears on your name.",
            },
            "research": {
                "type": "stats",
                "title": "What the research found",
                "stats": [["99.5%", "Share of eBay’s brand-ad traffic that organic results replaced"], ["18%", "Clicks one top competitor took when the brand didn’t advertise"], ["42%", "Brand’s traffic share lost with up to four competitor ads"], ["2.27%", "Extra clicks from brand ads with no competitors at all"]],
                "note": "Sources: Blake, Nosko and Tadelis via VoxEU; Simonov, Nosko and Rao, Marketing Science (2018)",
                "alt": "Research statistics on bidding on your own brand name in search ads, relevant to Houston and The Woodlands businesses",
                "caption": "eBay had no one above it. A local business with competitors on its name is in the second study, not the first.",
            },
            "clicks": {
                "type": "bars",
                "title": "Clicks lost to a competitor on your name",
                "sub": "Share of a brand’s clicks taken by competitor ads",
                "items": [["Brand advertises, competitors below", 5, "1-5%"], ["Brand silent, one competitor on top", 18, "~18%"], ["Brand silent, up to four competitors", 42, "~42%"]],
                "highlight": [2],
                "note": "Source: Simonov, Nosko and Rao, Marketing Science (2018), Bing data",
                "alt": "Bar chart of clicks lost to competitors bidding on a brand name, with and without a brand ad, for Houston and The Woodlands businesses",
                "caption": "Holding the top spot on your own name is what keeps the loss in single digits.",
            },
            "complaint": {
                "type": "checklist",
                "title": "Before you file a trademark complaint",
                "sub": "What Google needs to act",
                "items": ["Your trademark registration number, Texas or USPTO", "The competitor’s name and website", "Screenshots of the ads using your name, with dates", "Proof the use is in their ad text, not just the keyword", "The services and region involved", "Any resellers or partners you authorize"],
                "alt": "Checklist for filing a Google Ads trademark complaint against a competitor for Houston and The Woodlands businesses",
                "caption": "Complaints go against named advertisers now. A vague complaint about your whole industry won’t be accepted.",
            },
            "tmcompare": {
                "type": "compare",
                "title": "Texas vs. federal trademark",
                "left": {"title": "Texas registration only", "items": ["Cheap ($50) but Texas-only protection", "Mark must already be in use in Texas", "Can't use the ® symbol", "Renew every 5 years ($25 a class)"]},
                "right": {"title": "Federal (USPTO)", "items": ["$350 per class plus any surcharges", "Nationwide notice", "Allows the ® symbol", "Better proof for Google and courts"]},
                "alt": "Comparison of Texas and federal trademark registration for Houston and The Woodlands businesses protecting their name in Google Ads",
                "caption": "Texas is cheap and local. Federal is the one to have if you’ll ever grow past the state line or sell the business.",
            },
        },
    },
]
