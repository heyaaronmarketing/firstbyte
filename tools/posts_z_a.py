"""Batch 26 (module z_a): three conversion posts for Houston and The Woodlands owners: whether to put prices on the
website (decision guide), how to build an offer without discounting yourself broke (worksheet), and how to make a lead
magnet that brings in real leads (idea bank, build steps, promotion and follow-up).

Research, pricing post: ACHR News with myCLEARopinion (Dec. 2024: 70% of homeowners more likely to call an HVAC
contractor transparent on pricing; 31% of contractors list prices online); Modernize 2025 homeowner insights (150,000+
homeowners; pricing "very important" to 65.78%; 32.6% named unclear quotes among reasons they'd be least likely to
hire); DesignRush on Mixology's B2B Buyer Report (74% want clear, detailed pricing upfront; 69% named lack of clear
pricing among top frustrations); FTC Rule on Unfair or Deceptive Fees FAQ (live-event tickets and short-term lodging
only; total price up front and most prominent; government charges, shipping and optional add-ons may be excluded) and
the Federal Register final rule (effective May 12, 2025); Texas Bus. & Com. Code 17.46(b)(9), (11), (24), (27);
16 CFR 233.1 (former price comparisons, fountain pen example); Google Ads price assets help (Campaigns > Assets > plus >
Price; minimum 3 items, 5+ recommended, up to 8 cards); Google Business Profile services help (Edit services, add price).

Research, offer post: 16 CFR 251.1 (FTC guide on "free": terms at the outset, regular price, no more than 6 months in
12 in a trade area, 30 days between, three offers max); 16 CFR 233.1; 16 CFR 239.3 (satisfaction / money-back
guarantees mean a full refund at the buyer's request, limits disclosed); Venable on the FTC's Sept. 2022 dark patterns
staff report (fake countdown timers, scarcity claims); Texas Bus. & Com. Code 17.46(b)(10), (11); Jones Day (May 2026)
on the click-to-cancel rule (vacated by the Eighth Circuit in 2025; ANPRM March 2026, comments closed April 13, 2026;
ROSCA and Section 5 enforcement continue); Modernize 2025 (warranty and guarantees ranked second at 15.89%). Discount
math is arithmetic; before/after offers are hypothetical.

Research, lead magnet post: FTC CAN-SPAM compliance guide (applies to B2B, postal address, opt-outs within 10 business
days, can't require more than an email address to opt out, penalties over $50,000 per email); Google email sender
guidelines (5,000+ a day: SPF, DKIM, DMARC, one-click unsubscribe, spam rate under 0.1%, never 0.3%); Texas Secretary
of State Chapter 302 FAQ (consent-based texting need not register after SB 140); K&L Gates one-year SB 140 review;
National Law Review on SB 140 after the settlement; Google Ads lead form assets help (privacy policy required, leads
downloadable for 30 days, stored 60); Texas Comptroller property tax exemptions page (homestead applications due
before May 1). The exact 2026 inflation-adjusted CAN-SPAM penalty was not confirmed, so the post says "more than
$50,000."
"""

A = lambda url, name: f'<a href="{url}" target="_blank" rel="noopener">{name}</a>'  # noqa: E731

SRC = {
    # pricing post
    "achr": A("https://www.achrnews.com/articles/163905-homeowners-want-prices-listed-online", "an ACHR News survey"),
    "modern": A("https://modernize.com/homeowner-insights/2025-homeowner-insights-contractor-selection", "Modernize’s 2025 homeowner research"),
    "mixology": A("https://news.designrush.com/b2b-pricing-transparency", "Mixology’s B2B Buyer Report, via DesignRush"),
    "feesfaq": A("https://www.ftc.gov/business-guidance/resources/rule-unfair-or-deceptive-fees-frequently-asked-questions", "the FTC’s fees rule FAQ"),
    "feesfr": A("https://www.federalregister.gov/documents/2025/01/10/2024-30293/trade-regulation-rule-on-unfair-or-deceptive-fees", "the final rule in the Federal Register"),
    "dtpa": A("https://texas.public.law/statutes/tex._bus._&_com._code_section_17.46", "Texas Business and Commerce Code §17.46"),
    "former": A("https://ecfr.io/Title-16/Section-233.1", "the FTC’s Guides Against Deceptive Pricing"),
    "priceasset": A("https://support.google.com/google-ads/answer/7065415?hl=en", "Google Ads’ price assets help page"),
    "gbpserv": A("https://support.google.com/business/answer/9455399?hl=en", "Google’s Business Profile help"),
    # offer post
    "free": A("https://ecfr.io/Title-16/Section-251.1", "the FTC’s guide on the word “free”"),
    "guar": A("https://ecfr.io/Title-16/Section-239.3", "the FTC’s guarantee guides"),
    "dark": A("https://www.venable.com/insights/blogs/2022/09/the-ftc-brings-more-light-to-dark-patterns-in-new", "Venable’s summary of the FTC’s dark patterns report"),
    "c2c": A("https://www.jonesday.com/en/insights/2026/05/ftc-revives-clicktocancel-rule-new-risks-for-subscription-businesses", "Jones Day"),
    # lead magnet post
    "canspam": A("https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business", "the FTC’s CAN-SPAM guide"),
    "gmail": A("https://support.google.com/a/answer/14229414", "Google’s email sender guidelines"),
    "sos": A("https://www.sos.texas.gov/statdoc/faqs3400.shtml", "the Texas Secretary of State’s FAQ"),
    "klg": A("https://www.klgates.com/thought-leadership/Litigation-Minute-Text-Message-Marketing-in-Texas-One-Year-After-SB-140-9-14-2026", "K&amp;L Gates"),
    "nlr": A("https://natlawreview.com/article/texas-sb-140-after-november-settlement-consent-cold-texting-out", "National Law Review"),
    "leadform": A("https://support.google.com/google-ads/answer/9423234?hl=en", "Google Ads’ lead form help page"),
    "homestead": A("https://comptroller.texas.gov/taxes/property-tax/exemptions/", "the Texas Comptroller"),
}

L = lambda href, text: f'<a href="{href}">{text}</a>'  # noqa: E731

