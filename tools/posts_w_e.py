"""Batch 23 (module w_e): three broad strategy basics posts for small business owners. How to get repeat customers
(retention math first, then tactics by the customer timeline), how to find your target audience (a worksheet with a
filled-in sample built from free data) and how to do a competitor analysis in one hour (timed walkthrough with a
scoring grid).

Research, repeat customers post: Harvard Business Review, "The Value of Keeping the Right Customers" (2014: acquiring a
new customer is five to 25 times more expensive than retaining one; Frederick Reichheld of Bain & Company found a 5%
retention increase raises profits 25% to 95%); Bain & Company insight from 2006 repeating the 95% figure; CBS
MoneyWatch citing Reichheld's The Loyalty Effect (5 to 10 times, 25% to 100%); BrightLocal Local Consumer Review
Survey 2026 (1,002 US adults; 97% read reviews for local businesses; 78% asked to leave a review in the past year and
83% of those did; 74% only consider reviews from the last three months; 89% expect owners to respond; 50% put off by
templated replies); Google Business Profile help on creating a review link or QR code (Read Reviews > Get more
reviews; QR codes only from a computer browser); Google Maps user-contributed content policy (no incentives, no
discouraging negative reviews, no selective solicitation, no pressure on the premises); FTC August 2024 final rule on
fake reviews (bans incentives conditioned on sentiment, review suppression, fake and AI-generated reviews).

Research, target audience post: Google Business Profile performance help (metrics: interactions, searches, views,
directions, calls, website clicks, messages, bookings; Performance menu; verified profiles only; search data updated
at the start of each month and can take up to 5 days); Jon Loomer on where Meta's Audience Insights lives now
(Insights > Audience, Current audience and Potential audience tabs, age/gender/top cities, demographics need 100+
followers; updated March 2025); Data USA profiles built on Census ACS for The Woodlands (2024: population 121,002,
median age 40.6, median household income $140,701, 72.5% owner-occupied, median property value $511,700) and Conroe
(2024: population 102,360, median age 33.7, median household income $76,206, 54.5% owner-occupied); data.census.gov
and Census Business Builder as the primary Census tools (census.gov pages block automated fetching, so figures come
from Data USA). The pilates studio sample is labeled hypothetical with illustrative numbers.

Research, competitor analysis post: Google Business Profile help on local ranking (relevance, distance, prominence;
more reviews and positive ratings can help local ranking); Google's March 2023 Ads Transparency Center announcement
(search by advertiser, see ads shown in a region, last date an ad ran, format) and Ads policy help (search by
advertiser or website, filter by date and location); Meta Transparency Center on Ad Library tools (all active ads
across Meta technologies; social issue, electoral and political ads stored 7 years); Google Ads Keyword Planner help
(Discover new keywords > Start with a website; billing details needed for basic features); BrightLocal 2026 (recency
and response figures); PageSpeed Insights. Scores in the sample grid are illustrative.
"""

A = lambda url, name: f'<a href="{url}" target="_blank" rel="noopener">{name}</a>'  # noqa: E731

SRC = {
    # repeat customers
    "hbr": A("https://hbr.org/2014/10/the-value-of-keeping-the-right-customers", "Harvard Business Review"),
    "bain": A("https://www.bain.com/insights/retaining-customers-is-the-real-challenge/", "Bain & Company"),
    "cbs": A("https://www.cbsnews.com/news/making-existing-customers-more-profitable", "CBS MoneyWatch"),
    "bl": A("https://www.brightlocal.com/research/local-consumer-review-survey/", "BrightLocal’s 2026 Local Consumer Review Survey"),
    "qr": A("https://support.google.com/business/answer/16816815", "Google’s help page on review links"),
    "gpolicy": A("https://support.google.com/contributionpolicy/answer/7400114", "Google’s review policy"),
    "ftc": A("https://www.ftc.gov/news-events/news/press-releases/2024/08/federal-trade-commission-announces-final-rule-banning-fake-reviews-testimonials", "the FTC’s rule on fake reviews"),
    # target audience
    "gbpperf": A("https://support.google.com/business/answer/9918094?hl=en", "Google’s Business Profile performance help"),
    "loomer": A("https://www.jonloomer.com/yes-facebook-audience-insights-still-exists/", "Jon Loomer"),
    "dusaw": A("https://datausa.io/profile/geo/the-woodlands-tx", "Data USA’s profile of The Woodlands"),
    "dusac": A("https://datausa.io/profile/geo/conroe-tx", "Data USA’s profile of Conroe"),
    "census": A("https://data.census.gov/", "data.census.gov"),
    "cbb": A("https://www.census.gov/data/data-tools/cbb.html", "Census Business Builder"),
    # competitor analysis
    "rank": A("https://support.google.com/business/answer/7091", "Google’s own explanation of local ranking"),
    "atc": A("https://blog.google/technology/ads/announcing-the-launch-of-the-new-ads-transparency-center/", "Google’s Ads Transparency Center announcement"),
    "atchelp": A("https://support.google.com/adspolicy/answer/13733850", "Google’s Ads Transparency help page"),
    "metalib": A("https://transparency.meta.com/researchtools/ad-library-tools", "Meta’s Ad Library page"),
    "kp": A("https://support.google.com/google-ads/answer/7337243", "Google’s Keyword Planner help"),
    "psi": A("https://pagespeed.web.dev/", "PageSpeed Insights"),
}

L = lambda href, text: f'<a href="{href}">{text}</a>'  # noqa: E731