POSTS = [
    # ------------------------------------------------------------------ post 1: prices on your website
    {
        "slug": "should-you-put-prices-on-your-website",
        "title": "Should You Put Prices on Your Website? Pros, Cons and 4 Ways to Do It",
        "seo_title": "Should You Put Prices on Your Website? 4 Ways to Do It",
        "desc": "Should your Houston business show prices online? A decision guide to exact prices, starting-at, ranges and estimate tools, plus the FTC and Texas rules.",
        "category": "Websites",
        "icons": ["Google", "Google Ads", "Google Business Profile"],
        "art": "b1",
        "hero": "receipt",
        "hero_alt": "Illustration of a receipt for a guide on putting prices on your website for Houston and The Woodlands businesses",
        "related": ["what-makes-a-homepage-convert", "website-copy-that-sells", "what-is-a-good-website-conversion-rate"],
        "sections": [
            (None, f"""<p><b>Yes, most local businesses should put some price on their website.</b> It doesn’t have to be an exact number. A starting-at price, a typical range or a quick estimate tool does the job: it tells the right customers they can afford you and tells the wrong ones before they take an hour of your week.</p>
<p>That’s our default for service businesses in Houston and The Woodlands, and there are real exceptions, which we’ll get to. This page is a decision guide. It walks through which of four ways to show price fits your business, how to word it so it doesn’t backfire, and the federal and Texas rules that kick in the moment a number goes on a page.</p>
<!--fig:research-->"""),

            ("What do customers say about prices on websites?", f"""<p>They say they want them. In {SRC['achr']} run with myCLEARopinion, 70% of homeowners said they were more likely to call an HVAC contractor that’s transparent on pricing, while only 31% of contractors said they list prices online. That gap is the whole opportunity in one sentence.</p>
<p>{SRC['modern']}, drawn from more than 150,000 homeowners, found 65.78% called pricing “very important” when choosing a contractor, and 32.6% named unclear quotes as one of the things that would make them least likely to hire. Business buyers sound the same: 74% want clear, detailed pricing upfront and 69% list a lack of clear pricing among their top frustrations with vendors, per {SRC['mixology']}.</p>
<p>A fair caveat. Surveys measure what people say, and everybody says they want prices. What they do is messier. In accounts we’ve run, adding a real price to a service page usually trims the raw number of form fills a little and raises the share that turn into booked jobs. The people who disappear are mostly the ones who would have ghosted you after the estimate anyway.</p>
<p>So the question isn’t really whether customers want prices. It’s which version of a price helps you sell without boxing you in.</p>"""),

            ("Should you put prices on your website? Answer these six questions", f"""<p>Work down this list. The first “yes” usually tells you which method to use.</p>
<!--fig:decide-->
<p>A few notes on the hard calls.</p>
<p><b>If you’re the premium option,</b> showing price feels scary, and it’s often the best move you can make. A Woodlands landscaper who charges 30% more than the crew down the street is going to lose the price shoppers either way. Showing the number next to what makes it worth it (licensed irrigator, two-year plant warranty, same crew every visit) means the shoppers leave early and the people who value those things show up already sold.</p>
<p><b>If you’re the budget option,</b> a price is your best ad. Put it in the headline.</p>
<p><b>If every job really is custom,</b> you still have numbers you can share: a minimum project size, what past projects cost, or what drives the price. “Most of our commercial build-outs in the Energy Corridor fall between [your range]” is a price. So is “Our minimum project is [your price].” Both filter.</p>"""),

            ("The four ways to show price, compared", f"""<p>Here’s the short version of each method before we go through them one at a time.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Method</th><th>Best for</th><th>Sample wording</th><th>Watch out for</th></tr></thead>
<tbody>
<tr><td>Exact prices</td><td>Same job every time: grooming, tune-ups, cleanings, classes, memberships</td><td>“AC tune-up, one system: [your price]”</td><td>Keeping every page and listing current</td></tr>
<tr><td>Starting-at</td><td>Jobs with a real floor and upgrades on top</td><td>“Water heater replacement from [your price], installed”</td><td>A floor almost nobody actually pays</td></tr>
<tr><td>Ranges</td><td>Projects where size and finishes move the price</td><td>“Most hall bath remodels: [low] to [high]”</td><td>Ranges so wide they say nothing</td></tr>
<tr><td>Calculator or quiz</td><td>Many variables the customer can answer: roof size, pool shape, lot size</td><td>“Answer five questions, see your range”</td><td>Hiding the number behind the form</td></tr>
</tbody></table></div>
<!--fig:leadmix-->
<p>The chart is illustrative, not a benchmark, but the pattern matches what we see. More price clarity means fewer tire-kickers and a slightly smaller pile of leads. The calculator is the outlier because it adds a reason to fill out the form.</p>"""),

            ("Way 1: exact prices", f"""<p>Exact prices work when the job is the same every time, or close to it. Think a dog groomer in Katy, a drop-in fitness class in Sugar Land, a teeth cleaning for a cash-pay patient, or an AC tune-up before the Houston summer.</p>
<p>Done well, an exact price page shows three things: the price, what’s included, and what isn’t. “AC tune-up: [your price] for the first system, [your price] for each additional system. Includes coil cleaning, refrigerant check and a written report. Parts and refrigerant extra.” That last sentence saves you a dozen awkward conversations in July.</p>
<p>Two habits keep exact prices from turning into a problem. Put a date near the list (“Prices as of January 2027”) and change it when the prices change. And keep a single source of truth: the website, the Google Business Profile, the booking tool and the price sheet at the front desk should all say the same thing. A customer who sees one price on Google and a higher one on your site doesn’t assume a typo. They assume a trick.</p>
<p>If you’re writing the page from scratch, our post on {L('/blog/website-copy-that-sells/', 'website copy that sells')} covers how to frame what’s included so the price reads as fair.</p>"""),

            ("Way 2: starting-at prices", f"""<p>“Starting at” is the most common way service businesses show price, and the easiest to get wrong. It works when there’s a real floor: the smallest version of the job, done properly, that a real customer can actually buy at that price.</p>
<p>Say you run an HVAC company in Spring. “System replacements from [your price]” is honest if a customer with a small home and a standard unit really pays that. It’s a problem if the number is for a unit you don’t stock, or one you’d talk every customer out of. Texas law lists “advertising goods or services with intent not to sell them as advertised” as a deceptive practice, per {SRC['dtpa']}, and a floor nobody can buy is how businesses drift into that territory.</p>
<p>Make starting-at prices work harder by naming what moves the number up. “Most homes in The Woodlands and Spring need a 3- to 4-ton system. Price depends on tonnage, efficiency rating, ductwork condition and whether the air handler is in the attic.” Now the customer can guess where they’ll land, and your sales tech isn’t starting from zero.</p>
<!--fig:exactvsfrom-->"""),

            ("Way 3: price ranges", f"""<p>Ranges fit projects where size and choices drive the price: remodeling, fencing, landscaping, painting, custom closets, catering. The trick is to make the range narrow enough to mean something. “$5,000 to $100,000” helps nobody. Break it up instead.</p>
<p>Picture a remodeler working Cypress and Tomball. Instead of one range for “bathrooms,” the page shows three: a refresh (new vanity, fixtures, paint), a mid-range remodel (new tile, tub-to-shower conversion) and a full gut. Each gets its own range and a photo of a real finished job at that level. A homeowner can point to the middle one and say “that’s us,” which is exactly the sentence you want them to say before they call.</p>
<p>Ranges also give you room for Houston realities. Slab foundations, older plumbing in parts of Spring Branch, and permit timelines in different cities all move the number. Saying so on the page builds trust. Hiding it until the walk-through erodes it.</p>
<p>If your ranges change with material costs, review them every quarter. Old ranges that are now 20% low are worse than no ranges.</p>"""),

            ("Way 4: calculators and quizzes", f"""<p>When a price depends on several things the customer already knows (roof size and material, pool dimensions, lot size, number of rooms), an estimate tool lets them do the math themselves. Roofers, pool builders, solar installers, fence companies and cleaning services are all good fits.</p>
<!--fig:quiz-->
<p>The big decision is whether to show the range before or after you ask for contact info. Gating the number gets you more form fills. It also gets you more people who are annoyed when they hand over a phone number and then have to wait for a call to see a price. Our preference: show the range on screen, then offer something worth giving an email or phone number for, like a firm quote, a site visit slot or a financing estimate.</p>
<p>Keep it to five questions or fewer, use pictures for anything technical (“Which of these looks like your roof?”), and show the range with the main assumptions under it. Then make sure the tool’s submissions land in the same place as your other leads, with a source attached. Our guide to {L('/blog/track-form-submissions-phone-calls-ga4-google-ads/', 'tracking form submissions and calls in GA4 and Google Ads')} covers the setup.</p>"""),

            ("When should you not list prices?", f"""<p>There are businesses where a public price list hurts more than it helps. In our experience they fall into four groups.</p>
<p><b>Truly custom, high-ticket work.</b> A commercial general contractor or a custom home builder in Montgomery County can’t say much useful in a range. Show project types and sizes instead, plus a minimum.</p>
<p><b>Prices set by someone else.</b> Medical and dental practices where insurance decides what the patient pays shouldn’t post fees that only apply to cash patients without saying so. A clear “What will I pay?” page explaining how coverage works does more good.</p>
<p><b>Inputs that swing fast.</b> If your costs move weekly, publish what drives the price and update ranges on a schedule rather than posting a number you’ll have to honor.</p>
<p><b>Head-to-head with a cheaper rival on an identical product.</b> If your only difference is service, sell the service first and let price come up in the conversation.</p>
<p>Even then, publish something about money: minimums, financing, how you quote, how long a quote takes. Silence reads as expensive. Our post on {L('/blog/what-makes-a-homepage-convert/', 'what makes a homepage convert')} has more on answering the questions people won’t ask out loud.</p>"""),

            ("Do Texas or FTC rules apply to prices on your website?", f"""<p>Yes, though probably not the rule you’ve heard about. We’re marketers, not lawyers, so treat this as a map of what to ask your attorney.</p>
<p><b>The FTC’s “junk fees” rule is narrow.</b> The Rule on Unfair or Deceptive Fees took effect May 12, 2025, per {SRC['feesfr']}. It covers only businesses offering live-event tickets or short-term lodging, per {SRC['feesfaq']}. If that’s you (an event venue in Houston, a concert promoter, a host with a direct booking site for a Lake Conroe or Galveston rental), any price you advertise has to be the total price, shown more prominently than other pricing. Government charges, shipping and optional add-ons can be left out of that total, as long as they’re disclosed before payment. A mandatory “cleaning fee” or “service fee” can’t.</p>
<p><b>Texas deceptive trade practices law covers everyone else.</b> {SRC['dtpa']} lists, among other things, advertising goods or services with intent not to sell them as advertised; false or misleading statements about the reasons for, existence of or amount of price reductions; and failing to disclose information known at the time to induce a customer into a transaction they wouldn’t have entered.</p>
<p><b>After a storm, price gouging rules apply.</b> The same section bars taking advantage of a declared disaster by charging an exorbitant or excessive price for necessities, a list that includes lodging, building materials and construction tools. Roofers, tree services and restoration companies posting prices after a Houston hurricane should keep that in mind. Our {L('/blog/hurricane-season-marketing-playbook-houston-the-woodlands/', 'hurricane season marketing playbook')} covers the rest of storm-week advertising.</p>
<p><b>“Was” prices need to be real.</b> Under {SRC['former']}, a former price should be one you openly and actively offered for a reasonably substantial period, in good faith. The guide’s own example is a pen normally sold at $7.50, briefly listed at $10 so it can be advertised as “Were $10.” That’s the move to avoid.</p>
<!--fig:legal-->"""),

            ("Show the same price on Google, in your ads and on your site", f"""<p>Your website isn’t the only place a customer sees your price, and mismatches cost more than no price at all.</p>
<p><b>Google Business Profile.</b> Per {SRC['gbpserv']}, open your profile, select <b>Edit services</b>, choose a service, then add a price and description and save. Use the same wording as your website. For a lot of Houston service businesses, the profile gets more views than the site does, which is why we call it {L('/blog/google-business-profile-number-one-asset/', 'your number one marketing asset')}.</p>
<p><b>Google Ads price assets.</b> In Google Ads, go to <b>Campaigns</b>, then <b>Assets</b>, click the plus icon and choose <b>Price</b>. You need at least three items and Google recommends five or more; they can show as a set of up to eight cards, per {SRC['priceasset']}. Price assets are useful for fixed-price services because they pre-qualify the click before you pay for it.</p>
<p><b>Ad copy.</b> Putting a starting-at price in a Google or Meta ad does the same filtering at the top of the funnel. In accounts we’ve managed, it tends to lower click-through rate and raise the share of clicks that turn into calls. If your ads get clicks and no calls, our post on {L('/blog/google-ads-not-converting-clicks-no-calls/', 'Google Ads clicks with no calls')} walks through the other usual causes.</p>"""),

            ("Pricing a service area as big as Greater Houston", f"""<p>Houston is wide. A crew based in The Woodlands that takes a job in Katy spends half the morning on the Grand Parkway. If your price changes by distance, say so on the page instead of springing it on the phone.</p>
<!--fig:zones-->
<p>The simplest version is a home zone with no trip charge and one or two outer zones with a flat fee. List the towns or ZIP codes in each zone so nobody has to guess whether Magnolia counts. And make sure the same zones appear on your service-area pages, so a customer reading your Conroe page isn’t surprised by a fee your Spring page never mentioned.</p>"""),

            ("How to tell if showing prices worked", f"""<p>Give it 60 days and compare against the 60 days before. Lead count alone will mislead you, because the point of a price is to lose some leads.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Metric</th><th>What usually happens</th><th>Warning sign</th></tr></thead>
<tbody>
<tr><td>Total leads</td><td>Flat or slightly down</td><td>Down by half or more: price may be off, or worded badly</td></tr>
<tr><td>Leads that book a visit or call back</td><td>Up</td><td>No change: people aren’t reading the price</td></tr>
<tr><td>Close rate on quotes</td><td>Up</td><td>Down: the published price is lower than what you quote</td></tr>
<tr><td>Average job size</td><td>Steady</td><td>Falling: a starting-at price may be anchoring too low</td></tr>
<tr><td>Time spent on estimates</td><td>Down</td><td>Same: your team isn’t pointing people to the page</td></tr>
</tbody></table></div>
<p>To read those numbers you need to know where each lead came from and what happened to it. If that part is fuzzy, start there; our post on {L('/blog/understanding-cost-per-lead/', 'understanding cost per lead')} explains why cost per <i>booked</i> lead is the number that matters. We build pricing pages, estimate tools and the tracking behind them as part of our {L('/services/web-design-seo-pr/', 'web design and SEO work')}.</p>
<p>If you’re stuck between a starting-at price and a quote tool, or you’re not sure your current price page is costing you calls, <a href="/contact/">get in touch</a>, tell us what you sell and where, and a senior strategist will map out how we’d show it.</p>"""),
        ],
        "faq": [
            ("Do I have to list prices on my business website?",
             "For most local service businesses, no general rule requires posting prices online, though some industries have their own disclosure rules, so check yours. Businesses that sell live-event tickets or short-term lodging must show the total price whenever they advertise a price, under the FTC fees rule. For everyone else, the law cares that any price you do show is honest, buyable and not missing fees you already knew about."),
            ("Should contractors put prices on their website?",
             "Usually yes, in the form of starting-at prices, ranges by project type or an estimate tool. An ACHR News survey found 70% of homeowners were more likely to call an HVAC contractor that is transparent on pricing. Exact prices rarely fit contracting work, but a real floor and a list of what pushes the price up help homeowners decide to call and save your estimators time."),
            ("Is it misleading to advertise a starting at price?",
             "Not if real customers can buy the job at that price. It becomes a problem when the floor is for an option you don’t offer, don’t stock or routinely talk people out of. Texas law lists advertising services with intent not to sell them as advertised as a deceptive practice. Say what the starting price includes and what raises it, and keep it current."),
            ("Will showing prices on my website reduce leads?",
             "It often trims raw lead count a little and improves how many leads turn into booked jobs, in our experience. The people you lose are mostly the ones who would have dropped out after hearing the price anyway. Judge the change by booked appointments, close rate and average job size over 60 days, not by form fills alone."),
            ("How do I add prices to my Google Business Profile?",
             "Open your Business Profile, choose Edit services, select the service and add a price and a short description, then save. Use the same price and wording as your website so customers don’t see two numbers. For paid search, Google Ads price assets let you show at least three priced services under your ad, with five or more recommended."),
        ],
        "figures": {
            "research": {
                "type": "stats",
                "title": "What buyers say about prices online",
                "stats": [["70%", "of homeowners more likely to call an HVAC pro with clear pricing"], ["31%", "of HVAC contractors list prices online"], ["32.6%", "of homeowners say unclear quotes make them less likely to hire"], ["74%", "of B2B buyers want clear pricing upfront"]],
                "note": "Sources: ACHR News with myCLEARopinion; Modernize 2025; Mixology via DesignRush",
                "alt": "Survey statistics on putting prices on your website for Houston and The Woodlands service businesses",
                "caption": "The gap between the first two numbers is where a Houston contractor can stand out.",
            },
            "decide": {
                "type": "steps",
                "title": "Which way should you show price?",
                "sub": "Start at the top; the first yes usually decides it",
                "steps": [["Same job every time?", "Post exact prices with what’s included."], ["Real floor, upgrades on top?", "Use a starting-at price you actually sell."], ["Size and finishes drive it?", "Show ranges by project tier with photos."], ["Customer knows the variables?", "Build a five-question estimate tool."], ["Fully custom or insurance-set?", "Publish minimums, past project sizes and how you quote."]],
                "alt": "Decision steps for choosing how to show prices on a website for Houston and The Woodlands businesses",
                "caption": "Most service businesses land on the second or third step. Few need to say nothing at all.",
            },
            "leadmix": {
                "type": "bars",
                "title": "How each method tends to change leads",
                "sub": "Share of form fills that book a visit, by how price is shown",
                "items": [["No price, “call for quote”", 30, "30%"], ["Starting-at price", 42, "42%"], ["Ranges by project tier", 48, "48%"], ["Estimate tool, range shown", 52, "52%"], ["Exact price list", 60, "60%"]],
                "highlight": [3],
                "note": "Illustrative example, not a benchmark",
                "alt": "Illustrative bar chart of lead booking rates by pricing method on a Houston or The Woodlands business website",
                "caption": "Illustrative example. Your numbers will differ, but the order usually holds.",
            },
            "exactvsfrom": {
                "type": "compare",
                "neutral": True,
                "title": "Exact price or starting-at price?",
                "left": {"title": "Exact price", "items": ["Fastest yes from customers", "Easy to match on Google and ads", "Must be updated every change", "No room for odd jobs", "Best for fixed-scope services"]},
                "right": {"title": "Starting-at price", "items": ["Room for size and upgrades", "Needs a floor people really buy", "List what pushes price up", "Sets expectations before the visit", "Best for installs and replacements"]},
                "alt": "Comparison of exact prices and starting-at prices on websites for Houston and The Woodlands service businesses",
                "caption": "Both work. The wrong choice is a starting-at price that nobody pays.",
            },
            "quiz": {
                "type": "funnel",
                "title": "A five-question estimate tool",
                "stages": [["Visitor starts the tool", "100%"], ["Answers all questions", "60%"], ["Sees price range", "60%"], ["Asks for firm quote", "20%"], ["Books a visit", "12%"]],
                "note": "Illustrative example",
                "alt": "Funnel showing an illustrative website estimate tool for a Houston or The Woodlands roofer or pool builder",
                "caption": "Illustrative example. Showing the range before the form keeps the drop at step four honest.",
            },
            "legal": {
                "type": "checklist",
                "title": "Before a price goes live",
                "sub": "Questions to run past your attorney in Texas",
                "items": ["Can a real customer buy it at this price?", "Are mandatory fees in the number?", "Any “was” price actually charged for a real stretch?", "Is what’s included spelled out?", "Do trip charges and zones show on the page?", "Is the same price on Google and in ads?", "Do you sell event tickets or short-term stays?", "Storm week: any necessities priced above normal?"],
                "alt": "Checklist of FTC and Texas pricing rules for website prices at Houston and The Woodlands businesses",
                "caption": f"Based on {SRC['feesfaq']}, {SRC['dtpa']} and {SRC['former']}. Not legal advice.",
            },
            "zones": {
                "type": "map",
                "title": "Pricing by zone from The Woodlands",
                "sub": "Example: no trip fee at home, flat fees farther out",
                "highlight": ["The Woodlands", "Spring", "Conroe", "Magnolia", "Tomball", "Kingwood", "Katy"],
                "note": "Illustrative example",
                "alt": "Map of Greater Houston showing an illustrative service zone pricing setup based in The Woodlands",
                "caption": "Illustrative example. List the towns in each zone so the fee is never a surprise.",
            },
        },
    },
    # ------------------------------------------------------------------ post 2: irresistible offer
    {
        "slug": "how-to-create-an-irresistible-offer",
        "title": "How to Create an Offer Customers Can’t Ignore (Without Discounting Yourself Broke)",
        "seo_title": "How to Create an Irresistible Offer (Without Discounting)",
        "desc": "An offer worksheet for Houston small businesses: value stacks, real guarantees, honest urgency, FTC rules on “free,” and the math on what a discount costs.",
        "category": "Strategy",
        "icons": ["Meta", "Google Ads", "Instagram"],
        "art": "b2",
        "hero": "ticket",
        "hero_alt": "Illustration of a ticket for a guide to creating an irresistible offer for Houston and The Woodlands businesses",
        "related": ["landing-pages-101", "social-proof-reviews-testimonials", "facebook-ad-examples-local-business"],
        "sections": [
            (None, f"""<p>100%. That’s how much more you have to sell just to break even on a 20% discount if your gross margin is 40%. Twice the jobs, twice the trucks on I-45, same profit.</p>
<p><b>To create an offer customers can’t ignore, make it for one kind of customer with one problem, stack extras that cost you little, take the risk off the buyer with a guarantee you can afford, give an honest reason to act now, and make the next step easy.</b> A discount is the last lever to pull, not the first.</p>
<!--fig:mathtiles-->
<p>This post is a worksheet. Fill it in for one service and you’ll have an offer you can run in ads, on your website and in an email this week. We’ll also cover the FTC and Texas rules on “free,” guarantees and urgency, because a great offer that gets you a letter from the attorney general isn’t great.</p>"""),

            ("How much does a discount really cost you?", f"""<p>More than the percentage on the coupon. A discount comes straight out of your gross profit, the money left after the cost of doing the job. If that’s 40% of the price, 20% off cuts your profit on that job in half.</p>
<p>The break-even formula is simple: extra sales needed = discount ÷ (margin − discount). With a 40% margin and a 20% discount, that’s 20 ÷ 20, or 100% more sales.</p>
<!--fig:breakeven-->
<div class="tbl bp-tbl"><table>
<thead><tr><th>Your gross margin</th><th>10% off</th><th>15% off</th><th>20% off</th><th>25% off</th></tr></thead>
<tbody>
<tr><td>30%</td><td>+50%</td><td>+100%</td><td>+200%</td><td>+500%</td></tr>
<tr><td>40%</td><td>+33%</td><td>+60%</td><td>+100%</td><td>+167%</td></tr>
<tr><td>50%</td><td>+25%</td><td>+43%</td><td>+67%</td><td>+100%</td></tr>
<tr><td>60%</td><td>+20%</td><td>+33%</td><td>+50%</td><td>+71%</td></tr>
</tbody></table></div>
<p>Read across your row. If you run a remodeling or HVAC business with margins near 30% to 40%, a 20% discount has to double or triple your sales to break even. That rarely happens. Worse, a steady diet of discounts teaches your Houston customers to wait for the next one.</p>
<p>Discounts have a place: clearing a slow week, a one-time grand opening (our {L('/blog/grand-opening-marketing-plan-30-days/', '30-day grand opening plan')} uses one), or rewarding loyal customers. They just shouldn’t be the whole offer.</p>"""),

            ("What makes an offer irresistible?", f"""<p>An offer is everything the customer gets, what it costs them, and why they should say yes now. Price is one piece. The pieces that do the most work are usually the others.</p>
<!--fig:worksheetsteps-->
<p>The order matters. Most owners start with the discount and work backward. Start with the customer and their problem instead, and you’ll often find you don’t need the discount at all.</p>"""),

            ("The offer worksheet", f"""<p>Copy this into a doc and fill in the right column for one service. The example answers are for a hypothetical HVAC company in Spring selling a spring tune-up.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Part</th><th>Question to answer</th><th>Example answer</th></tr></thead>
<tbody>
<tr><td>1. Who</td><td>Which customer, with which problem, right now?</td><td>Homeowners in Spring and The Woodlands whose AC is 8+ years old and who dread a July breakdown</td></tr>
<tr><td>2. Outcome</td><td>What do they get, in their words?</td><td>“Know your AC will make it through August”</td></tr>
<tr><td>3. Core offer and price</td><td>What exactly is the service, and what does it cost?</td><td>Full tune-up and written system report, [your price]</td></tr>
<tr><td>4. Value stack</td><td>What can you add that costs you little and matters to them?</td><td>Priority scheduling through September; photo report of the coil and drain line</td></tr>
<tr><td>5. Risk reversal</td><td>What happens if it doesn’t work out?</td><td>If we recommend a repair and you book it within 30 days, the tune-up price comes off the repair</td></tr>
<tr><td>6. Reason to act now</td><td>Why this week and not later? (Must be true.)</td><td>We cap tune-ups at a set number per week in April and May, when crews are free</td></tr>
<tr><td>7. Next step</td><td>One action, as easy as possible</td><td>Pick a time online or text us</td></tr>
<tr><td>8. Fine print</td><td>What’s excluded, in plain words, near the offer</td><td>One system per visit; parts and refrigerant extra</td></tr>
</tbody></table></div>
<p>If a line is hard to fill in, that’s the weak spot. Usually it’s line 1. “Everybody who needs AC work” is not a who.</p>"""),

            ("Build a value stack that costs you little", f"""<p>The best extras are cheap for you and valuable to the buyer. You already own most of them: your schedule, your knowledge, your follow-up and the parts of the job you do anyway but never mention.</p>
<!--fig:stackcost-->
<p>Some Houston-flavored examples. A roofer in The Woodlands or Conroe can include a pre-hurricane-season photo inspection every May. A plumber can add a freeze-prep visit before the first hard freeze. A pool company can include a post-storm cleanup slot. A dental practice can hand new patients a written treatment plan with costs before any work starts. None of these cost much, and all of them answer a worry the customer already has.</p>
<p>Two rules. Each extra has to be something the customer would actually want, not filler. And write the stack out item by item on the page. “Plus much more!” adds nothing. A list of five specific things makes the price look smaller. If you need help writing it, our post on {L('/blog/website-copy-that-sells/', 'website copy that sells')} covers the wording.</p>"""),

            ("Guarantees: take the risk off the buyer, for real", f"""<p>A guarantee answers the question every new customer has and few will ask: what if this goes badly? In {SRC['modern']}, warranties and guarantees ranked second only to price among what homeowners called very important when choosing a contractor.</p>
<p>The FTC has guidance here. Under {SRC['guar']}, terms like “Satisfaction Guarantee” or “Money Back Guarantee” should be used only if you refund the full purchase price when the buyer asks, and any limits or conditions should be disclosed clearly enough that people notice and understand them. So if your “satisfaction guarantee” really means “we’ll come back once to fix it,” call it that.</p>
<p>Guarantees we like for local service businesses, because they’re specific and affordable:</p>
<ul>
<li><b>Show-up guarantee.</b> “If we’re more than an hour late for your window, [your credit] off.” Costs you only when you fail, and pushes the team to be on time.</li>
<li><b>Redo guarantee.</b> “If any part of the job isn’t right, we come back and fix it at no charge within 30 days.”</li>
<li><b>Credit guarantee.</b> The tune-up example above: the fee isn’t lost if they buy more.</li>
<li><b>Full refund.</b> Best for low-cost, high-margin services like a first class, a trial or a consult.</li>
</ul>
<p>Pair the guarantee with proof. Reviews and before-and-after photos make it believable; our guide to {L('/blog/social-proof-reviews-testimonials/', 'social proof and testimonials')} covers what to show and where.</p>"""),

            ("How do you create urgency without fake countdown timers?", f"""<p>Use reasons that are true. Houston hands you plenty of them: summer heat, freeze season, hurricane season starting June 1, the school calendar, the rodeo, the holidays. Your own capacity is another. If your crews really can only take so many jobs before summer, saying so is honest urgency.</p>
<p>The fake kind gets businesses in trouble. In its September 2022 staff report on dark patterns, the FTC called out fake countdown timers and scarcity claims designed to push people to act fast, per {SRC['dark']}. Texas law adds its own lines: {SRC['dtpa']} lists advertising with intent not to supply reasonably expected demand (unless the ad discloses a limit on quantity) and false or misleading statements about the reasons for or amount of price reductions.</p>
<!--fig:urgency-->
<p>A practical test: if a customer screenshotted your deadline and came back the day after it passed, would the offer really be gone? If not, drop the deadline and use a different reason to act. For a calendar of real Houston deadlines, our {L('/blog/seasonal-marketing-greater-houston/', 'guide to Houston’s marketing seasons')} lays them out by industry.</p>"""),

            ("Can you advertise something as free? The FTC rules", f"""<p>Yes, carefully. “Free” is the most powerful word in an offer, which is why the FTC has a whole guide on it. A few points from {SRC['free']}:</p>
<ul>
<li>When “free” depends on buying something else, the conditions should be stated clearly and conspicuously at the outset of the offer. An asterisk leading to a footnote doesn’t count.</li>
<li>Customers can assume you’re not making up the cost of the free item by marking up the thing they have to buy, or by swapping in a lesser product or service. The paid item should be at its regular price, generally the price it was openly and actively sold at for the prior 30 days.</li>
<li>Don’t run a “free” offer on the same product or service in one trade area for more than six months in any 12-month period. Leave at least 30 days between offers, and run no more than three in that area in a year.</li>
</ul>
<p>In plain terms: if you add a “free” second-system check to a tune-up, the tune-up shouldn’t quietly cost more that month, and the offer shouldn’t run all year. A free estimate with genuinely no strings isn’t a buy-one-get-one deal, but it still needs to be actually free and without obligation, or it’s a sales tactic wearing a costume.</p>
<p>The same goes for “was” prices. A price you cut “from” has to be one you really charged, in good faith, for a reasonably substantial period, per {SRC['former']}.</p>"""),

            ("Memberships and auto-renewing offers", f"""<p>Maintenance plans, memberships and subscriptions are some of the best offers a local business can make, because they turn one sale into many. They’re also where the FTC is most active.</p>
<p>The FTC’s 2024 “click to cancel” rule was vacated by the Eighth Circuit in 2025 on procedural grounds, and the agency opened a new rulemaking in March 2026, with comments due April 13, 2026, per {SRC['c2c']}. The same analysis notes the FTC kept bringing cases against subscription practices under existing law in the meantime. So don’t read the court ruling as permission. Tell people the price, how often they’ll be charged and how to cancel before they sign up, and make canceling as easy as joining.</p>"""),

            ("Before and after: four hypothetical Houston offers", f"""<p>These businesses are made up. The pattern is the one we see over and over: a percentage-off offer that teaches customers to wait, replaced with something specific that holds its price.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Business</th><th>Before</th><th>After</th><th>Why it works better</th></tr></thead>
<tbody>
<tr><td>HVAC company, Spring</td><td>“10% off any service!”</td><td>Spring tune-up at [your price] with a photo report, priority summer scheduling and the fee credited toward any repair booked within 30 days. Limited weekly slots in April and May.</td><td>Full price, real capacity limit, and a reason to book now that isn’t a coupon</td></tr>
<tr><td>Med spa, The Woodlands</td><td>“$50 off your first treatment”</td><td>New-client consult and written treatment plan for [your price], applied to the first treatment, with a two-week check-in visit included</td><td>Lowers the risk of a first visit without cutting the treatment price</td></tr>
<tr><td>Martial arts studio, Katy</td><td>“First month free!”</td><td>Two-week trial for [your price], uniform included, trial fee refunded if your child doesn’t want to come back. Beginner class capped at a set size.</td><td>Paying a little filters out no-shows; the refund removes the parent’s risk</td></tr>
<tr><td>Lawn and landscape company, Kingwood</td><td>“15% off your first mow”</td><td>Spring cleanup plus four weekly mows for [your price], with a missed-week guarantee: if rain or we skip a week, the next visit is credited</td><td>Sells a season instead of one mow; the guarantee answers the “will they show up?” worry</td></tr>
</tbody></table></div>
<!--fig:hvacbeforeafter-->
<p>Notice that none of the “after” offers is cheaper per visit. They’re easier to say yes to, which is a different thing.</p>
<!--fig:offermap-->"""),

            ("How to test an offer before you bet the season on it", f"""<p>Run the new offer against the old one where you can measure both. A Meta ad set with two versions, two Google Ads landing pages, or two emails to halves of your list all work. Give each version enough traffic to mean something; for most local businesses in Houston and The Woodlands that’s at least a few weeks.</p>
<p>Measure the right thing. Clicks and form fills tell you which offer is more interesting. Booked jobs, average ticket and profit per job tell you which one is better. An offer that pulls 30% fewer leads at full price can easily make more money than one that pulls more at 20% off. Use the table above to check.</p>
<p>The landing page matters as much as the offer. Put the offer in the headline, the stack and guarantee right under it, and the form or phone number where a thumb can reach it. Our posts on {L('/blog/landing-pages-101/', 'landing pages')} and {L('/blog/facebook-ad-examples-local-business/', 'Facebook ad examples for local businesses')} show how to lay that out, and if you’re also deciding whether to publish prices at all, see {L('/blog/should-you-put-prices-on-your-website/', 'should you put prices on your website')}. Our {L('/services/paid-social-advertising/', 'paid social')} team runs these tests every week.</p>
<p>If your best offer right now is a percentage off and you suspect it’s costing more than it brings in, <a href="/contact/">get in touch</a>. Tell us what you sell and what your margins look like, and a senior strategist will sketch an offer and a test plan for it.</p>"""),
        ],
        "faq": [
            ("How do I make an offer without giving a discount?",
             "Keep your price and add value instead. Stack extras that cost you little but matter to the customer, such as priority scheduling, a follow-up visit or a written report. Add a guarantee that removes the risk of trying you, and give a true reason to act now, like limited weekly capacity before summer. Most customers respond to lower risk and more certainty as strongly as to a lower price."),
            ("Is a 20 percent off discount worth it for a small business?",
             "Usually not as an ongoing offer. With a 40 percent gross margin, a 20 percent discount means you need twice the sales to earn the same profit. At a 30 percent margin you need three times the sales. Discounts can work for clearing a slow week or a one-time opening, but they rarely pay for themselves as a standing promotion."),
            ("Can I say free if a customer has to buy something?",
             "Yes, under the FTC guide on free offers, if the conditions are stated clearly at the outset and not buried in a footnote, and the item they must buy is at its regular price. Don’t raise that price or swap in a lesser version to cover the cost. The guide also says not to run the same free offer in one area for more than six months a year."),
            ("Are countdown timers on websites legal?",
             "A countdown to a real deadline is fine. A timer that resets, or a deadline that never actually ends the offer, is the kind of fake urgency the FTC flagged in its 2022 report on dark patterns. Texas law also treats false statements about price reductions as deceptive. If the offer would still be there the day after the timer hits zero, remove the timer."),
            ("What is a good guarantee for a service business?",
             "One that is specific, affordable and easy to claim. Good examples include a show-up guarantee with a credit if you arrive late, a redo guarantee within 30 days, or a fee credited toward the next job. If you call it a money-back or satisfaction guarantee, FTC guidance says you should refund the full price on request and spell out any conditions clearly."),
        ],
        "figures": {
            "mathtiles": {
                "type": "stats",
                "title": "One $400 job, 40% margin, 20% off",
                "stats": [["$160", "gross profit at full price"], ["$80", "gross profit after 20% off"], ["2x", "jobs needed to earn the same"]],
                "note": "Illustrative example; your margin changes the math",
                "alt": "Discount math tiles showing the profit cost of a 20% discount for a Houston or The Woodlands service business",
                "caption": "Illustrative example. The coupon says 20%. Your profit drops 50%.",
            },
            "breakeven": {
                "type": "bars",
                "title": "Extra sales needed to break even",
                "sub": "At a 40% gross margin, by size of discount",
                "items": [["10% off", 33, "+33%"], ["15% off", 60, "+60%"], ["20% off", 100, "+100%"], ["25% off", 167, "+167%"], ["30% off", 300, "+300%"]],
                "highlight": [2],
                "note": "Formula: discount ÷ (margin − discount)",
                "alt": "Bar chart of extra sales a Houston or The Woodlands business needs to break even on discounts at a 40% margin",
                "caption": "The curve bends fast. Past 20% off, very few local businesses can sell enough to make it up.",
            },
            "worksheetsteps": {
                "type": "steps",
                "title": "Build the offer in this order",
                "sub": "Price comes late, not first",
                "steps": [["Pick one customer", "One type of buyer with one problem, right now."], ["Name the outcome", "What they get, in the words they use."], ["Set the core and price", "The service, what’s in it, what it costs."], ["Stack cheap value", "Extras that cost you little and matter to them."], ["Reverse the risk", "A guarantee you can afford to honor."], ["Give a true deadline", "Season, capacity or a real price change."]],
                "alt": "Six steps to build an irresistible offer for a Houston or The Woodlands small business",
                "caption": "Owners who start at step three end up discounting. Start at step one.",
            },
            "stackcost": {
                "type": "columns",
                "title": "What stack items cost you",
                "sub": "Cost to the business as a share of what the customer thinks it’s worth",
                "labels": ["Priority booking", "Photo report", "Follow-up visit", "Extended labor warranty", "Fee credit"],
                "values": [5, 8, 30, 15, 25],
                "highlight": [0, 1],
                "y_label": "Cost vs. value",
                "note": "Illustrative example",
                "alt": "Column chart of value stack costs for an illustrative Houston or The Woodlands service business offer",
                "caption": "Illustrative example. Scheduling and information are the cheapest things you can give away.",
            },
            "urgency": {
                "type": "checklist",
                "title": "Is your urgency honest?",
                "sub": "Check every line before the offer goes live",
                "items": ["The deadline is real and you’ll enforce it", "Any countdown timer doesn’t reset", "Limited slots match real crew capacity", "Quantity limits are stated in the ad", "“Was” prices were actually charged", "Seasonal reasons are true for Houston", "Price increases have a real date"],
                "alt": "Checklist for honest urgency in offers for Houston and The Woodlands businesses under FTC and Texas rules",
                "caption": f"Drawn from {SRC['dark']} and {SRC['dtpa']}. Not legal advice.",
            },
            "hvacbeforeafter": {
                "type": "compare",
                "title": "The Spring HVAC offer, rebuilt",
                "left": {"title": "Before: 10% off", "items": ["Same coupon as every competitor", "Cuts profit on every job", "No reason to book this week", "Trains customers to wait", "Attracts bargain hunters"]},
                "right": {"title": "After: tune-up plus", "items": ["Full price, clear inclusions", "Fee credited toward repairs", "Priority summer scheduling", "Real weekly slot limit", "Attracts owners who plan ahead"]},
                "alt": "Comparison of a discount offer and a value-stacked offer for a hypothetical Spring, Texas HVAC company near The Woodlands",
                "caption": "Hypothetical business. Same service, same price, a much better reason to call.",
            },
            "offermap": {
                "type": "map",
                "title": "Where our four example offers live",
                "sub": "Hypothetical businesses across Greater Houston",
                "highlight": ["Spring", "The Woodlands", "Katy", "Kingwood"],
                "alt": "Map of Greater Houston marking Spring, The Woodlands, Katy and Kingwood for four hypothetical offer examples",
                "caption": "Different towns, same lesson: sell certainty before you sell savings.",
            },
        },
    },
    # ------------------------------------------------------------------ post 3: lead magnet
    {
        "slug": "how-to-create-a-lead-magnet",
        "title": "How to Create a Lead Magnet That Brings In Real Leads",
        "seo_title": "How to Create a Lead Magnet That Brings In Real Leads",
        "desc": "Lead magnet ideas by industry for Houston businesses, plus how to build one, where to promote it, the follow-up emails, and CAN-SPAM and Texas SB 140 notes.",
        "category": "Strategy",
        "icons": ["Google Ads", "Meta", "HubSpot"],
        "art": "b3",
        "hero": "filter",
        "hero_alt": "Illustration of a filter for a guide to creating a lead magnet for Houston and The Woodlands businesses",
        "related": ["email-marketing-basics", "turn-your-website-into-a-lead-machine", "speed-to-lead-response-time-follow-up-crm"],
        "sections": [
            (None, f"""<p>Picture a pool builder in Cypress in January. Their website has a “Get a Quote” button, and almost nobody clicks it. That’s not because nobody wants a pool. The families who’ll sign a contract in March aren’t ready to sit across from a salesperson yet. They’re reading, comparing and quietly doing math.</p>
<p>Now picture the same site offering a two-page “What a pool really costs in Northwest Houston” guide, with ranges by size, the extras people forget and an HOA approval checklist. Some of those quiet readers trade an email address for it. In March, the builder is already in their inbox.</p>
<p><b>That’s a lead magnet: a small, specific resource your ideal customer wants before they’re ready to buy, offered in exchange for contact details.</b> The ones that bring in real leads answer a question people ask right before hiring, deliver instantly and lead into a short follow-up that ends in a conversation.</p>
<p>This guide has an idea bank by industry, the build steps, where to promote it around Houston and The Woodlands, the follow-up emails, and the email and texting rules you need to follow.</p>"""),

            ("What makes a lead magnet bring in real leads?", f"""<p>Most lead magnets fail in one of two ways. They’re too broad (“The Ultimate Guide to Home Improvement”), so they attract people who’ll never buy. Or they’re too much work (a 40-page ebook), so nobody finishes them and nobody remembers who sent it.</p>
<p>The ones that work share five traits:</p>
<ul>
<li><b>Close to the purchase.</b> It answers a question people ask in the weeks before hiring, like cost, timing, what to compare, or whether they need the service at all.</li>
<li><b>Specific.</b> One type of customer, one problem. “For Woodlands homeowners with AC units over 10 years old” beats “for homeowners.”</li>
<li><b>Fast.</b> Useful in five minutes. A checklist, a one-page guide, a calculator, a short quiz.</li>
<li><b>Proof of skill.</b> It shows you know things the competition doesn’t bother to explain.</li>
<li><b>A natural next step.</b> The last page points to the service you sell, so the follow-up feels like help, not a pitch.</li>
</ul>
<!--fig:specific-->"""),

            ("Lead magnet ideas by industry", f"""<p>Steal freely. Every idea here is built around a question we hear Houston-area customers ask before they buy.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Industry</th><th>Lead magnet idea</th><th>Why it pulls buyers</th></tr></thead>
<tbody>
<tr><td>HVAC</td><td>“Repair or replace?” worksheet: system age, repair cost and summer bills</td><td>Catches owners deciding between a repair and a new system</td></tr>
<tr><td>Roofing</td><td>Before-hurricane-season roof photo checklist (send it in May)</td><td>Homeowners want to know their roof is ready before June 1</td></tr>
<tr><td>Plumbing</td><td>Freeze-prep checklist for slab homes and exposed pipes</td><td>Downloaded when a freeze is in the forecast, right when calls spike</td></tr>
<tr><td>Pool builders</td><td>Pool cost guide by size, plus an HOA approval checklist</td><td>Cost and approval are the two questions before every contract</td></tr>
<tr><td>Remodelers</td><td>Kitchen or bath budget planner with three finish levels</td><td>Turns “how much?” into a range the buyer chooses</td></tr>
<tr><td>Dental and medical</td><td>“What will my visit cost?” insurance decoder</td><td>Removes the money worry that delays booking</td></tr>
<tr><td>Med spas</td><td>Three-question treatment quiz with a suggested plan</td><td>Turns browsing into a specific consult request</td></tr>
<tr><td>Real estate</td><td>First-year homeowner guide with the homestead exemption deadline</td><td>Useful to buyers and sellers; partners will hand it out</td></tr>
<tr><td>Estate and family law</td><td>Texas estate planning document checklist</td><td>Shows what a client needs before the first meeting</td></tr>
<tr><td>CPAs and bookkeepers</td><td>Year-end small business records checklist</td><td>Lands in December, when owners start worrying about taxes</td></tr>
<tr><td>Event venues and caterers</td><td>Office holiday party planner with per-guest budget</td><td>Corporate planners need a number for the boss</td></tr>
<tr><td>Fitness and kids’ activities</td><td>Parent guide: how to choose a program and what a first class looks like</td><td>Lowers the nerves of a first visit</td></tr>
<tr><td>Industrial and B2B</td><td>Spec sheet library or vendor qualification packet</td><td>Procurement teams need it on file before they can buy</td></tr>
</tbody></table></div>
<p>A note on the real estate idea: Texas homestead exemption applications are generally due before May 1, per {SRC['homestead']}. A reminder guide sent to every client who closed that year is a lead magnet and a referral engine at once, especially across Harris and Montgomery counties, where a lot of buyers are new to Texas.</p>
<p>Pick the idea closest to your highest-value service. If you sell AC tune-ups and replacements, the “repair or replace” worksheet beats a maintenance checklist, because it attracts people closer to the bigger sale.</p>"""),

            ("Which lead magnet format works best?", f"""<p>The format matters less than the question it answers, but some formats sit closer to a buying decision than others.</p>
<!--fig:formats-->
<p>Cost guides and quizzes rank high because they deal with money and fit, the two things people decide just before hiring. Checklists are quick to make and great for seasonal timing. Ebooks and generic newsletters rank lowest: they attract readers, and readers aren’t the same as buyers.</p>
<p>Video can work too, especially for a business where trust is the barrier. A five-minute walkthrough of “what happens at your first appointment” does the job of a guide and puts your face on it.</p>"""),

            ("How to create a lead magnet in a week", f"""<p>You don’t need a designer or a new platform. A Google Doc exported to PDF, or a simple Canva layout, is enough for most local businesses. What matters is the content and the plumbing behind it.</p>
<!--fig:build-->
<p><b>Keep the form short.</b> Name and email for a guide or checklist. Add ZIP code if you serve a big area and want to sort leads by town, since a lead in Magnolia and a lead in Pearland may need different crews. Ask for a phone number only when the magnet is closer to a quote, like a calculator or an assessment, and say why you’re asking.</p>
<p><b>Ask for texting consent separately.</b> If you want to text people, add a separate, unchecked box that says they agree to receive marketing texts from your business, and keep a record of it. More on why below.</p>
<p><b>Deliver instantly.</b> Show the download on the thank-you page and send it by email at the same time. If the first email lands an hour later, half the people have forgotten they asked.</p>
<p><b>Track it as its own conversion.</b> Set the thank-you page or form submission as a conversion in GA4 and your ad accounts, separate from quote requests. A download is worth less than a quote request, and your ads should know the difference.</p>"""),

            ("Where to promote your lead magnet", f"""<p>Start with traffic you already have, then pay for more.</p>
<p><b>Your own website.</b> Put the offer inside the service pages and blog posts that match it, where it reads as part of the page, and use a pop-up only as a backup. A “repair or replace?” worksheet belongs on the AC replacement page. Our post on {L('/blog/turn-your-website-into-a-lead-machine/', 'turning your website into a lead machine')} covers placement.</p>
<p><b>Google Business Profile.</b> A post with the guide and a link to the landing page puts it in front of people already looking at your listing. See {L('/blog/google-business-profile-posts-do-they-work/', 'whether Google Business Profile posts work')} for what to expect.</p>
<p><b>Google Ads.</b> Point search ads for research-stage keywords (“how much does a pool cost Houston,” “AC repair or replace”) at the landing page. Google’s lead form assets can also collect the info without a landing page; you’ll need a good policy history and a linked privacy policy, and leads can be downloaded only from the last 30 days, per {SRC['leadform']}, so connect them to your CRM. Our {L('/services/search-marketing/', 'search marketing')} team sets these up.</p>
<p><b>Meta lead ads.</b> Instant forms are cheap and fast, and they bring in a lot of people who tapped without reading. Add a question or two that requires a real answer. Our post on {L('/blog/facebook-lead-ads-bad-leads-fix-quality/', 'fixing bad Facebook lead ads')} covers the settings.</p>
<p><b>Offline.</b> A QR code on invoices, truck wraps, yard signs and leave-behinds. Partners, too: a realtor in Kingwood or The Woodlands handing out your first-year homeowner guide is a warm introduction.</p>
<!--fig:geo-->
<p>Match the magnet to the map. A hurricane prep checklist belongs in front of homeowners in Clear Lake, League City and Pearland in May. A freeze checklist works metro-wide the day a hard freeze hits the forecast. A pool cost guide does best in the newer subdivisions of Cypress, Katy and Fulshear.</p>"""),

            ("The follow-up sequence that turns downloads into conversations", f"""<p>The download is the start. Most of the leads come from what you send in the next two weeks. Here’s the sequence we’d start with for a cost guide or checklist.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>When</th><th>Email</th><th>Goal</th></tr></thead>
<tbody>
<tr><td>Instantly</td><td>“Here’s your guide” with the link and one sentence on who you are</td><td>Deliver it and get recognized</td></tr>
<tr><td>Day 1</td><td>The one mistake people make with this decision</td><td>Show expertise and get a reply</td></tr>
<tr><td>Day 3</td><td>A short case: a typical project, what it cost and how long it took (real, with permission)</td><td>Make the outcome concrete</td></tr>
<tr><td>Day 6</td><td>Answers to the three questions people ask before booking</td><td>Remove the last objections</td></tr>
<tr><td>Day 10</td><td>A direct invite: book a visit, consult or quote, with your offer</td><td>Ask for the conversation</td></tr>
<tr><td>Day 14</td><td>“Should I keep sending these?” with a one-click way to stay or leave</td><td>Clean the list and catch late deciders</td></tr>
</tbody></table></div>
<!--fig:sequence-->
<p>Write like a person. Plain text emails from a real name at your company often do better than designed newsletters for this sequence. For subject lines, our post on {L('/blog/email-subject-lines-that-get-opened/', 'email subject lines that get opened')} has examples.</p>
<p>When someone replies or books, take them out of the sequence and get them to a human fast. If the magnet asks for a phone number (a calculator or assessment), call within minutes, not days. Our guide to {L('/blog/speed-to-lead-response-time-follow-up-crm/', 'speed to lead')} explains why the first hour matters, and our post on {L('/blog/crm-for-small-business/', 'CRMs for small business')} covers tools that automate the sequence.</p>
<p>After two weeks, move people who didn’t book to your regular monthly email. Plenty of them will hire you in six months, when the season turns.</p>"""),

            ("Lead magnet email and text rules: CAN-SPAM, Gmail and Texas SB 140", f"""<p>We’re not lawyers, so take this as a list of what to check, not legal advice.</p>
<p><b>CAN-SPAM.</b> Every marketing email needs accurate sender info, an honest subject line, your physical postal address and a clear way to opt out. Opt-outs must be honored within 10 business days, and you can’t require anything beyond an email address, a reply or one web page visit to unsubscribe, per {SRC['canspam']}. The law covers business-to-business email too, and penalties run more than $50,000 per violating email.</p>
<p><b>Gmail’s sender rules.</b> If you send close to 5,000 or more messages a day to Gmail addresses, Google requires SPF and DKIM authentication, a DMARC record, one-click unsubscribe in marketing email, and a spam complaint rate below 0.1% that never reaches 0.3%, per {SRC['gmail']}. Most small lists are below the volume threshold, but authenticating your domain is worth doing anyway.</p>
<p><b>Texas SB 140 and texting.</b> SB 140 took effect September 1, 2025, and brought text messages under Texas’s telephone solicitation law (Business and Commerce Code Chapter 302). After a court settlement, {SRC['sos']} says a business sending texts with the consumer’s prior consent doesn’t need to file the state’s registration statement. Two caveats: {SRC['klg']} notes that position isn’t binding on courts, and {SRC['nlr']} points out that cold texting and purchased lists are still exposed. So texting people who downloaded your guide is only safe if they separately agreed to receive marketing texts from you. Our guide to {L('/blog/sms-marketing-small-business-texas-rules/', 'SMS marketing rules in Texas')} has the full setup.</p>
<!--fig:rules-->"""),

            ("What to track", f"""<p>Three numbers tell you whether a lead magnet is working: how many visitors to the landing page download it, how many downloaders book a conversation within 30 days, and what each booked conversation cost you.</p>
<!--fig:track-->
<p>If people land and don’t download, the offer or page is the problem. If they download and nobody books, the magnet is attracting the wrong people or the follow-up isn’t asking. Fix one at a time. Compare that last number with what a booked call from Google Ads or a referral costs you in Houston right now. And give it a full season before judging, because a hurricane checklist in May and a holiday party planner in October are both built to pay off later.</p>
<p>If you know your customers’ questions cold but don’t have time to build the guide, the landing page, the ads and the follow-up, <a href="/contact/">get in touch</a>. Tell us what you sell and who buys it, and a senior strategist will plan the lead magnet and the system around it.</p>"""),
        ],
        "faq": [
            ("What is an example of a lead magnet for a service business?",
             "A cost guide, a checklist or a short quiz tied to the service you sell. An HVAC company might offer a repair-or-replace worksheet, a pool builder a cost guide by pool size, and a plumber a freeze-prep checklist. The best examples answer a question customers ask right before they hire someone, so the people who download them are close to buying."),
            ("Do lead magnets work for local businesses?",
             "Yes, when they are specific and tied to a real buying decision. Local customers research expensive services for weeks before calling. A useful guide captures them during that research, and a short follow-up sequence keeps you in front of them until they are ready. Broad ebooks and generic newsletters tend to attract readers rather than buyers."),
            ("Should a lead magnet form ask for a phone number?",
             "Only when the magnet is close to a quote, such as a calculator or assessment, and you plan to call quickly. For guides and checklists, name and email are enough and usually bring more sign-ups. If you want to send marketing texts, add a separate unchecked consent box and keep a record, because texting rules are stricter than email rules."),
            ("Do I need permission to email people who download my lead magnet?",
             "Someone who requests your guide has given you a reason to email them, and CAN-SPAM does not require advance consent for commercial email. You still must use accurate sender information, include your postal address, offer a clear opt-out and honor it within 10 business days. Sending only what people signed up for also keeps spam complaints low."),
            ("How many follow-up emails should I send after a lead magnet download?",
             "Five or six emails over about two weeks is a good starting point: deliver the resource, share a common mistake, show a real example, answer objections, invite them to book, then ask whether they want to keep hearing from you. Stop the sequence as soon as someone replies or books, and move non-buyers to your regular monthly email."),
        ],
        "figures": {
            "specific": {
                "type": "compare",
                "title": "Broad freebie or specific lead magnet?",
                "left": {"title": "Broad freebie", "items": ["“Ultimate Home Guide” ebook", "40 pages nobody finishes", "Attracts casual readers", "No link to what you sell", "Forgotten in a week"]},
                "right": {"title": "Specific lead magnet", "items": ["“Repair or replace your AC?”", "Useful in five minutes", "Attracts people deciding now", "Ends at your service", "Remembered when it’s time"]},
                "alt": "Comparison of a broad ebook and a specific lead magnet for Houston and The Woodlands service businesses",
                "caption": "Fewer downloads on the right, and far more of them turn into jobs.",
            },
            "formats": {
                "type": "columns",
                "title": "How close each format sits to a sale",
                "sub": "Our rating of how near the buying decision each format usually lands",
                "labels": ["Cost guide", "Quiz or calculator", "Checklist", "Video walkthrough", "Ebook"],
                "values": [85, 80, 65, 60, 30],
                "highlight": [0, 1],
                "y_label": "Closeness to sale",
                "note": "Our rating, not a benchmark",
                "alt": "Column chart rating lead magnet formats by closeness to a sale for Houston and The Woodlands businesses",
                "caption": "Money and fit are the last questions before hiring. Formats that answer them pull the best leads.",
            },
            "build": {
                "type": "steps",
                "title": "Build a lead magnet in a week",
                "sub": "One owner, one week, no new software",
                "steps": [["Day 1: pick the question", "The one customers ask right before they hire you."], ["Day 2: outline it", "One to three pages, or five quiz questions."], ["Day 3: build it", "Google Doc or Canva, with your logo and phone number."], ["Day 4: landing page", "Headline, three bullets, a short form, a sample image."], ["Day 5: delivery and emails", "Instant email, plus the two-week sequence."], ["Day 6-7: track and launch", "Conversion set up, then put it on your site and GBP."]],
                "alt": "Six steps to create a lead magnet in a week for a Houston or The Woodlands small business",
                "caption": "Don’t polish past day three. A useful plain guide beats a pretty vague one.",
            },
            "geo": {
                "type": "map",
                "title": "Match the magnet to the map",
                "sub": "Hurricane checklist near the coast; pool guide in newer western suburbs",
                "highlight": ["Clear Lake", "League City", "Pearland", "Cypress", "Katy", "Fulshear"],
                "alt": "Map of Greater Houston showing where to promote different lead magnets, from Clear Lake to Katy, Cypress and Fulshear",
                "caption": "Location targeting is cheap. Use it so the right guide reaches the right neighborhoods.",
            },
            "sequence": {
                "type": "funnel",
                "title": "From download to booked visit",
                "stages": [["Downloaded the guide", "100"], ["Opened the follow-ups", "60"], ["Clicked or replied", "20"], ["Booked a conversation", "8"], ["Became a customer", "4"]],
                "note": "Illustrative example per 100 downloads",
                "alt": "Illustrative funnel of lead magnet follow-up results for a Houston or The Woodlands service business",
                "caption": "Illustrative example. Four customers from 100 downloads can be a great return on a two-page guide.",
            },
            "rules": {
                "type": "checklist",
                "title": "Lead magnet compliance check",
                "sub": "Email and texting basics for Texas businesses",
                "items": ["Postal address in every marketing email", "Working unsubscribe honored within 10 business days", "Subject lines match the content", "SPF, DKIM and DMARC set on your domain", "One-click unsubscribe for larger sends", "Separate, unchecked box for marketing texts", "Text consent records saved", "No purchased lists, by email or text"],
                "alt": "Checklist of CAN-SPAM, Gmail and Texas SB 140 rules for lead magnets at Houston and The Woodlands businesses",
                "caption": f"From {SRC['canspam']}, {SRC['gmail']} and {SRC['sos']}. Not legal advice.",
            },
            "track": {
                "type": "stats",
                "title": "Three numbers to watch",
                "stats": [["25%", "of landing page visitors download"], ["8%", "of downloaders book within 30 days"], ["$90", "cost per booked conversation"]],
                "note": "Illustrative example; set your own baseline",
                "alt": "Illustrative lead magnet tracking metrics for a Houston or The Woodlands small business",
                "caption": "Illustrative example. Compare cost per booked conversation with your other lead sources.",
            },
        },
    },
]