POSTS = [
    # ------------------------------------------------------------------ post 1: repeat customers
    {
        "slug": "how-to-get-repeat-customers",
        "title": "How to Get Repeat Customers: Customer Retention Strategies That Work",
        "seo_title": "How to Get Repeat Customers: Retention Strategies (2026)",
        "desc": "How to get repeat customers: the real math of retention, then what to do on the first visit, in the first week and over the first year, with scripts.",
        "category": "Strategy",
        "icons": ["Google Business Profile", "HubSpot", "Meta"],
        "art": "b5",
        "hero": "receipt",
        "hero_alt": "Illustration of a receipt for a guide on how to get repeat customers for small businesses in Houston and The Woodlands",
        "related": ["referral-program-service-business-houston", "email-marketing-basics", "complete-guide-google-reviews"],
        "sections": [
            (None, f"""<p>Five percent. That’s the improvement in customer retention that Frederick Reichheld of Bain & Company linked to a 25% to 95% jump in profits, a finding {SRC['hbr']} still points to. The same article says winning a new customer costs somewhere between five and 25 times as much as keeping one you already have.</p>
<p>To get repeat customers, make the first visit easy to remember, follow up within 48 hours, ask for a review and for permission to stay in touch during the first week, then remind people to come back on the schedule they naturally buy on. Track your repeat rate every month so you know whether any of it is working.</p>
<p>We’ll do the math first, because once you see the numbers for your own business, retention stops feeling like a nice extra. Then we’ll walk the customer timeline in order: the first visit, the first week and the first year.</p>"""),

            ("Why repeat customers are worth more than new ones", f"""<p>Retention just means the share of customers who come back. If 100 people bought from you last year and 60 of them bought again this year, your retention rate is 60%.</p>
<p>A word of honesty about the famous numbers. The 25% to 95% figure comes from Reichheld’s research decades ago, and Bain was already repeating it in 2006, per {SRC['bain']}. Other summaries of the retention research put it at 25% to 100%, per {SRC['cbs']}. It came from particular industries, so treat it as a direction rather than a forecast for your bakery or your plumbing company. The direction has held up, though, and the reason is simple arithmetic.</p>
<!--fig:math-->
<p>A returning customer costs you almost nothing to reach. You already have their name, they already know where you are and they already trust you enough to have paid once. A new customer has to be found, usually through ads, then convinced. That cost shows up whether you write a check to Google or spend your Saturday at a Market Street festival booth.</p>
<p>Now the part most owners haven’t worked out. Say you run a business where the average customer spends $500 a year. You win 100 new customers this year. How much will that group be worth over five years? It depends almost entirely on how many come back each year.</p>
<!--fig:curve-->
<p>At 50% retention, those 100 customers bring in about $97,000 over five years. At 80%, the same 100 customers bring in about $168,000. You didn’t win a single extra customer. You just lost fewer of them each year, and the difference compounds the way interest does in a savings account.</p>
<p>Think of your customer base as a bucket with a hole in it. Advertising pours water in the top. Retention is the size of the hole. Most small businesses we talk to in Houston and The Woodlands are pouring harder every year and never look at the hole.</p>"""),

            ("How do you calculate customer retention rate?", f"""<p>Pick a period that fits how often people buy from you. For a coffee shop that’s a month or a quarter. For a dentist, six months. For an HVAC company selling tune-ups, a year. Then use this formula:</p>
<p><strong>Retention rate = (customers at the end of the period − new customers gained during it) ÷ customers at the start × 100</strong></p>
<p>Worked example: a dog groomer in Spring starts the quarter with 200 active clients, gains 40 new ones and ends the quarter with 210. That’s (210 − 40) ÷ 200 = 85%. Fifteen percent of last quarter’s clients didn’t come back.</p>
<p>“Active” is the word that trips people up. Define it by your buying cycle: a client who hasn’t been in for twice your normal gap between visits is probably lapsed. For the groomer on a six-week cycle, that’s about three months.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Number to track</th><th>What it tells you</th><th>How to calculate</th><th>Example</th></tr></thead>
<tbody>
<tr><td>Retention rate</td><td>How many customers you keep</td><td>(End − new) ÷ start</td><td>(210 − 40) ÷ 200 = 85%</td></tr>
<tr><td>Repeat purchase rate</td><td>How many customers ever buy twice</td><td>Customers with 2+ purchases ÷ all customers</td><td>310 ÷ 900 = 34%</td></tr>
<tr><td>Time between purchases</td><td>When to send the reminder</td><td>Average days between a customer’s visits</td><td>44 days</td></tr>
<tr><td>Lapsed customers</td><td>Who to win back</td><td>No purchase in 2× the normal gap</td><td>62 clients past 90 days</td></tr>
<tr><td>Revenue from repeat customers</td><td>How much of the business depends on them</td><td>Repeat revenue ÷ total revenue</td><td>$41K ÷ $70K = 59%</td></tr>
</tbody></table></div>
<p>The examples above are illustrative. Your own numbers live in whatever runs your register or calendar: Square, Clover, Toast, a booking app, QuickBooks’ customer list or, honestly, a spreadsheet. If you can’t pull a customer list with purchase dates, fixing that is step one. Everything else in this guide depends on knowing who your customers are.</p>"""),

            ("The first visit: give people something to remember", f"""<p>Most first-time customers don’t decide to leave. They just forget you. They had a fine experience, nothing stood out, and three months later they search Google again and pick whoever ranks first. So the first visit has two jobs: be memorable, and get permission to stay in touch.</p>
<!--fig:firstvisit-->
<p>Being memorable doesn’t mean a gimmick. A mechanic in Tomball who walks a customer out to the car and points at the brake pads that’ll need replacing in 8,000 miles is memorable. So is an AC tech in Katy who writes the service date on a sticker on the unit with the company’s phone number. So is a coffee shop in Old Town Spring where the barista remembers your order on the second visit. Each one gives the customer a reason to think of you first next time.</p>
<p>Getting contact information is easier than owners expect, as long as there’s a reason the customer cares about. “Want me to text you the receipt?” works. “Can I email you the care instructions?” works. “Want me to send a reminder before your next cleaning is due?” works best of all. What doesn’t work is a clipboard asking people to “join our newsletter.”</p>
<p>Two rules about that information. Ask clearly for permission to send marketing messages, separately from the receipt, and keep a record of it. Texas tightened the rules around marketing texts in 2025, and our post on {L('/blog/sms-marketing-small-business-texas-rules/', 'SMS marketing rules for Texas businesses')} explains what changed. And put the information somewhere you’ll use it, not in a notebook behind the counter.</p>
<p>If your business runs on appointments, the single strongest retention move is booking the next visit before the customer leaves. Salons, dentists, chiropractors, groomers and lawn crews all do some version of it. A script that works:</p>
<p><em>“You’ll want to come back in about six weeks. Want me to put you down for Tuesday the 9th at 10? I’ll text you two days before, and you can move it anytime.”</em></p>
<p>That last sentence matters. People say yes to a booking they can easily change.</p>"""),

            ("The first week: the window most businesses waste", f"""<p>The days right after a purchase are when a customer is most likely to talk about you, review you and buy again. Most businesses send nothing at all. This is the sequence we’d set up for almost any local business.</p>
<!--fig:timeline-->
<p><strong>Within 48 hours, say thank you.</strong> A short text or email from a real person, signed with a name. For example: <em>“Hi Maria, it’s Josh from [your business]. Thanks for coming in Saturday. If anything about the install isn’t right, reply here and I’ll handle it myself.”</em> No coupon, no pitch. You’re checking that they’re happy and giving them a way to tell you before they tell Google.</p>
<p><strong>Around day three to five, ask for a review.</strong> People are far more willing than owners think. {SRC['bl']} found 78% of consumers were asked for a review in the past year, and 83% of those went on to leave one. Recency matters to the next customer too: 74% only consider reviews written in the last three months. A steady trickle of reviews from repeat and new customers beats a burst every two years.</p>
<p>Make it one tap. In your Business Profile, select Read Reviews, then Get more reviews, and copy the link, per {SRC['qr']}. You can also save a QR code for the counter, though Google says QR codes can only be generated from a computer browser for now.</p>
<p>Two lines you can’t cross. Google’s policy bans offering discounts, free services or anything else in exchange for a review, and it bans selectively asking only happy customers, per {SRC['gpolicy']}. The FTC’s 2024 rule separately bans incentives tied to a positive or negative review, plus fake reviews and threats used to suppress bad ones, per {SRC['ftc']}. Ask everyone, the same way. Our {L('/blog/complete-guide-google-reviews/', 'complete guide to Google reviews')} covers timing and replies, and the {L('/blog/fake-reviews-rule-local-businesses/', 'fake reviews rule explainer')} covers the legal side.</p>
<p><strong>Reply to every review.</strong> {SRC['bl']} found 89% of consumers expect owners to respond, and half are put off by templated replies. A reply that mentions the job (“glad the new water heater is keeping up with the kids’ showers”) reads as a person. “Thank you for your kind words!” pasted fifty times reads as nobody.</p>
<!--fig:week-->
<p>The funnel above is an illustrative example, but the shape is typical. Most of the drop happens between “bought once” and “heard from us again.” That gap is entirely in your control.</p>"""),

            ("The first year: stay useful between purchases", f"""<p>After the first week, the job changes. Now you’re trying to be the obvious choice the next time the need comes up. The trick is matching your follow-up to the customer’s natural buying cycle, not to your own sales calendar.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Business</th><th>Natural cycle</th><th>When to remind</th><th>Houston-area hook</th></tr></thead>
<tbody>
<tr><td>HVAC maintenance</td><td>Twice a year</td><td>March and October</td><td>Before the first 95-degree week and before the first freeze</td></tr>
<tr><td>Dental cleaning</td><td>6 months</td><td>2 weeks before due</td><td>Year-end appointments for patients who’ve met their deductible</td></tr>
<tr><td>Hair salon</td><td>5 to 8 weeks</td><td>A few days before due</td><td>Prom, homecoming and holiday party season</td></tr>
<tr><td>Pest control</td><td>Quarterly</td><td>1 week before service</td><td>Mosquito season after spring rains</td></tr>
<tr><td>Restaurant</td><td>Varies, often 2 to 6 weeks</td><td>After 2× the usual gap</td><td>Patio weather in fall, rodeo season, game days</td></tr>
<tr><td>Auto repair</td><td>3 to 6 months</td><td>By mileage or date</td><td>Battery checks before summer heat</td></tr>
</tbody></table></div>
<p>Use these as starting points. Your own “time between purchases” number from the table earlier is better than any guess we can make.</p>
<p><strong>Send something worth opening.</strong> A monthly email is plenty for most businesses. Mix one useful thing (a tip, a seasonal checklist, a new menu item) with one reason to come back. Our {L('/blog/email-marketing-basics/', 'email marketing basics')} post covers list building and what to send. If you’re a home services company in The Woodlands, a short note in April about getting the AC checked before Memorial Day will outperform a generic “Spring Savings!” blast every time, because it’s about their house and their summer.</p>
<p><strong>Give regulars a reason to feel like regulars.</strong> Loyalty programs can work, but the best ones are about recognition more than discounts. A punch card that gives away every tenth coffee trains people to expect a discount. Remembering someone’s name, letting regulars book first for the holiday schedule or inviting your best 50 customers to a tasting night trains them to feel like insiders.</p>
<!--fig:loyalty-->
<p><strong>Turn happy customers into referrals.</strong> A repeat customer is your best salesperson, and most will refer if you make it easy and say thank you properly. Our {L('/blog/referral-program-service-business-houston/', 'referral program guide for service businesses')} walks through rewards, scripts and tracking.</p>
<p><strong>Show up where they already scroll.</strong> Meta lets you upload a customer list (with proper consent) and show ads only to those people, which is a cheap way to stay visible to past customers between visits. A Sugar Land restaurant announcing its new fall menu to past guests will usually spend far less per visit than one chasing strangers. Our {L('/services/paid-social-advertising/', 'paid social team')} sets this up as a standard part of most accounts.</p>
<p><strong>Win back the lapsed ones.</strong> When someone passes twice their normal gap, send one personal message. <em>“Hi Dave, we haven’t seen your truck in a while. Everything running OK? If you went somewhere else, no hard feelings, but I’d love to know why.”</em> Some will come back. The ones who answer the second question will tell you more about your business than any survey.</p>"""),

            ("Why do customers stop coming back?", f"""<p>In our experience, most lost customers fall into four groups, and only one of them is about price.</p>
<p><strong>They forgot.</strong> The biggest group by far. They liked you fine, but nothing reminded them, and when the need came back they searched again. The fixes are everything in the first-year section.</p>
<p><strong>Something went wrong and nobody fixed it.</strong> A late technician, a cold entrée, a bill higher than the quote. A problem handled quickly often earns more loyalty than a job that went perfectly. A problem ignored ends the relationship. The 48-hour thank-you text is your early warning system.</p>
<p><strong>You got slow.</strong> Missed calls and slow replies push regulars away just like they push new leads away. If your phones go unanswered during the lunch rush or the July AC crunch, our post on {L('/blog/speed-to-lead-response-time-follow-up-crm/', 'speed to lead and follow-up')} covers fixes that don’t require hiring.</p>
<p><strong>Someone more convenient showed up.</strong> Houston keeps growing, and new shopping centers keep opening along the Grand Parkway and 249. If a competitor opens five minutes closer, you won’t keep everyone. You will keep the people who feel known by you.</p>"""),

            ("Start this week", f"""<p>Don’t try to do all of this at once. Pick one move from each stage and run it for 90 days:</p>
<ul>
<li><strong>First visit:</strong> collect contact info and marketing permission at checkout, with a reason the customer cares about.</li>
<li><strong>First week:</strong> a personal thank-you within 48 hours and a review link a few days later, sent to everyone.</li>
<li><strong>First year:</strong> one reminder timed to your customers’ real buying cycle.</li>
</ul>
<p>Measure your retention rate before you start and again after 90 days. If you’re in The Woodlands, Houston or anywhere around them and want a senior strategist to build the retention side of your marketing around your actual customer data, <a href="/contact/">get in touch</a>.</p>"""),
        ],
        "faq": [
            ("What is a good customer retention rate for a small business?",
             "There’s no single good number, because it depends on how often people need what you sell. A dental office or pest control company with recurring service should keep well over half its customers year to year, while a wedding photographer may rarely see the same client twice. The most useful comparison is your own rate over time. Measure it now, make one change, and measure again in 90 days."),
            ("How do you get customers to come back without giving discounts?",
             "Give them a reason and a reminder. Book the next appointment before they leave, send a thank-you message within two days, and send a reminder timed to when they’ll naturally need you again. Recognition works better than discounts for regulars: remember names, give early access to busy-season booking, or invite your best customers to something small. Discounts train people to wait for the next discount."),
            ("Is it OK to offer a discount in exchange for a Google review?",
             "No. Google’s review policy bans offering discounts, free goods or services, or any other incentive in exchange for a review, and those reviews can be removed. The FTC’s 2024 rule also bans incentives tied to a review expressing a particular sentiment. You can and should ask every customer for an honest review, the same way, with a direct link. Just don’t attach a reward to it."),
            ("How often should a small business contact past customers?",
             "For most local businesses, one useful email a month plus a reminder timed to each customer’s buying cycle is plenty. Texts should be rarer and more personal, like appointment reminders or a thank-you after a job. If people unsubscribe faster than they open, you’re sending too often or sending things that aren’t about them. Watch your unsubscribe rate after every send."),
            ("Do loyalty programs work for small businesses?",
             "They can, if they reward the behavior you want and make regulars feel recognized. Simple programs often work better than complicated points systems, because customers actually remember them. The weak spot is programs that only give discounts, which mostly reward people who would have come back anyway. Track whether members visit more often than non-members before you decide the program is worth its cost."),
        ],
        "figures": {
            "math": {
                "type": "stats",
                "title": "The retention math in four numbers",
                "stats": [["5-25x", "what a new customer can cost compared with keeping one"], ["25-95%", "profit gain tied to 5% better retention"], ["83%", "of people asked for a review left one"], ["74%", "only weigh reviews from the last three months"]],
                "note": "Sources: Harvard Business Review citing Bain research; BrightLocal 2026",
                "alt": "Customer retention statistics for small businesses in Houston and The Woodlands: acquisition cost, profit impact and review behavior",
                "caption": f"The first two figures are old and industry-specific, per {SRC['hbr']}. The review figures are from 2026.",
            },
            "curve": {
                "type": "bars",
                "title": "What 100 new customers are worth over 5 years",
                "sub": "Same 100 customers, $500 a year each, different retention rates",
                "items": [["50% come back each year", 96875, "$97K"], ["60% come back each year", 115280, "$115K"], ["70% come back each year", 138655, "$139K"], ["80% come back each year", 168080, "$168K"]],
                "highlight": [3],
                "note": "Illustrative example",
                "alt": "Bar chart of five-year customer value at different retention rates for a small business in Houston or The Woodlands",
                "caption": "No extra marketing spend between the top bar and the bottom one. Just fewer customers lost each year.",
            },
            "firstvisit": {
                "type": "checklist",
                "title": "Before a first-time customer leaves",
                "sub": "What a good first visit covers",
                "items": ["Their name, used at least once", "Phone or email, with a reason they care about", "Separate, recorded permission for marketing messages", "One specific thing they’ll remember you for", "What happens next, or when to come back", "Next appointment booked, if you work by appointment", "A clear way to reach a real person if something’s wrong"],
                "alt": "Checklist of first-visit steps that help small businesses in Houston and The Woodlands get repeat customers",
                "caption": "Most of this takes under a minute at checkout.",
            },
            "timeline": {
                "type": "steps",
                "title": "The customer timeline we’d set up",
                "sub": "From first purchase to regular",
                "steps": [["First visit", "Contact info, permission, next visit booked."], ["Within 48 hours", "Personal thank-you text or email. No pitch."], ["Days 3 to 5", "Review request with a one-tap link, sent to everyone."], ["First month", "Welcome email with one useful tip."], ["Each cycle", "Reminder timed to when they’ll need you again."], ["2× the usual gap", "One personal win-back message."]],
                "alt": "Six-step customer retention timeline for small businesses in Houston and The Woodlands from first visit to win-back",
                "caption": "Set it up once in your booking or email software and it runs every week.",
            },
            "week": {
                "type": "funnel",
                "title": "Where first-time customers drop off",
                "stages": [["First purchase", "100"], ["Contact info captured", "70"], ["Heard from you again", "45"], ["Second purchase", "30"], ["Third purchase", "21"]],
                "note": "Illustrative example",
                "alt": "Funnel showing how first-time customers drop off before a second purchase at a small business in Houston or The Woodlands",
                "caption": "The biggest leak is before the second purchase, where most businesses go silent.",
            },
            "loyalty": {
                "type": "compare",
                "title": "Two kinds of loyalty program",
                "left": {"title": "Discount-driven", "items": ["Every 10th visit free", "Same reward for everyone", "Trains people to wait for deals", "Rewards people who’d return anyway", "Easy to copy down the street"]},
                "right": {"title": "Recognition-driven", "items": ["Regulars book busy dates first", "Owner knows their name and order", "Small surprise on a milestone visit", "Invites to tastings or open houses", "Hard for a chain to copy"]},
                "alt": "Comparison of discount and recognition loyalty programs for small businesses in Houston and The Woodlands",
                "caption": "Both can work. The right-hand side protects your margins.",
            },
        },
    },

    # ------------------------------------------------------------------ post 2: target audience
    {
        "slug": "how-to-find-your-target-audience",
        "title": "How to Find Your Target Audience (With a Free Worksheet)",
        "seo_title": "How to Find Your Target Audience (Free Worksheet, 2026)",
        "desc": "How to find your target audience with free data: a five-part worksheet using your customer list, Google Business Profile, Meta insights and Census numbers.",
        "category": "Strategy",
        "icons": ["Google Business Profile", "Meta", "Google Analytics"],
        "art": "b4",
        "hero": "pins",
        "hero_alt": "Illustration of map pins for a guide on how to find your target audience for small businesses in Houston and The Woodlands",
        "related": ["houston-growth-corridors-new-customers-2027", "hispanic-marketing-houston-spanish-ads-seo", "facebook-instagram-ads-local-businesses"],
        "sections": [
            (None, f"""<p>Who bought from you last month? Not who you picture when you write an ad. The actual people, with names and addresses, who handed you money.</p>
<p>To find your target audience, start with the customers you already have. List your best 20, check what people search to find you in Google Business Profile, look at who follows you in Meta’s audience insights, then compare all of it with Census data for your area. Finish by writing one sentence: who buys, why, and where they are.</p>
<p>This post is a worksheet. There are five exercises, and together they take about 90 minutes. After each one we fill in a sample so you can see what a good answer looks like.</p>
<!--fig:overview-->
<p>The sample business is made up: a small pilates studio off Research Forest Drive in The Woodlands. Its numbers are illustrative. Yours will be different, which is the whole point.</p>"""),

            ("What is a target audience, in plain English?", f"""<p>Your target audience is the specific group of people most likely to buy from you, described well enough that you could find them. “Everyone who wants to get in shape” is a wish. “Women 35 to 55 within ten minutes of Hughes Landing who had a back or knee injury and want low-impact exercise” is an audience.</p>
<p>Think of it like fishing. You can be a good angler with great gear, but if you’re casting for redfish in Lake Conroe you’ll go home empty. Knowing your audience tells you which water to fish in and which bait to use. In marketing terms, that’s where you advertise and what your ads say.</p>
<p>You’ll hear three kinds of description:</p>
<ul>
<li><strong>Demographics:</strong> facts you could find on a form. Age, income, homeowner or renter, family size, language.</li>
<li><strong>Geography:</strong> where they live, work or drive. In Greater Houston this matters more than in most places, because nobody crosses I-45 at 5 p.m. for a haircut.</li>
<li><strong>Behavior and motivation:</strong> what they’re trying to get done, what triggered the purchase, what they worry about. Marketers call these psychographics. You can just call them reasons.</li>
</ul>
<p>Demographics tell you where to point the ads. Reasons tell you what to say. You need both, and most small businesses only have a vague sense of either.</p>"""),

            ("Exercise 1: Write down your best 20 customers", f"""<p><strong>Time:</strong> 25 minutes. <strong>Source:</strong> your point-of-sale, booking software, invoices or QuickBooks.</p>
<p>Pull your customer list and pick the 20 you’d clone if you could. Not just the biggest spenders. The ones who pay on time, come back, refer friends and don’t make your staff miserable. For each one, write down:</p>
<ul>
<li>Neighborhood or ZIP code</li>
<li>What they bought first, and what they buy now</li>
<li>How they found you (ask them if you don’t know)</li>
<li>Roughly how old they are, and their life stage (new parents, empty nesters, retirees, young professionals)</li>
<li>Why they chose you over the alternatives, in their words if possible</li>
</ul>
<p>That last column is the one people skip, and it’s the most valuable. If you don’t know, text five of them and ask: “Quick question, what made you pick us when you started?” People answer this. Their wording often becomes your best ad headline.</p>
<p><strong>Sample answer (pilates studio):</strong> 14 of the 20 live in The Woodlands, mostly Sterling Ridge, Alden Bridge and Creekside Park, with three in Spring and three in Shenandoah. Most are women in their 40s and 50s. Eleven started after physical therapy or an injury. Nine found the studio on Google Maps, six through a friend. The most common reason in their own words: “the instructors actually watched my form.”</p>
<!--fig:map-->
<p>Plot your 20 on a map, even roughly. Patterns show up immediately. In the sample, almost nobody comes from south of the Grand Parkway or west of Kuykendahl, which tells the studio exactly how wide its ad radius should be.</p>"""),

            ("Exercise 2: Read what Google already knows about your customers", f"""<p><strong>Time:</strong> 15 minutes. <strong>Source:</strong> your Google Business Profile.</p>
<p>Google records how people find and interact with your profile, and it shows you for free. Search for your business name on Google while signed in, then click Performance and pick a date range, per {SRC['gbpperf']}. You’ll see calls, direction requests, website clicks, messages and bookings where they apply, plus the search terms people used to find you. The profile has to be verified, and the search term data updates at the start of each month and can take up to five days to appear.</p>
<p>Look at the search terms first. They split into two kinds:</p>
<ul>
<li><strong>Branded searches:</strong> people typing your name. They already know you. These come from referrals, signs and past customers.</li>
<li><strong>Discovery searches:</strong> people typing what you sell, like “pilates near me” or “reformer classes the woodlands.” These are strangers choosing between you and competitors.</li>
</ul>
<!--fig:terms-->
<p><strong>Sample answer:</strong> about 40% branded, 60% discovery. The discovery terms are revealing. “Pilates for back pain” and “beginner pilates” show up as often as “reformer pilates,” which matches what the customer list said about injuries. The audience isn’t fitness enthusiasts. It’s people who were told by a doctor or physical therapist to strengthen their core and are a little nervous about it.</p>
<p>Write down your top ten terms and mark each one branded or discovery. Then look at calls versus website clicks. A business that gets mostly calls has an audience that wants to talk to someone before buying. A business that gets mostly website clicks has one that wants to read first. That changes what your ads should ask people to do. If your profile is thin, our post on why your {L('/blog/google-business-profile-number-one-asset/', 'Google Business Profile is your number one asset')} is a good place to start.</p>"""),

            ("Exercise 3: Check who follows you on Facebook and Instagram", f"""<p><strong>Time:</strong> 15 minutes. <strong>Source:</strong> Meta Business Suite.</p>
<p>Meta folded its old Audience Insights tool into its business tools, and the data is still there. In Meta Business Suite or Business Manager, open Insights and go to the Audience section, per {SRC['loomer']}. There are two tabs worth your time.</p>
<p><strong>Current audience</strong> shows the age, gender and top cities of the people who follow your Facebook Page and Instagram account. Meta only shows these breakdowns once a Page has at least 100 followers.</p>
<p><strong>Potential audience</strong> lets you set a location, age range and interests and see roughly how many people on Facebook and Instagram match. It’s handy for sanity checks. If your audience estimate for a 5-mile radius around Magnolia with your interests comes out tiny, your ads will run out of new people fast.</p>
<!--fig:ages-->
<p>A warning: followers aren’t buyers. Plenty of followers are friends, family, other business owners and people who liked one funny post. Use this data to confirm or question what Exercise 1 told you, not to replace it.</p>
<p><strong>Sample answer:</strong> followers skew 35 to 54 and overwhelmingly women, which matches the customer list. The surprise is a cluster of followers aged 25 to 34 who engage with posts but rarely book. That could be a separate audience worth testing with an intro offer, or it could be instructors from other studios. Worth one experiment, not a strategy.</p>"""),

            ("Exercise 4: Check the neighborhood, not your hunch", f"""<p><strong>Time:</strong> 20 minutes. <strong>Source:</strong> U.S. Census data.</p>
<p>The Census Bureau’s American Community Survey (ACS) publishes income, age, housing, language and commuting data down to the neighborhood. You can search it at {SRC['census']}, and {SRC['cbb']} packages it for business owners with maps and industry data. If those feel heavy, Data USA presents the same Census figures in a friendlier way, city by city.</p>
<p>Take two places twenty minutes apart on I-45. According to {SRC['dusaw']}, The Woodlands had a median household income of $140,701 in 2024, a median age of 40.6 and 72.5% of housing units occupied by their owners. According to {SRC['dusac']}, Conroe had a median household income of $76,206, a median age of 33.7 and 54.5% owner-occupied.</p>
<!--fig:census-->
<p>Same county, same highway, very different customers. A roofing company running identical ads in both places is talking to a lot more renters in Conroe, who don’t buy roofs. A kids’ activity center will find more young families per square mile in Conroe. A boutique selling $200 candles probably belongs closer to Market Street. None of this tells you who your customers are, but it tells you whether the people you think you serve actually live where you’re advertising.</p>
<p>Also look at language. Many households across Greater Houston speak Spanish at home, and an audience you’ve been missing might simply be one you’ve never addressed in its own language. Our guide to {L('/blog/hispanic-marketing-houston-spanish-ads-seo/', 'Spanish-language ads and SEO in Houston')} covers how to do that well. And if you’re wondering where the next wave of customers will come from, our post on {L('/blog/houston-growth-corridors-new-customers-2027/', 'Houston’s growth corridors')} looks at where new rooftops are going up.</p>
<p><strong>Sample answer:</strong> the studio’s core neighborhoods skew older and own their homes, which fits a client base in their 40s and 50s who can afford premium class packs. Shenandoah and parts of Spring look similar. Conroe’s younger profile suggests the 25-to-34 group from Exercise 3 may be worth a separate, lower-priced intro offer rather than ignoring.</p>"""),

            ("Exercise 5: Write your audience statement", f"""<p><strong>Time:</strong> 15 minutes. Fill in the blanks:</p>
<p><em>We help [who] in [where] who [the trigger or problem]. They choose us because [the reason in their words]. They usually find us through [channel].</em></p>
<p><strong>Sample answer:</strong> “We help women 40 to 60 in The Woodlands, Spring and Shenandoah who’ve been told to strengthen their core after an injury or back pain. They choose us because our instructors watch their form closely in small classes. They usually find us on Google Maps or through a friend.”</p>
<p>That sentence is now a test you can run every piece of marketing through. An ad featuring a 25-year-old doing a handstand fails it. A Google Ads keyword like “pilates for back pain the woodlands” passes it. A sponsorship of a Creekside Park 5K might pass. A Galleria billboard doesn’t.</p>
<!--fig:statement-->
<!--fig:check-->
<p>The whole worksheet fits on one page, with the sample filled in. Copy the first three columns into a doc and fill in the last one with your own answers.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Exercise</th><th>Where to look</th><th>What to write down</th><th>Sample answer</th></tr></thead>
<tbody>
<tr><td>1. Best 20 customers</td><td>POS, booking app, invoices</td><td>Neighborhood, first purchase, how they found you, life stage, why they chose you</td><td>Mostly women 40s-50s in The Woodlands; 11 of 20 started after an injury</td></tr>
<tr><td>2. Google searches</td><td>Business Profile &gt; Performance</td><td>Top 10 search terms, branded vs. discovery, calls vs. clicks</td><td>60% discovery; “pilates for back pain” near the top</td></tr>
<tr><td>3. Social followers</td><td>Meta Business Suite &gt; Insights &gt; Audience</td><td>Age, gender, top cities; anything surprising</td><td>Matches customer list; extra 25-34 group that rarely books</td></tr>
<tr><td>4. Census check</td><td>data.census.gov, Census Business Builder, Data USA</td><td>Income, age, owners vs. renters, language for your area</td><td>Core area older and owner-occupied; Conroe younger</td></tr>
<tr><td>5. Audience statement</td><td>Your answers above</td><td>Who, where, trigger, reason, channel</td><td>Women 40-60, post-injury, found on Google Maps or by referral</td></tr>
</tbody></table></div>"""),

            ("How do you use your target audience once you know it?", f"""<p>A target audience is only useful if it changes what you do on Monday. Four places it should show up right away:</p>
<p><strong>Ad targeting.</strong> On Meta, set your location radius to where your best 20 actually live, not a round 25 miles. Set age ranges to match. Our guide to {L('/blog/facebook-instagram-ads-local-businesses/', 'Facebook and Instagram ads for local businesses')} goes through setup. For very tight areas, like the blocks around a new store in Katy or a trade show at the George R. Brown, {L('/blog/geo-fencing-ads-target-customers-nearby/', 'geo-fencing')} is an option.</p>
<p><strong>Keywords.</strong> On Google, the discovery terms from Exercise 2 are your starting keyword list. Add the location names your customers use, like “Spring” or “Creekside,” not the ones you’d use.</p>
<p><strong>Words and photos.</strong> Use the reasons from Exercise 1 in your headlines, and show people who look like your actual customers in your photos. If your clients are in their 50s and every photo on your site is a 23-year-old model, visitors notice. Our post on {L('/blog/brand-voice-sound-like-you/', 'finding your brand voice')} helps with the wording.</p>
<p><strong>What you say no to.</strong> The statement also tells you which opportunities to skip. Not every sponsorship, directory listing or influencer pitch reaches your people. Now you have a quick way to check.</p>
<p>Redo this worksheet once a year, or sooner if something big changes, like a new location or a new service line. If you’d rather have a senior strategist turn your worksheet into an ad plan for The Woodlands, Houston or wherever your customers are, our {L('/services/paid-social-advertising/', 'paid social')} and search teams do exactly that. Tell us about your business and <a href="/contact/">get in touch</a>.</p>"""),
        ],
        "faq": [
            ("What are some examples of a target audience?",
             "A good example is specific enough to find: homeowners in Kingwood with houses over 15 years old who are planning a kitchen remodel; parents of kids 6 to 12 in Cypress looking for after-school activities; small business owners in The Woodlands who need monthly bookkeeping. Each names who they are, where they are and what they need. Broad descriptions like “adults 25 to 65” are too wide to help you write an ad."),
            ("What is the difference between a target market and a target audience?",
             "People often use them interchangeably. When they’re separated, a target market is the broad group a business serves, such as homeowners in north Houston. A target audience is the narrower group a specific campaign or message is aimed at, such as homeowners in Spring whose AC units are more than ten years old. Your market sets the boundaries and your audiences fill them in."),
            ("How do I find my target audience on Instagram?",
             "Open Meta Business Suite, go to Insights, then the Audience section. The current audience tab shows the age, gender and top cities of your followers once you have at least 100. Then compare that with who actually buys from you, because followers and customers aren’t always the same people. Look at which posts get saves and direct messages, not just likes, since those usually come from serious buyers."),
            ("Can a small business have more than one target audience?",
             "Yes, and most do. A dental practice might serve families with kids and older adults needing implants, and each group needs different ads and different landing pages. The mistake is trying to speak to all of them in one message. Start with your most profitable audience, get that working, then add a second one with its own campaign rather than blending them together."),
            ("How often should you update your target audience?",
             "Look at it once a year, and again whenever something big changes, like opening a new location, adding a service, raising prices or seeing ad results drop for no clear reason. Neighborhoods change quickly in fast-growing areas around Houston, so an audience description from three years ago may describe people who have since moved. Pulling a fresh list of your best 20 customers is usually enough to spot a shift."),
        ],
        "figures": {
            "overview": {
                "type": "steps",
                "title": "The target audience worksheet",
                "sub": "Five exercises, about 90 minutes, all free",
                "steps": [["Best 20 customers", "Who they are, where they live, why they chose you."], ["Google searches", "What people type to find you."], ["Social followers", "Age, gender and cities from Meta insights."], ["Census check", "Income, age and housing where you advertise."], ["Audience statement", "One sentence that every ad has to pass."]],
                "alt": "Five-step worksheet for finding your target audience, with examples from The Woodlands and Houston",
                "caption": "Do them in order. Each one checks the one before it.",
            },
            "map": {
                "type": "map",
                "title": "Where the sample studio’s best 20 live",
                "sub": "Hypothetical pilates studio off Research Forest Drive",
                "highlight": ["The Woodlands", "Shenandoah", "Spring"],
                "note": "Illustrative example",
                "alt": "Map of The Woodlands, Shenandoah and Spring showing where a sample business’s best customers live in north Houston",
                "caption": "Three neighborhoods hold almost everyone. That’s the ad radius.",
            },
            "terms": {
                "type": "bars",
                "title": "Sample Business Profile search terms",
                "sub": "Monthly searches that showed the profile, hypothetical studio",
                "items": [["[studio name] (branded)", 190, "190"], ["pilates near me", 120, "120"], ["pilates for back pain", 70, "70"], ["reformer pilates the woodlands", 65, "65"], ["beginner pilates classes", 50, "50"], ["low impact workout spring tx", 25, "25"]],
                "highlight": [2],
                "note": "Illustrative example",
                "alt": "Bar chart of sample Google Business Profile search terms for a small business in The Woodlands, TX",
                "caption": "The highlighted term matches what customers said in Exercise 1. That’s a signal worth building ads around.",
            },
            "ages": {
                "type": "columns",
                "title": "Sample follower ages from Meta insights",
                "sub": "Share of followers by age group, hypothetical studio",
                "labels": ["18-24", "25-34", "35-44", "45-54", "55-64", "65+"],
                "values": [4, 18, 31, 29, 13, 5],
                "highlight": [2, 3],
                "y_label": "% of followers",
                "note": "Illustrative example",
                "alt": "Column chart of sample Facebook and Instagram follower ages for a small business in The Woodlands and Houston",
                "caption": "Confirm what your customer list says. Don’t let follower data overrule it.",
            },
            "census": {
                "type": "stats",
                "title": "Two places 20 minutes apart on I-45",
                "stats": [["$140.7K", "median household income, The Woodlands"], ["$76.2K", "median household income, Conroe"], ["72.5%", "owner-occupied homes, The Woodlands"], ["54.5%", "owner-occupied homes, Conroe"]],
                "note": "Source: Data USA profiles of 2024 Census ACS figures",
                "alt": "Census income and homeownership figures for The Woodlands and Conroe, Texas, used to find a target audience",
                "caption": f"Figures from {SRC['dusaw']} and {SRC['dusac']}.",
            },
            "statement": {
                "type": "compare",
                "title": "Vague audience vs. useful audience",
                "left": {"title": "Vague", "items": ["Everyone who wants to get fit", "Adults 25 to 65", "Greater Houston", "People who like quality", "Found us somehow"]},
                "right": {"title": "Useful", "items": ["Told to strengthen their core", "Women 40 to 60", "The Woodlands, Spring, Shenandoah", "Want instructors who watch form", "Google Maps and referrals"]},
                "alt": "Comparison of a vague and a useful target audience description for a small business in The Woodlands, Houston",
                "caption": "Every line on the right tells you something to do. The left tells you nothing.",
            },
            "check": {
                "type": "checklist",
                "title": "Is your audience statement good enough?",
                "sub": "It should pass every one",
                "items": ["Names an age range or life stage", "Names real neighborhoods or towns", "Says what triggers the purchase", "Uses a reason customers actually gave", "Names where they find you", "Could rule out at least one ad idea", "Fits on one line"],
                "alt": "Checklist for testing a target audience statement for small businesses in Houston and The Woodlands",
                "caption": "If it can’t rule anything out, it’s still too broad.",
            },
        },
    },

    # ------------------------------------------------------------------ post 3: competitor analysis
    {
        "slug": "how-to-do-a-competitor-analysis",
        "title": "How to Do a Competitor Analysis for Your Small Business in One Hour",
        "seo_title": "How to Do a Competitor Analysis in One Hour (Free Tools)",
        "desc": "A 60-minute competitor analysis for small businesses using free tools: Google, Maps, the Ads Transparency Center and Meta Ad Library, plus a scoring grid.",
        "category": "Strategy",
        "icons": ["Google", "Google Ads", "Meta"],
        "art": "b3",
        "hero": "search",
        "hero_alt": "Illustration of a search bar for a guide on how to do a competitor analysis for small businesses in Houston and The Woodlands",
        "related": ["standing-out-houston-competitive-market", "rank-in-google-map-pack-houston", "what-makes-a-homepage-convert"],
        "sections": [
            (None, f"""<p>Our verdict, up front: you don’t need a paid tool or a consultant to understand your local competition. You need one focused hour, a browser, a spreadsheet and a timer.</p>
<p>To do a competitor analysis, list the businesses that show up when customers search for what you sell, then spend about ten minutes each on their Google Maps listings, websites, Google ads and Meta ads. Score everyone, including yourself, on the same grid. Find where they’re weak, and pick one gap to own.</p>
<p>Below is the hour, minute by minute, with the free tools for each step and a scoring grid at the end. Set a timer. The time limit is a feature: it stops you from spending a whole afternoon reading a competitor’s Yelp reviews and getting annoyed.</p>
<!--fig:hour-->
<p><strong>What you need before you start:</strong> a private or incognito browser window (so your own search history doesn’t skew results), your phone, and a spreadsheet with one row per competitor and columns for each thing you’ll check.</p>"""),

            ("What is a competitor analysis, and what isn’t it?", f"""<p>A competitor analysis is a structured look at the businesses your customers are choosing between, so you can see where you’re stronger, where you’re behind and where nobody is doing a good job. That last part is the point.</p>
<p>It isn’t a plan to copy whoever ranks first. If every roofer in Katy says “family owned, quality work, free estimates,” adding a fifth version of the same line makes you invisible. The goal is to find what customers want that nobody is offering clearly, then offer it.</p>
<p>It also isn’t only about direct competitors. A Kingwood steakhouse competes with the other steakhouses, but on a Tuesday it also competes with the family’s kitchen and with delivery apps. For this hour, stick to direct competitors: businesses selling roughly the same thing to roughly the same people. Note the others in a single line and move on.</p>"""),

            ("Minutes 0 to 10: Find your real competitors on Google", f"""<p>Your real competitors are the businesses customers see when they search, which aren’t always the ones you think about. The shop across the street that you’ve resented for nine years may not show up at all.</p>
<p>In your private window, run three to five searches the way a customer would. For a hypothetical pool builder in Cypress:</p>
<ul>
<li>pool builder near me</li>
<li>pool builders cypress tx</li>
<li>custom pool installation houston</li>
<li>best pool company cypress</li>
</ul>
<p>Write down every business in the map pack (the three listings with the map) and the first page of regular results. Skip directories like Yelp and Angi for now, but note which ones rank, because those are places your customers are looking.</p>
<p>Location changes everything here. Google says local results depend mainly on relevance, distance and prominence, per {SRC['rank']}. A search from The Woodlands and the same search from Conroe can show different businesses, because distance is part of the formula. If you serve a wide area, have someone run the searches from a second location, or at least use your phone from your customers’ part of town.</p>
<!--fig:map-->
<p>Then cut the list down. You want the three to five businesses that actually compete for the same jobs.</p>
<!--fig:narrow-->"""),

            ("Minutes 10 to 25: Read their Google Maps listings", f"""<p>The Business Profile on Google Maps is often the first thing a customer sees, and it’s the easiest place to spot weaknesses. Give each competitor about three minutes and capture the same things for each.</p>
<!--fig:capture-->
<p>The primary category shows right under the business name. If the top three competitors all use “Pool contractor” and you use “Swimming pool supply store,” you may have found part of the reason they outrank you.</p>
<p>Look hard at review dates, not just the star rating. {SRC['bl']} found 74% of consumers only consider reviews from the last three months. A competitor with a 4.9 rating whose newest review is from last spring is more beatable than the stars suggest. Note whether they reply to reviews too: the same survey found 89% of consumers expect owners to respond, and Google says more reviews and positive ratings can help local ranking, per {SRC['rank']}.</p>
<p>Then spend a minute on each competitor’s worst reviews. Sort by lowest rating and read the 1- and 2-star ones from the past year. You’re not looking for gossip. You’re looking for complaints that repeat. If three different customers of three different competitors say some version of “never called me back” or “the final bill was nothing like the quote,” you’ve found what customers in your market are afraid of. Write those complaints down word for word, because they become the promises in your own ads: “We call back within an hour” or “Your quote is your price.”</p>
<p>Read the 5-star reviews too, for the opposite reason. The things happy customers mention without being asked (“cleaned up after themselves,” “explained everything,” “showed up on a Saturday”) are what people in your area value. If your business already does those things and never says so, that’s an easy fix.</p>
<p>Check photos. Are they real job photos, or stock images? Are there any from the last few months? Check hours, and whether they post updates. Our guide to {L('/blog/rank-in-google-map-pack-houston/', 'ranking in the Google map pack')} explains what to do with what you find.</p>"""),

            ("Minutes 25 to 35: Test their websites on your phone", f"""<p>Most of your customers will see a competitor’s website on a phone, so that’s how you should look at it. Give each site the same two-minute test:</p>
<ol>
<li><strong>Five seconds:</strong> can you tell what they do and where? “Pool construction in Cypress, Tomball and Katy” passes. “Building dreams since 2004” doesn’t.</li>
<li><strong>Call to action:</strong> is there an obvious button to call, book or request a quote without scrolling?</li>
<li><strong>Price signals:</strong> do they show starting prices, price ranges or financing? Most local businesses don’t, which is often an opening.</li>
<li><strong>Proof:</strong> real project photos, reviews, licenses, warranties.</li>
<li><strong>Speed:</strong> run the homepage through {SRC['psi']}, Google’s free speed test. You don’t need to understand every metric. Just note whether the mobile score is in the red, orange or green.</li>
</ol>
<p>Write one sentence per competitor describing their main message. When you put those sentences side by side, you’ll often find three businesses saying nearly the same thing. That sameness is your opportunity. Our post on {L('/blog/what-makes-a-homepage-convert/', 'what makes a homepage convert')} and our look at {L('/blog/how-fast-should-your-website-load/', 'how fast a website should load')} help you act on what you see.</p>"""),

            ("How can I see what Google ads my competitors are running?", f"""<p><strong>Minutes 35 to 45.</strong> Use Google’s Ads Transparency Center at adstransparency.google.com. It’s a public, searchable record of ads from advertisers on Google’s platforms. You can search by advertiser or website, see which ads were shown in a region and see the last date an ad ran and its format, per {SRC['atc']} and {SRC['atchelp']}.</p>
<p>Search each competitor’s business name or website. Set the region to the United States and, if available, narrow the date range to the last 30 days. Then note:</p>
<ul>
<li><strong>Are they advertising at all?</strong> If none of your competitors run search ads, the auction for your keywords may be cheaper than you assume.</li>
<li><strong>What do the ads say?</strong> Offers, guarantees, prices, “same day,” financing. Copy the headlines into your spreadsheet.</li>
<li><strong>How long has an ad been running?</strong> An ad that’s been live for months is probably producing results, or at least nobody has turned it off.</li>
</ul>
<p>Don’t click their ads to look at landing pages. On most search campaigns each click costs the advertiser money, and it’s a petty way to waste your own time. Use the Transparency Center and visit their website directly instead.</p>
<p>If you already have a Google Ads account, Keyword Planner can show keyword ideas pulled from a competitor’s site. Go to the Tools menu, open Keyword Planner, choose Discover new keywords, then Start with a website, per {SRC['kp']}. Google requires billing details on the account to use it. Our {L('/blog/small-business-guide-google-ads-2026/', 'small business guide to Google Ads')} covers the rest.</p>"""),

            ("How do I see my competitors’ Facebook and Instagram ads?", f"""<p><strong>Minutes 45 to 55.</strong> Open the Meta Ad Library at facebook.com/ads/library. Meta says anyone can search all active ads running across its apps, per {SRC['metalib']}. Ads about social issues, elections or politics stay in the library for seven years, but for ordinary business ads you’ll mostly see what’s running now.</p>
<p>Set the country to United States, set the ad category to All ads, and search each competitor’s Facebook Page name. For each one, note:</p>
<ul>
<li>How many ads are active right now. One tired boosted post is different from a dozen variations being tested.</li>
<li>The “started running on” date. Long-running ads usually mean the ad is working for them.</li>
<li>Formats: video, photos, carousels. Is a real person on camera?</li>
<li>The offer. Free estimate, seasonal discount, financing, a lead form.</li>
</ul>
<p>This is the best free creative research available anywhere. A med spa in Sugar Land can see in ten minutes which offers every competitor in Houston is pushing this month. Just remember you’re looking at what they’re running, not what’s working. You can’t see their results.</p>"""),

            ("Minutes 55 to 60: Score everyone, including yourself", f"""<p>Now put it in one grid. Score each competitor and your own business from 1 to 5 on each row. Be harsher on yourself than feels comfortable.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>What you’re scoring</th><th>1 point</th><th>3 points</th><th>5 points</th></tr></thead>
<tbody>
<tr><td>Reviews: rating and volume</td><td>Under 4.0 or under 20 reviews</td><td>4.0 to 4.6, a few dozen</td><td>4.7+, well over 100</td></tr>
<tr><td>Reviews: recency and replies</td><td>Nothing new in 6 months, no replies</td><td>Some recent, some replies</td><td>Weekly reviews, personal replies</td></tr>
<tr><td>Business Profile</td><td>Wrong category, no photos</td><td>Basic info, old photos</td><td>Right category, fresh photos, posts</td></tr>
<tr><td>Website message</td><td>Unclear what or where</td><td>Clear but generic</td><td>Specific, local, obvious next step</td></tr>
<tr><td>Website on mobile</td><td>Slow, hard to use</td><td>Usable</td><td>Fast, one-tap call or booking</td></tr>
<tr><td>Price and offer clarity</td><td>No prices or offer</td><td>“Free estimates” only</td><td>Starting prices, financing, guarantees</td></tr>
<tr><td>Paid ads (Google and Meta)</td><td>None found</td><td>A few, one platform</td><td>Active on both, several variations</td></tr>
</tbody></table></div>
<!--fig:scores-->
<p>A quick worked example, with illustrative scores. Say a family-owned HVAC company in Spring scores itself 20 out of 35. Competitor A, a large Houston outfit, scores 27 thanks to hundreds of reviews and ads everywhere. Trying to outspend A is a losing plan. But the grid shows A scoring a 1 on review replies and a 2 on price clarity, and every other competitor scoring low on both too. That’s two gaps a small company can close in a month without a bigger budget.</p>
<p>The total matters less than the shape. Look along each row for places where everyone scored 1s and 2s. If no pool builder in Cypress shows prices, publishing “pools from [your price]” makes you the only one answering the question every customer has. If every competitor’s newest review is months old, a steady review habit will get you noticed. If nobody runs Meta ads in Magnolia or Montgomery, that’s a cheap audience waiting for someone.</p>
<!--fig:gap-->"""),

            ("What do you do with a competitor analysis?", f"""<p>Pick one gap. Just one, the one that’s cheapest to close and that customers care about most. Work on it for 90 days, then run this hour again and see if your score moved.</p>
<p>Some patterns we see often across Houston and The Woodlands. In home services, almost nobody publishes prices, so even a starting range stands out. In restaurants and retail, Meta ad creative tends to be stale, so fresh short videos featuring the owner do well. In professional services, websites are often slow and vague, so a clear, specific homepage can be enough on its own. Our post on {L('/blog/standing-out-houston-competitive-market/', 'standing out in a competitive Houston market')} goes deeper on positioning, and {L('/blog/social-proof-reviews-testimonials/', 'our guide to social proof')} covers the review gap.</p>
<p>If the analysis shows your competitors are mostly winning on audience rather than tactics, reaching people you’re not, run our {L('/blog/how-to-find-your-target-audience/', 'target audience worksheet')} next.</p>
<p>Repeat the hour every quarter. Competitors change ads, new businesses open along the Grand Parkway and 249, and somebody eventually notices the same gap you did. If you’d like a senior strategist to run a deeper version of this for your market and build a {L('/services/search-marketing/', 'search')} and social plan around what it finds, <a href="/contact/">get in touch</a> and tell us about your business.</p>"""),
        ],
        "faq": [
            ("What should be included in a competitor analysis for a small business?",
             "Cover who your real competitors are in search results, how their Google Business Profiles compare on reviews, categories and photos, what their websites say and how they work on a phone, whether they run Google or Meta ads and what those ads offer, and how they price. Score everyone on the same grid, including yourself, so you can see gaps instead of just collecting notes."),
            ("How can I see what ads my competitors are running?",
             "For Google, use the Ads Transparency Center and search the competitor’s business name or website; you can filter by region and date. For Facebook and Instagram, use the Meta Ad Library, set the country and the All ads category, then search their Page name. Both tools are free and don’t require you to click on or interact with the competitor’s actual ads."),
            ("Does clicking a competitor’s Google ad cost them money?",
             "On most search campaigns, yes, because advertisers usually pay per click. Google says it works to filter out invalid clicks, but deliberately clicking a competitor’s ads is a waste of your time and doesn’t tell you anything the Ads Transparency Center won’t. Search for their ads there, and visit their website directly if you want to see the landing page."),
            ("How often should a small business do a competitor analysis?",
             "A quick version like the one-hour method is worth doing every quarter, and before any big decision such as raising prices, launching a new service or starting paid ads. Local competition shifts quickly in growing areas, as new businesses open and existing ones change their advertising. A full, deeper analysis once a year is plenty for most small businesses."),
            ("What free tools can I use for competitor analysis?",
             "Google Search and Google Maps show who ranks and how their profiles compare. The Ads Transparency Center shows their Google ads, and the Meta Ad Library shows their Facebook and Instagram ads. PageSpeed Insights tests how fast their websites load. If you have a Google Ads account with billing set up, Keyword Planner can suggest keywords based on a competitor’s website."),
        ],
        "figures": {
            "hour": {
                "type": "steps",
                "title": "The competitor analysis hour",
                "sub": "Set a timer for each block",
                "steps": [["0-10 min", "Search like a customer and list who shows up."], ["10-25 min", "Read their Google Maps listings."], ["25-35 min", "Test their websites on your phone."], ["35-45 min", "Check their Google ads in the Transparency Center."], ["45-55 min", "Check their Facebook and Instagram ads."], ["55-60 min", "Score everyone and pick one gap."]],
                "alt": "Six timed steps for a one-hour competitor analysis for small businesses in Houston and The Woodlands",
                "caption": "Every tool in this hour is free.",
            },
            "map": {
                "type": "map",
                "title": "Same search, different competitors",
                "sub": "Map results shift with where the searcher stands",
                "highlight": ["The Woodlands", "Conroe", "Spring", "Cypress", "Katy"],
                "alt": "Map of The Woodlands, Conroe, Spring, Cypress and Katy showing how local competitor search results change across Houston",
                "caption": "Run your searches from where your customers are, not just from your office.",
            },
            "narrow": {
                "type": "funnel",
                "title": "From search results to real competitors",
                "stages": [["Businesses in results", "14"], ["Same main service", "9"], ["Serve your area", "6"], ["Same kind of customer", "4"]],
                "note": "Illustrative example",
                "alt": "Funnel narrowing search results to direct competitors for a small business in Houston or The Woodlands",
                "caption": "Three to five is the right number to study in an hour.",
            },
            "capture": {
                "type": "checklist",
                "title": "What to capture from each Maps listing",
                "sub": "About three minutes per competitor",
                "items": ["Primary category under the business name", "Star rating and total reviews", "Date of the three newest reviews", "Whether the owner replies, and how", "Real photos vs. stock, and how recent", "Hours, including weekends", "Recent posts or offers", "Services or products listed"],
                "alt": "Checklist of what to record from competitors’ Google Maps listings in Houston and The Woodlands",
                "caption": "Fill the same columns for every competitor so the comparison is fair.",
            },
            "scores": {
                "type": "bars",
                "title": "Sample scoring results",
                "sub": "Seven rows, 1 to 5 points each, 35 possible",
                "items": [["Competitor A", 27, "27/35"], ["Competitor C", 23, "23/35"], ["Your business", 20, "20/35"], ["Competitor B", 17, "17/35"]],
                "highlight": [2],
                "note": "Illustrative example",
                "alt": "Bar chart of sample competitor analysis scores for a small business in Houston or The Woodlands",
                "caption": "The total ranks you. The rows tell you what to fix.",
            },
            "gap": {
                "type": "compare",
                "title": "Copying vs. finding the gap",
                "left": {"title": "Copying the leader", "items": ["Same tagline as the top result", "Matches their discount", "Same stock photos", "Chases their keywords", "Ends up one of many"]},
                "right": {"title": "Finding the gap", "items": ["Says what nobody else says", "Publishes prices nobody shows", "Real photos of real jobs", "Targets areas nobody covers", "Becomes the obvious choice"]},
                "alt": "Comparison of copying competitors and finding a market gap for small businesses in Houston and The Woodlands",
                "caption": "The research is the same. What you do with it decides the result.",
            },
        },
    },
]
