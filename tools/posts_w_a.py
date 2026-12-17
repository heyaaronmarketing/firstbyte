"""Batch 23 (module w_a): three broad, high-volume beginner posts.

1. how-to-get-more-customers-small-business: 21 ways, each tagged best for / cost / time to results, ordered from
   the customers you already have outward to paid reach.
2. how-to-advertise-a-small-business: every channel ranked, with a decision table by business type and budget.
3. how-to-market-a-small-business-with-no-money: a four-week, zero-dollar challenge.

Research: BrightLocal Local Consumer Review Survey 2026 (1,002 US adults: 97% read reviews, 74% care only about the
last three months, 68% only use 4+ star businesses, 47% won't use a business with fewer than 20 reviews, 89% expect
replies, 78% were asked for a review in the past year, 45% use ChatGPT or other AI tools for local recommendations);
WordStream/LocaliQ 2026 Google Ads benchmarks (April 2025 to March 2026, 13,474 US search campaigns, medians: CTR
6.64%, CPC $5.42, conversion rate 8.18%, CPL $66.69; home and home improvement $8.33 CPC / $90.92 CPL; attorneys
$9.87 / $131.63; dentists $8.00 / $72.97); Google's "How much does Google Ads cost" page (no flat fees, average daily
budget, may spend up to 2x on a day, pay per click on Search); Google Business Profile help (profile at no charge;
review link and QR code path: Read Reviews > Get more reviews; incentives prohibited); FTC Consumer Reviews and
Testimonials Rule (effective Oct. 21, 2024); FTC CAN-SPAM compliance guide (postal address, opt-outs within 10
business days, up to $53,088 per email); Pew Research Center, Americans' Social Media Use 2025 (Feb.-June 2025,
YouTube 84%, Facebook 71%, Instagram 50%, TikTok 37%); USPS EDDM page ($0.26 per piece retail, 200 minimum, 5,000 per
day per ZIP); SmartCompany's write-up of the HBR "Short Life of Online Sales Leads" audit (2,241 companies; 37%
within an hour, 23% never, 42-hour average; nearly 7x and 60x qualification odds); Pied Piper's 2026 home services
study via Green Industry Pros (72% no follow-up in 24 hours); Bain's Fred Reichheld ("a 5% increase in customer
retention produces more than a 25% increase in profit" in financial services); Apple Business page (claim your
location on Maps); Microsoft's Bing blog on the new Bing Places for Business (Oct. 2025); Nextdoor's small-business
page and Aug. 19, 2026 self-promotion update (promotion must come from a free Business Page) and ad setup page
("as little as $5/day"); Google's Local Services Ads help page (pay per lead); Blip pricing (no minimum, no contract);
Vibe's local TV cost guide (open-exchange CTV $15-30 CPM); Spotify Ads Manager help (minimum 250 in local currency);
Mailchimp pricing (Free plan: 250 contacts, 500 sends a month); SCORE Houston (free, confidential mentoring); UH
Houston SBDC (no-cost confidential advising, Central and North Harris County); ABC13 on Census estimates (Houston
metro added 126,720 people, July 2024 to July 2025).
Left out: Meta's exact minimum daily budget (couldn't load Meta's own page), any Houston-specific cost-per-lead
figure, and the Bain "25% to 95%" range (the Bain source we could open only supports "more than 25%" in financial
services).
"""

A = lambda url, name: f'<a href="{url}" target="_blank" rel="noopener">{name}</a>'  # noqa: E731

SRC = {
    "bl": A("https://www.brightlocal.com/research/local-consumer-review-survey/", "BrightLocal’s 2026 Local Consumer Review Survey"),
    "bl2": A("https://www.brightlocal.com/research/local-consumer-review-survey/", "BrightLocal’s 2026 survey"),
    "ws": A("https://www.wordstream.com/blog/2026-google-ads-benchmarks", "WordStream and LocaliQ’s 2026 Google Ads benchmarks"),
    "ws2": A("https://www.wordstream.com/blog/2026-google-ads-benchmarks", "the same 2026 benchmarks"),
    "gcost": A("https://business.google.com/us/resources/articles/how-much-google-ads-cost/", "Google’s own pricing explainer"),
    "gbp": A("https://support.google.com/business/answer/7039811?hl=en", "Google’s Business Profile help"),
    "revlink": A("https://support.google.com/business/answer/16816815?hl=en", "Google’s help page on review links"),
    "ftc": A("https://www.ftc.gov/business-guidance/resources/consumer-reviews-testimonials-rule-questions-answers", "the FTC’s rule on reviews and testimonials"),
    "canspam": A("https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business", "the FTC’s CAN-SPAM guide"),
    "pew": A("https://www.pewresearch.org/internet/2025/11/20/americans-social-media-use-2025/", "Pew Research Center"),
    "eddm": A("https://www.usps.com/business/every-door-direct-mail.htm", "USPS’s Every Door Direct Mail page"),
    "hbr": A("https://www.smartcompany.com.au/marketing/20110704-are-you-letting-online-leads-go-cold/", "a Harvard Business Review study"),
    "hbr2": A("https://www.smartcompany.com.au/marketing/20110704-are-you-letting-online-leads-go-cold/", "the HBR audit"),
    "pied": A("https://www.greenindustrypros.com/business-management/marketing/press-release/22965698/pied-piper-management-co-llc-home-services-lead-failure-rate-hits-42-in-2026", "Pied Piper’s 2026 home services study"),
    "bain": A("https://media.bain.com/Images/BB_Prescription_cutting_costs.pdf", "Bain &amp; Company’s Fred Reichheld"),
    "apple": A("https://business.apple.com/", "Apple Business"),
    "bing": A("https://blogs.bing.com/search/October-2025/Introducing-the-New-Bing-Places-for-Business-Built-for-Business-Owners,-Powered-by-Research", "Microsoft’s relaunch of Bing Places"),
    "ndlocal": A("https://business.nextdoor.com/local", "Nextdoor’s small business page"),
    "ndpromo": A("https://blog.nextdoor.com/self-promotion-update", "self-promotion policy update"),
    "ndads": A("https://business.nextdoor.com/en-us/local/advertise-with-nextdoor-ads-qc", "Nextdoor’s ad setup page"),
    "lsa": A("https://support.google.com/google-ads/answer/6224841", "Google’s Local Services Ads help page"),
    "blip": A("https://www.blipbillboards.com/pricing/", "Blip’s pricing page"),
    "vibe": A("https://www.vibe.co/blog/how-to/local-tv-advertising-cost", "Vibe’s local TV cost guide"),
    "spot": A("https://help.adanalytics.spotify.com/about-spotify-ads-manager", "Spotify’s help center"),
    "mc": A("https://mailchimp.com/pricing/marketing/", "Mailchimp’s pricing page"),
    "score": A("https://www.score.org/houston/local-mentors", "SCORE Houston"),
    "sbdc": A("https://www.sbdc.uh.edu/sbdc/Houston_Center_SBDC.asp", "the Houston SBDC at UH"),
    "census": A("https://abc13.com/post/houston-area-tops-latest-us-census-growth-estimates-despite-slowing-population-data-shows/18791745/", "Census estimates reported by ABC13"),
}

L = lambda href, text: f'<a href="{href}">{text}</a>'  # noqa: E731

IDEAS = "/blog/small-business-marketing-ideas-the-woodlands/"
ADV = "/blog/how-to-advertise-a-small-business/"
FREE = "/blog/how-to-market-a-small-business-with-no-money/"
MORE = "/blog/how-to-get-more-customers-small-business/"


def tags(best, cost, time):
    return f"<p><b>Best for:</b> {best}. <b>Cost:</b> {cost}. <b>Time to results:</b> {time}.</p>"


POSTS = [
    # ------------------------------------------------------------------ post 1: 21 ways
    {
        "slug": "how-to-get-more-customers-small-business",
        "title": "How to Get More Customers for Your Small Business: 21 Ways That Work",
        "seo_title": "How to Get More Customers: 21 Ways for Small Businesses",
        "desc": "21 ways to get more customers for a small business, each tagged with who it suits, what it costs and how fast it works. Start with the leads you're losing.",
        "category": "Strategy",
        "icons": ["Google Business Profile", "Google Ads", "Meta"],
        "art": "b2",
        "hero": "growth",
        "hero_alt": "Illustration of a rising growth chart for a guide on how to get more customers for a small business in Houston and The Woodlands",
        "related": ["small-business-marketing-ideas-the-woodlands", "referral-program-service-business-houston", "speed-to-lead-response-time-follow-up-crm"],
        "sections": [
            (None, f"""<p>The usual advice for getting more customers is to go find more people. More posts, more ads, more flyers. That’s the slowest and most expensive place to start, and for most small businesses it isn’t where the customers are hiding.</p>
<p><b>The short answer:</b> to get more customers, first win back the ones you already had, then stop losing the leads you already get (answer fast, follow up, fix your phone experience), then make it easy to find and trust you on Google. Paid ads come last, once the leaks are plugged and you can tell which calls came from where.</p>
<p>So the 21 ways below run in that order, from the cheapest and fastest to the slowest and most expensive. Each one has three tags: who it suits, roughly what it costs and how long before you should expect to see anything. Costs are our rough ranges from accounts we’ve run unless a source is linked.</p>
<!--fig:opener-->
<p>We already have a list of {L(IDEAS, '25 small business marketing ideas for The Woodlands')}, sorted by budget. This page is different. It’s sorted by where the customer comes from, because that tells you what to fix first.</p>"""),

            ("Where do new customers actually come from?", f"""<p>Every new customer reaches you through one of five doors. Think of it like a store with five entrances: you don’t build a sixth door when three of the existing ones are stuck shut.</p>
<!--fig:doors-->
<ol>
<li><b>People who already bought from you.</b> They know you, they trust you, and most of them simply forgot about you.</li>
<li><b>People who already contacted you.</b> They called, filled out a form or asked for a quote, and then nothing happened.</li>
<li><b>People your customers know.</b> Referrals and word of mouth.</li>
<li><b>People searching right now.</b> They typed “plumber near me” or “birthday cake Spring TX” into Google or asked ChatGPT.</li>
<li><b>People who aren’t looking yet.</b> You have to interrupt them with an ad, a postcard or a sponsorship.</li>
</ol>
<p>The first two doors are almost free and work within days. The last one costs the most and takes the longest to pay off. Most owners spend nearly all their energy on door five. Here’s the full list at a glance before we go one by one.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>#</th><th>Way to get more customers</th><th>Cost</th><th>Time to results</th></tr></thead>
<tbody>
<tr><td>1-5</td><td>Win back and keep past customers</td><td>$0-$100/mo</td><td>Days to weeks</td></tr>
<tr><td>6-10</td><td>Stop losing leads you already get</td><td>$0-$150/mo</td><td>This week</td></tr>
<tr><td>11-15</td><td>Get found and trusted on search and maps</td><td>$0 (your time)</td><td>1-6 months</td></tr>
<tr><td>16-18</td><td>Borrow other people’s audiences</td><td>$0-$1,500 a year</td><td>1-3 months</td></tr>
<tr><td>19-21</td><td>Pay to reach new people</td><td>$500+/mo</td><td>Days, then 60-90 days to tune</td></tr>
</tbody></table></div>"""),

            ("Ways 1-5: win back the customers you already have", f"""<p>A past customer already did the hardest part: they chose you once. {SRC['bain']} put it this way for financial services: “a 5% increase in customer retention produces more than a 25% increase in profit.” Your numbers won’t match a bank’s, but the direction holds for a salon in Kingwood or an HVAC company in Cypress.</p>
<h3>1. Call or text everyone who hasn’t been back in a year</h3>
{tags('salons, dental and medical offices, auto shops, pet groomers, anyone with repeat visits', '$0', 'a few days')}
<p>Export your customer list from your booking or invoicing software and sort by last visit. Anyone past their usual gap gets a short, personal message: “Hi Dana, it’s Marcus at [your business]. It’s been about a year since your last tune-up. Want me to hold a spot next week?” No coupon needed. Most people didn’t leave. They got busy.</p>
<h3>2. Book the next visit before they leave</h3>
{tags('anything with a natural repeat cycle: cleanings, haircuts, lawn care, pest control', '$0', 'next month')}
<p>The easiest rebooking happens at checkout. “Same time in six weeks?” turns a one-time customer into a schedule. Put the question in your script and track how often staff ask it.</p>
<h3>3. Sell a plan, membership or package</h3>
{tags('home services, fitness, med spas, car washes', '$0 to set up', '1-3 months')}
<p>A maintenance plan turns a customer you’d have to win again every year into one who’s already on the calendar. In Houston, two AC tune-ups a year before the heat and before the first cool front is an easy sell. Our {L('/blog/maintenance-plan-membership-marketing-home-services/', 'guide to selling maintenance plans')} covers pricing and what to include.</p>
<h3>4. Ask for referrals at the happy moment</h3>
{tags('service businesses with high-ticket jobs and happy customers', '$0 plus whatever reward you pick', '1-2 months')}
<p>The best time to ask is right after the customer says something nice, not in an email three weeks later. “That’s great to hear. If a neighbor ever needs this, here’s a card with my cell.” A simple thank-you reward helps. Our post on {L('/blog/referral-program-service-business-houston/', 'referral programs for service businesses')} walks through rewards and tracking.</p>
<h3>5. Send one useful email a month</h3>
{tags('every business with a customer list', '$0-$50/mo for the email tool', '1-3 months')}
<p>One email, once a month, to people who bought from you. A seasonal tip, what’s new, one offer. Keep it legal: {SRC['canspam']} requires a real postal address in every message and opt-outs honored within 10 business days. {L('/blog/email-marketing-basics/', 'Email marketing basics')} has the setup.</p>"""),

            ("Ways 6-10: stop losing the leads you already get", f"""<p>This is the group almost nobody wants to hear about, and it’s usually where the most money is. In {SRC['hbr']} of 2,241 companies, only 37% answered a web lead within an hour, and 23% never answered at all.</p>
<!--fig:response-->
<p>The same research found that companies reaching a lead within an hour were nearly seven times as likely to have a real conversation with the decision maker as those that waited even one hour more. That study is old, but newer numbers aren’t better: {SRC['pied']} found 72% of home service businesses didn’t follow up within 24 hours.</p>
<h3>6. Answer the phone, or call back within five minutes</h3>
{tags('every business that gets calls, especially trades and medical', '$0, or $100-$400/mo for an answering service', 'this week')}
<p>Call your own business from a number you don’t recognize, at 12:30 p.m. and 5:45 p.m. If it rings to voicemail, that’s your first project. A shared phone line, an answering service or a rule that whoever is on the truck calls back between jobs all work. Our {L('/blog/speed-to-lead-response-time-follow-up-crm/', 'speed-to-lead guide')} sets this up step by step.</p>
<h3>7. Text back every missed call automatically</h3>
{tags('owner-operators who are on a job half the day', '$20-$100/mo for most phone systems', 'this week')}
<p>“Sorry we missed you, this is [your business]. What can we help with?” goes out the moment a call rings out. It keeps the caller from dialing the next company on the list. Texas has its own texting rules, so read our {L('/blog/sms-marketing-small-business-texas-rules/', 'guide to SMS rules in Texas')} before you send anything promotional.</p>
<h3>8. Follow up on every quote three times</h3>
{tags('contractors, remodelers, event venues, anyone who sends estimates', '$0', '2-4 weeks')}
<p>Day 2, day 7 and day 21. A short check-in, a photo of a similar job, then a final “should I close this out?” A lot of estimates aren’t lost to a competitor. They’re lost to silence.</p>
<h3>9. Fix the phone experience on your website</h3>
{tags('everyone; most local traffic is on phones', '$0-$1,500', '1-2 weeks')}
<p>Open your site on your phone. Can you tap to call from the top of the screen? Does the form ask for nine things? Does it say what you do and where in the first line? Our post on {L('/blog/what-makes-a-homepage-convert/', 'what makes a homepage convert')} has a checklist.</p>
<h3>10. Put prices, or price ranges, on the site</h3>
{tags('services people comparison-shop: cleaning, lessons, repairs, med spa', '$0', '1-2 weeks')}
<p>“Drain cleaning from [your price]” filters out tire-kickers and makes the right people more comfortable calling. If every job is custom, give a range and say what moves it up or down.</p>"""),

            ("Ways 11-15: get found and trusted on Google, Maps and AI search", f"""<p>Door four is people actively looking. You can’t make them search, but you can make sure you’re there, and that what they see makes them pick you.</p>
<h3>11. Finish your Google Business Profile</h3>
{tags('every local business, storefront or service area', '$0', '2-8 weeks')}
<p>Your profile is free, per {SRC['gbp']}, and it’s what shows up in the map results when someone in Spring or Katy searches for what you do. Fill in every field: categories, services, hours, holiday hours, photos, the area you serve. Our guide to the {L('/blog/google-business-profile-number-one-asset/', 'Business Profile as your number-one asset')} goes deeper.</p>
<h3>12. Get a steady trickle of reviews</h3>
{tags('everyone, and anyone with fewer than 20 reviews most of all', '$0', '1-3 months')}
<p>{SRC['bl']} found 97% of consumers read reviews for local businesses, 74% only care about reviews from the last three months and 47% won’t use a business with fewer than 20. Grab your link from your profile under <b>Read Reviews &gt; Get more reviews</b>, per {SRC['revlink']}, and send it to every customer. Don’t offer a discount for it; Google bans that, and so does {SRC['ftc']}.</p>
<h3>13. Build one page for each service you sell</h3>
{tags('businesses with several distinct services', '$0 if you write them, more if you hire it out', '2-6 months')}
<p>A single “Services” page listing ten things can’t rank for any of them. A page about water heater replacement can rank for water heater replacement. See {L('/blog/power-of-local-landing-pages/', 'why local landing pages work')}.</p>
<h3>14. Claim Apple Maps and Bing too</h3>
{tags('everyone; iPhone users default to Apple Maps', '$0', '2-4 weeks')}
<p>{SRC['apple']} lets you claim your location on Apple Maps and control your logo, hours and photos. {SRC['bing']} handles Bing and Bing Maps. An hour of work, then done.</p>
<h3>15. Show up when people ask AI for a recommendation</h3>
{tags('businesses in categories where people ask “who’s the best…”', '$0', '3-6 months')}
<p>The same {SRC['bl2']} found 45% of consumers now use ChatGPT or other AI tools for local recommendations, up from 6% the year before. Those tools lean on your reviews, your website and how consistently you’re described across the web. Here’s {L('/blog/show-up-in-chatgpt-ai-search-aeo/', 'how to show up in ChatGPT and AI search')}.</p>
<!--fig:timeline-->"""),

            ("Ways 16-18: borrow audiences other people already built", f"""<p>Somebody in your town already has the attention of your customers. Borrowing it is often cheaper than buying your own.</p>
<h3>16. Partner with a business that shares your customer</h3>
{tags('businesses with an obvious neighbor: realtor and inspector, dentist and orthodontist, gym and meal prep', '$0', '1-3 months')}
<p>Swap a shelf of cards, co-host an event, or send each other’s customers a short intro. A pool builder in Magnolia and a landscaper in Tomball serve the same backyard. Pick one partner and make it real before adding a second.</p>
<h3>17. Sponsor something your customers already go to</h3>
{tags('family-focused businesses: dental, orthodontics, martial arts, tutoring, restaurants', '$250-$1,500 a season', 'one season')}
<p>A youth baseball team in Cypress or a school fun run in The Woodlands puts your name in front of the same few hundred families every week. Ask for more than a banner. Our post on {L('/blog/local-sponsorships-youth-sports-the-woodlands-houston/', 'youth sports sponsorships')} covers what to negotiate.</p>
<h3>18. Set up a Nextdoor Business Page</h3>
{tags('home services and neighborhood businesses', '$0', '1-2 months')}
<p>Business Pages are free, per {SRC['ndlocal']}, and Nextdoor’s August 2026 {SRC['ndpromo']} says promotion has to come from that page, not your personal account. Neighbors in Kingwood or Pearland can then recommend you by name in those “who do you use?” threads. Our take on whether {L('/blog/is-nextdoor-advertising-worth-it/', 'Nextdoor advertising is worth paying for')} is a separate question.</p>
<!--fig:partners-->"""),

            ("Ways 19-21: pay to reach new people", f"""<p>Ads work. They work much better once ways 6 through 12 are done, because otherwise you’re paying to send people to a voicemail box and a profile with nine reviews.</p>
<h3>19. Google Search ads on a short list of buying keywords</h3>
{tags('services people search for when they need them: repairs, legal, medical, emergency anything', '$500-$3,000/mo in ad spend to start', 'days to start, 60-90 days to tune')}
<p>You pay per click, and {SRC['gcost']} says there are no flat fees or monthly subscriptions. The {SRC['ws']} put the median cost per click at $5.42 and the median cost per lead at $66.69 across industries. Start with a dozen keywords like “ac repair spring tx,” not “ac.” Our {L('/blog/small-business-guide-google-ads-2026/', 'small business guide to Google Ads')} walks through setup.</p>
<h3>20. Meta ads to a tight radius</h3>
{tags('things people don’t search for but want when they see them: restaurants, boutiques, fitness, med spa, events', '$300-$2,000/mo', '1-2 weeks to learn, a month to judge')}
<p>Facebook still reaches 71% of US adults and Instagram 50%, per {SRC['pew']}. Pick a radius you can actually serve, use a real photo or a short phone video and send people to one specific offer. More in {L('/blog/facebook-instagram-ads-local-businesses/', 'Facebook and Instagram ads for local businesses')}.</p>
<h3>21. Postcards to the streets you want</h3>
{tags('home services, restaurants, new openings, anything tied to a neighborhood', '$0.26 a piece in postage plus printing', '2-4 weeks')}
<p>{SRC['eddm']} lists $0.26 per piece for retail EDDM, with a 200-piece minimum and up to 5,000 pieces a day per ZIP code. You pick carrier routes, so a lawn service can mail only the newer sections of Conroe instead of the whole county. Send at least three rounds; one postcard rarely does anything.</p>
<p>Which paid channel to pick first is its own question. We rank all of them in {L(ADV, 'how to advertise a small business')}.</p>"""),

            ("Which way to get more customers should you start with?", f"""<p>Start with the doors closest to you. If you can only do three things in the next month, do these:</p>
<ol>
<li>Way 6 (answer or call back fast), because every other way on this list depends on it.</li>
<li>Way 1 (contact past customers), because it can pay for itself this week.</li>
<li>Way 12 (ask for reviews), because it makes every future customer easier to win.</li>
</ol>
<!--fig:mindset-->
<p>If you’re brand new with no past customers, swap in way 11 and way 18, and read our {L(FREE, 'four-week plan for marketing with no money')}. Houston is still growing fast, too: the metro added 126,720 people between July 2024 and July 2025, per {SRC['census']}. A lot of them are in Conroe, Katy and Fulshear, and none of them have a plumber or a dentist yet. {L('/blog/new-mover-marketing-the-woodlands-houston/', 'New mover marketing')} is a good add once the basics are done.</p>"""),

            ("How do you know which of these is working?", f"""<p>Ask every new customer how they heard about you, and write the answer down in the same place every time. That one habit beats most software for a business doing under a few hundred jobs a month.</p>
<p>Once you spend money on ads, add call tracking so each channel gets its own phone number. Our guide on {L('/blog/call-tracking-which-ads-make-phone-ring/', 'which ads make the phone ring')} covers it. Then watch three numbers monthly: new customers, where they came from and what each one cost.</p>
<!--fig:monthone-->
<p>A Houston business that does ways 1, 6 and 12 well for 90 days usually has a clearer picture of where growth will come from than one that spent the same 90 days boosting posts. If you’d like a senior strategist to look at your business and goals and build a plan around the doors that matter for you, <a href="/contact/">get in touch</a>.</p>"""),
        ],
        "faq": [
            ("What is the fastest way to get more customers?",
             "Contact your past customers. Pull a list of everyone who hasn't bought in the last year and send a short personal text or call offering to book them again. It costs nothing and often works within days. The second fastest is answering every call and web form quickly, because many businesses already get enough leads but lose a large share of them to slow replies or voicemail."),
            ("How do I attract customers to my small business with no money?",
             "Finish your free Google Business Profile, claim Apple Maps and Bing Places, and ask every happy customer for a review using Google's review link. Then set up a free Nextdoor Business Page, partner with a nearby business that serves the same people, and email past customers once a month. All of it costs time rather than money, and together it makes you easier to find and trust."),
            ("Why am I not getting customers even though people visit my website?",
             "Usually the website makes it hard to act. Check it on a phone: you should be able to tap to call from the top of the screen, see what you do and where in the first line, and fill out a short form. Missing prices, slow pages and unanswered calls are other common reasons. Fix those before spending more to bring in visitors."),
            ("How many customers should a small business get from marketing each month?",
             "There's no standard number, because it depends on what a customer is worth to you. A better question is what you can afford to pay for one. If a new customer brings in $1,500 in profit over a year, spending $150 to get one is healthy. Track where each customer came from so you can see which channels produce them at a cost you can live with."),
            ("Is it better to focus on new customers or repeat customers?",
             "Start with repeat customers, because they already trust you and cost far less to bring back. Rebooking, maintenance plans, monthly emails and referral asks often produce sales within weeks. Once those habits are in place, spend on finding new customers, and keep the repeat work going so the new customers you win also stay."),
        ],
        "figures": {
            "opener": {
                "type": "stats",
                "title": "Why we start with the customers you already have",
                "stats": [["37%", "of companies answered web leads within an hour"], ["23%", "never answered at all"], ["97%", "of consumers read local business reviews"], ["$66.69", "median Google Ads cost per lead"]],
                "note": "Sources: HBR audit via SmartCompany; BrightLocal 2026; WordStream/LocaliQ 2026",
                "alt": "Stat tiles on lead response, reviews and ad costs for small businesses trying to get more customers in Houston and The Woodlands",
                "caption": "Most businesses lose more customers to slow replies than they could win with a bigger ad budget.",
            },
            "doors": {
                "type": "funnel",
                "title": "Five doors new customers come through",
                "stages": [["Past customers", "Cheapest, fastest"], ["People who already called", "Almost free"], ["Referrals", "Low cost"], ["People searching now", "Time or money"], ["People not looking yet", "Costs the most"]],
                "note": "Ordered from cheapest to most expensive to win",
                "alt": "Funnel of the five sources of new customers for a small business in Houston and The Woodlands, from past customers to cold audiences",
                "caption": "Work from the top down. Most owners start at the bottom.",
            },
            "response": {
                "type": "columns",
                "title": "How fast companies answered web leads",
                "sub": "Audit of 2,241 US companies",
                "labels": ["< 1 hour", "1-24 hours", "> 24 hours", "Never"],
                "values": [37, 16, 24, 23],
                "highlight": [0],
                "y_label": "% of companies",
                "note": "Source: Harvard Business Review audit, via SmartCompany",
                "alt": "Column chart of how fast companies respond to web leads, relevant to small businesses getting more customers in Houston and The Woodlands",
                "caption": "Nearly a quarter never called back. Being in the first group is a real advantage.",
            },
            "timeline": {
                "type": "bars",
                "title": "Rough time to first results",
                "sub": "Weeks until you should see something",
                "items": [["Call or text past customers", 1, "1 week"], ["Answer and text back fast", 1, "1 week"], ["Google and Meta ads", 2, "2 weeks"], ["Reviews and Business Profile", 8, "8 weeks"], ["Partners and sponsorships", 10, "10 weeks"], ["Service pages and SEO", 20, "20+ weeks"]],
                "highlight": [0, 1],
                "note": "Illustrative example based on our experience; your market and category change it",
                "alt": "Bar chart of how long common ways to get more customers take to show results for small businesses in Houston and The Woodlands",
                "caption": "Fast and cheap at the top. SEO is worth it, just slower.",
            },
            "partners": {
                "type": "map",
                "title": "Partners who share your customer",
                "sub": "Pick partners inside the area you actually serve",
                "highlight": ["The Woodlands", "Spring", "Tomball", "Magnolia", "Conroe", "Kingwood", "Cypress"],
                "alt": "Map of north Houston towns including The Woodlands, Spring, Tomball, Magnolia, Conroe and Kingwood for local business partnerships",
                "caption": "A partner 40 minutes away down I-45 shares fewer customers than one a mile away.",
            },
            "mindset": {
                "type": "compare",
                "title": "Chasing customers vs plugging leaks",
                "left": {"title": "Chasing new people", "items": ["Boosts posts when it’s slow", "Buys ads before tracking calls", "Lets calls go to voicemail", "Never contacts past customers", "Asks for reviews now and then"]},
                "right": {"title": "Plugging leaks first", "items": ["Texts last year’s customers", "Calls back within five minutes", "Follows up on every quote", "Asks every customer for a review", "Adds ads once calls are tracked"]},
                "alt": "Comparison of chasing new customers versus fixing lost leads for small businesses in Houston and The Woodlands",
                "caption": "Same effort, very different month.",
            },
            "monthone": {
                "type": "checklist",
                "title": "Your first month, in order",
                "sub": "Ten things before you spend on ads",
                "items": ["Call your own business at lunch and at closing", "Set up missed-call text back", "Export customers who haven’t been back in a year", "Text or call each one personally", "Add “same time next visit?” to checkout", "Copy your Google review link", "Send it to every customer this month", "Fill every field in your Business Profile", "Claim Apple Maps and Bing Places", "Ask every new customer how they found you"],
                "alt": "Checklist of first-month steps to get more customers for a small business in Houston and The Woodlands",
                "caption": "None of this costs money. All of it makes later ad spend work harder.",
            },
        },
    },

    # ------------------------------------------------------------------ post 2: how to advertise
    {
        "slug": "how-to-advertise-a-small-business",
        "title": "How to Advertise a Small Business: Where to Spend First (and What to Skip)",
        "seo_title": "How to Advertise a Small Business (2026 Guide)",
        "desc": "How to advertise a small business: 13 ad channels ranked, what each costs, and a table showing where to spend first by business type and budget.",
        "category": "Paid Media",
        "icons": ["Google Ads", "Meta", "Nextdoor"],
        "art": "b4",
        "hero": "billboard",
        "hero_alt": "Illustration of a billboard for a guide on how to advertise a small business in Houston and The Woodlands",
        "related": ["small-business-guide-google-ads-2026", "facebook-instagram-ads-local-businesses", "set-a-marketing-budget-small-business"],
        "sections": [
            (None, f"""<p>Our verdict first. Most small businesses should put their first advertising dollar into Google Search ads if people search for what they sell, or into Facebook and Instagram ads if they don’t. Billboards, radio and TV can wait until both of those are working.</p>
<p><b>The short answer:</b> to advertise a small business, start where people are already looking for you. Run Google Search ads on a few specific buying keywords, or Meta ads to a tight local radius if your product is something people want once they see it. Track every call and form from day one, then add channels only after the first one pays for itself.</p>
<!--fig:numbers-->
<p>Below, we explain the handful of terms you need, rank 13 channels from where we’d start to where we’d finish, give a decision table by business type and budget, and walk through setting up a first campaign. The examples come from Houston and The Woodlands because that’s where we work, but the logic holds anywhere.</p>"""),

            ("What do CPC, CPM and cost per lead mean?", f"""<p>Ad platforms charge in three main ways, and the jargon gets in the way of good decisions. In plain English:</p>
<ul>
<li><b>CPC (cost per click):</b> you pay when someone clicks your ad. Google Search ads work this way.</li>
<li><b>CPM (cost per thousand impressions):</b> you pay every time your ad is shown 1,000 times, clicked or not. Most social, streaming TV and billboard ads are priced this way.</li>
<li><b>Cost per lead:</b> what you end up paying, on average, for one phone call or form. Some platforms, like Google’s Local Services Ads, charge this way directly.</li>
</ul>
<p>The bigger idea is <b>intent vs interruption</b>. A search ad is like a fishing line dropped where the fish are already biting: someone in Katy typed “garage door repair” because their door is stuck right now. An Instagram ad is more like a sign by the lake. Plenty of people see it, and a few weren’t planning to fish until they did. Both work. They just work for different businesses.</p>
<!--fig:intent-->"""),

            ("Which advertising channels work best for small businesses?", f"""<p>Here’s our ranking for a typical local business with a modest budget. Your order may shift, and we say when.</p>
<h3>1. Google Search ads</h3>
<p>Your ad shows when someone searches for what you sell. You pay per click, with no flat fees or subscription, per {SRC['gcost']}. The {SRC['ws']} put the median click at $5.42 and the median lead at $66.69. <b>Best for</b> anything people search for at the moment of need. <b>Verdict:</b> start here if that’s you. Our {L('/blog/small-business-guide-google-ads-2026/', 'Google Ads guide for small businesses')} has the details.</p>
<h3>2. Google Local Services Ads</h3>
<p>The ads at the very top for plumbers, electricians, cleaners, lawyers and similar trades. You pay per lead, not per click, per {SRC['lsa']}. <b>Verdict:</b> if your category qualifies, run it alongside Search. See {L('/blog/local-services-ads-vs-google-ads-home-services/', 'Local Services Ads vs Google Ads')}.</p>
<h3>3. Facebook and Instagram (Meta) ads</h3>
<p>Facebook reaches 71% of US adults and Instagram 50%, per {SRC['pew']}. You can aim at a radius around your shop and pay mostly by impressions. <b>Best for</b> restaurants, boutiques, fitness, med spas, events and new openings. <b>Verdict:</b> first choice when nobody searches for what you sell. Our {L('/blog/facebook-instagram-ads-local-businesses/', 'Meta ads guide for local businesses')} covers setup.</p>
<h3>4. Retargeting</h3>
<p>Showing ads to people who already visited your site. Cheap, because the audience is small. <b>Verdict:</b> add it after you have steady traffic. {L('/blog/retargeting-explained/', 'Retargeting, explained')}.</p>
<h3>5. Nextdoor ads</h3>
<p>Nextdoor advertises budgets of “as little as $5/day” on {SRC['ndads']}. <b>Verdict:</b> worth a test for home services in neighborhoods like Kingwood or Clear Lake. Read {L('/blog/is-nextdoor-advertising-worth-it/', 'whether Nextdoor ads are worth it')} first.</p>
<h3>6. Every Door Direct Mail postcards</h3>
<p>$0.26 a piece in postage for retail EDDM, 200 pieces minimum, per {SRC['eddm']}. <b>Verdict:</b> good for home services and restaurants that can name the streets they want. Plan on three mailings.</p>
<h3>7. Microsoft Ads (Bing)</h3>
<p>Smaller audience, older and often more desktop-heavy, and you can import your Google campaigns. <b>Verdict:</b> add it once Google is profitable. {L('/blog/are-microsoft-ads-worth-it-small-business/', 'Are Microsoft Ads worth it?')}</p>
<h3>8. YouTube ads</h3>
<p>YouTube reaches 84% of US adults, per {SRC['pew']}. Video needs a decent creative and a bigger budget to show results. <b>Verdict:</b> mid-stage. See {L('/blog/youtube-ads-cost-local-business-houston/', 'YouTube ad costs for local businesses')}.</p>
<h3>9. Yelp ads</h3>
<p>Strong for restaurants and some services in denser parts of Houston, weaker in the suburbs. <b>Verdict:</b> test only if your Yelp page already gets traffic. Our post on {L('/blog/is-yelp-advertising-worth-it-small-business/', 'Yelp advertising')} has the numbers.</p>
<h3>10. TikTok ads</h3>
<p>Used by 37% of US adults, per {SRC['pew']}, skewing younger. <b>Verdict:</b> good for food, beauty and fitness with someone who enjoys making video. More in {L('/blog/tiktok-ads-local-business-houston/', 'TikTok ads for local businesses')}.</p>
<h3>11. Streaming TV</h3>
<p>Ads on streaming apps through a self-serve buying tool. {SRC['vibe']} puts open-exchange rates at $15 to $30 per thousand views, plus fees. <b>Verdict:</b> for businesses already spending a few thousand a month elsewhere. See {L('/blog/streaming-tv-ads-worth-it-small-business/', 'whether streaming TV ads are worth it')}.</p>
<h3>12. Billboards</h3>
<p>Digital billboard networks like Blip sell short slots with no contract and no minimum, per {SRC['blip']}. Static boards on I-45 or the Grand Parkway are a bigger commitment. <b>Verdict:</b> awareness, not leads. Our {L('/blog/billboard-advertising-cost-houston/', 'Houston billboard cost guide')} has real prices.</p>
<h3>13. Radio and streaming audio</h3>
<p>Broadcast radio in a market as big as Houston is priced for bigger budgets. Spotify’s self-serve minimum is 250 in your local currency, per {SRC['spot']}. <b>Verdict:</b> last on the list for most. See {L('/blog/radio-tv-advertising-cost-houston/', 'Houston radio and TV ad costs')}.</p>
<!--fig:rank-->"""),

            ("Where should you advertise? A table by business type and budget", f"""<p>Find your kind of business, then read across to your monthly ad budget. The cell tells you where we’d spend first. These are starting points from accounts we’ve run, not rules.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Business type</th><th>Under $500/mo</th><th>$500-$1,500/mo</th><th>$1,500-$5,000/mo</th><th>$5,000+/mo</th></tr></thead>
<tbody>
<tr><td>Emergency home services (plumbing, HVAC, garage doors)</td><td>Local Services Ads</td><td>LSA + Google Search</td><td>Add Microsoft Ads, retargeting</td><td>Add YouTube or streaming TV</td></tr>
<tr><td>Planned home projects (remodeling, pools, roofing)</td><td>Google Search, narrow keywords</td><td>Search + Meta</td><td>Add EDDM to chosen routes</td><td>Add YouTube, streaming TV</td></tr>
<tr><td>Restaurants, bars, cafes</td><td>Meta, tight radius</td><td>Meta + Google Search for “near me”</td><td>Add TikTok or Yelp</td><td>Add billboards near your location</td></tr>
<tr><td>Retail and boutiques</td><td>Meta</td><td>Meta + retargeting</td><td>Add Google Shopping or Search</td><td>Add influencers, streaming TV</td></tr>
<tr><td>Medical, dental, med spa</td><td>Google Search</td><td>Search + Meta</td><td>Add retargeting, YouTube</td><td>Add streaming TV</td></tr>
<tr><td>Professional services (law, CPA, insurance)</td><td>Google Search</td><td>Search + LSA where eligible</td><td>Add Microsoft Ads</td><td>Add LinkedIn or YouTube</td></tr>
<tr><td>Fitness and kids’ activities</td><td>Meta</td><td>Meta + Google Search</td><td>Add Nextdoor, EDDM</td><td>Add YouTube</td></tr>
</tbody></table></div>
<p>Why does a restaurant start on Meta and a plumber on Google? Nobody searches “new Thai place” in the same urgent way they search “water heater leaking Spring TX.” The restaurant needs to show up in front of hungry people who didn’t know it existed. The plumber needs to be there the minute the water hits the floor.</p>
<!--fig:radius-->"""),

            ("How much should a small business spend on advertising?", f"""<p>Enough to get a readable result in one channel within about 90 days. Below a certain point you’re not testing anything, you’re just buying noise.</p>
<p>Here’s a worked example using the median benchmarks. Say you spend $1,000 a month on Google Search. At $5.42 a click, that’s about 185 clicks. The {SRC['ws2']} show a median conversion rate of 8.18%, so roughly 15 calls or forms. If you close one in three, that’s five new customers, or about $200 each.</p>
<!--fig:math-->
<p>Is $200 a customer good? Only you know. For a roofer whose average job is $12,000, it’s a bargain. For a sandwich shop, it’s a disaster. Medians also hide wide ranges: the same report puts home improvement at $8.33 a click and legal at $9.87. That’s why we tell owners to work out what one customer is worth before picking a budget. Our guide on {L('/blog/set-a-marketing-budget-small-business/', 'setting a marketing budget')} has the full method, and {L('/blog/google-ads-cost-per-click-houston-benchmarks/', 'Google Ads costs per click in Houston')} goes industry by industry.</p>"""),

            ("How to set up your first Google Search campaign", f"""<p>If the table pointed you to Google Search, here’s a simple first build. In Google Ads, click <b>Create &gt; Campaign</b>, choose the <b>Leads</b> objective, then <b>Search</b> as the campaign type.</p>
<!--fig:setup-->
<p><b>Sample keywords</b> for a Woodlands HVAC company, in phrase match: “ac repair the woodlands,” “ac not cooling,” “hvac repair spring tx,” “ac repair near me.” <b>Negative keywords</b> (searches you don’t want to pay for): jobs, salary, training, school, diy, how to, parts, free. Our {L('/blog/negative-keywords-list-houston-service-businesses/', 'negative keyword list for service businesses')} has a fuller set.</p>
<p><b>Sample ad:</b></p>
<ul>
<li>Headline 1: AC Repair in The Woodlands</li>
<li>Headline 2: Same-Day Service, 7 Days a Week</li>
<li>Headline 3: Upfront Pricing From [your price]</li>
<li>Description: Local, licensed techs serving The Woodlands, Spring and Conroe. Call now or book online in two minutes.</li>
</ul>
<p>Skip Performance Max until you have conversion tracking and some history; we explain why in {L('/blog/performance-max-vs-search-campaigns-local/', 'Performance Max vs Search')}.</p>"""),

            ("What advertising should a small business skip?", f"""<p>A short list of things we’d say no to, at least for now:</p>
<ul>
<li><b>Boosting posts with no goal.</b> The “Boost” button is the fastest way to spend $50 on likes from people three states away. Use Ads Manager and pick a goal.</li>
<li><b>Calls selling “Google listings” or “Google Guaranteed.”</b> Your Business Profile is free. Here’s how to spot {L('/blog/google-business-listing-scam-calls/', 'Google listing scam calls')}.</li>
<li><b>Big annual contracts before you’ve tested.</b> A 12-month billboard or radio package on a $1,500 monthly budget means nothing else gets tested for a year.</li>
<li><b>Ads with no tracking.</b> If you can’t tell which calls came from which ad, you can’t cut what isn’t working.</li>
<li><b>Five channels at once.</b> $300 spread across Google, Meta, Nextdoor, Yelp and TikTok is five experiments too small to read.</li>
</ul>
<!--fig:before-->"""),

            ("How long before you know if an ad is working?", f"""<p>Longer than most owners want, shorter than most agencies say. Here’s the rhythm we use for a new local campaign:</p>
<ul>
<li><b>Week 1:</b> check that it’s spending, that calls and forms are being counted, and that the ads are showing in the right area. Don’t judge results yet.</li>
<li><b>Weeks 2-4:</b> read what people actually searched. In Google Ads that’s <b>Insights and reports &gt; Search terms</b>. Add anything irrelevant as a negative keyword. On Meta, look at cost per result and comments, and swap out any ad nobody engages with.</li>
<li><b>Weeks 5-8:</b> look at cost per lead and, more important, how many leads turned into booked jobs. A cheap lead that never answers the phone isn’t cheap.</li>
<li><b>Weeks 9-12:</b> decide. Keep, fix or cut. If it’s working, raise the budget in steps of about 20% so the platform doesn’t lurch.</li>
</ul>
<p>Two things make this faster. First, enough budget to get real data; ten clicks a week can’t tell you anything. Second, a habit of logging every lead and whether it became a customer, even in a spreadsheet. A Katy dental office and a Conroe roofer can have the same cost per lead and wildly different results once you see who actually booked.</p>
<p>If a campaign is getting clicks but no calls, the problem is usually the landing page, the offer or the phone, not the ads. Our guide to {L('/blog/google-ads-not-converting-clicks-no-calls/', 'Google Ads clicks with no calls')} walks through the fixes, and {L('/blog/measure-marketing-success-metrics/', 'how to measure marketing success')} covers which numbers to watch.</p>"""),

            ("When does it make sense to hire help?", f"""<p>When the time you’d spend learning and adjusting is worth more than the fee, or when you’re spending enough that small mistakes get expensive. In our experience that point arrives somewhere around $1,500 to $3,000 a month in ad spend. Below that, a well-built Search or Meta campaign checked weekly can do fine on its own.</p>
<p>Our {L('/services/search-marketing/', 'search marketing')} and {L('/services/paid-social-advertising/', 'paid social')} teams run these channels for businesses across Houston and The Woodlands. If you tell us what you sell, who buys it and what you can spend, a senior strategist will build a plan that says where your first dollar should go. You can <a href="/contact/">get in touch</a> here.</p>"""),
        ],
        "faq": [
            ("What is the best way to advertise a small business for free?",
             "There's no truly free advertising, but several free tools act like it. A complete Google Business Profile, steady Google reviews, Apple Maps and Bing Places listings, a Nextdoor Business Page and a monthly email to past customers all put you in front of people without ad spend. They cost time. Many businesses should do all of them before paying for any ads."),
            ("Is Facebook or Google better for advertising a small business?",
             "Google is usually better when people search for what you sell at the moment they need it, like repairs, legal help or medical care. Facebook and Instagram are usually better when people don't search for it but want it once they see it, like a new restaurant, a boutique or a fitness class. Many businesses end up running both, but start with whichever fits how customers buy."),
            ("How much does it cost to advertise on Google for a small business?",
             "Google has no minimum spend or monthly fee; you set an average daily budget and pay per click on Search ads. The 2026 WordStream and LocaliQ benchmarks put the median click at $5.42 and the median lead at $66.69, with home improvement and legal running higher. Many local businesses start around $500 to $1,500 a month in ad spend so they get enough data to judge results."),
            ("Where do small businesses advertise the most?",
             "Most small businesses advertise on Google and on Facebook and Instagram, because both let you start with a small budget, target a local area and pay only for clicks or views. Postcards, Nextdoor and Yelp are common for local services. TV, radio and billboards are used less often because the minimum spend and production costs are higher."),
            ("Do newspaper ads still work for small businesses?",
             "They can for specific audiences, such as older residents or a community paper with loyal local readers, but most small businesses get more measurable results from search and social ads. If you try print, use a unique phone number or offer code so you can tell whether it produced customers, and compare that cost against what the same money would bring in on Google or Meta."),
        ],
        "figures": {
            "numbers": {
                "type": "stats",
                "title": "Four numbers to know before you advertise",
                "stats": [["$5.42", "median Google Ads cost per click"], ["$66.69", "median Google Ads cost per lead"], ["71%", "of US adults use Facebook"], ["$0.26", "postage per EDDM postcard"]],
                "note": "Sources: WordStream/LocaliQ 2026, Pew Research Center 2025, USPS",
                "alt": "Stat tiles with Google Ads costs, Facebook reach and postcard postage for advertising a small business in Houston and The Woodlands",
                "caption": "National medians. Your category and city can run well above or below them.",
            },
            "intent": {
                "type": "compare",
                "title": "Interruption ads vs intent ads",
                "left": {"title": "Interruption ads", "items": ["Meta, TikTok, YouTube, billboards", "People weren’t looking for you", "Usually priced per 1,000 views", "Builds demand over time", "Great for food, retail, fitness"]},
                "right": {"title": "Intent ads", "items": ["Google Search, Local Services Ads", "People searched for what you sell", "Priced per click or per lead", "Captures demand that exists", "Great for repairs, legal, medical"]},
                "alt": "Comparison of intent-based and interruption advertising for small businesses in Houston and The Woodlands",
                "caption": "Start on the side that matches how your customers buy.",
            },
            "rank": {
                "type": "bars",
                "title": "Where we’d start for a typical local business",
                "sub": "Our ranking, 10 = start here",
                "items": [["Google Search ads", 10, "10"], ["Local Services Ads", 9, "9"], ["Facebook and Instagram", 9, "9"], ["Retargeting", 7, "7"], ["Nextdoor and EDDM", 6, "6"], ["YouTube and Microsoft Ads", 5, "5"], ["Streaming TV", 3, "3"], ["Billboards and radio", 2, "2"]],
                "highlight": [0, 1, 2],
                "note": "Illustrative example; an opinion score from our experience, not a benchmark",
                "alt": "Bar chart ranking advertising channels for small businesses in Houston and The Woodlands, from Google Search ads to billboards and radio",
                "caption": "A restaurant would swap Meta to the top. A plumber would keep it as is.",
            },
            "radius": {
                "type": "map",
                "title": "Advertise where you can actually serve",
                "sub": "A Woodlands business might target 10 to 20 miles, not all of Houston",
                "highlight": ["The Woodlands", "Spring", "Conroe", "Shenandoah", "Tomball", "Magnolia"],
                "alt": "Map of a 10 to 20 mile ad targeting radius around The Woodlands, Spring, Conroe and Tomball in Greater Houston",
                "caption": "Houston traffic is the real radius. Nobody drives an hour for a haircut.",
            },
            "math": {
                "type": "funnel",
                "title": "What $1,000 in Google Search ads can buy",
                "stages": [["Ad spend", "$1,000"], ["Clicks at $5.42", "~185"], ["Calls and forms at 8.18%", "~15"], ["Customers at 1 in 3", "~5"]],
                "note": "Illustrative example using 2026 WordStream/LocaliQ medians; close rate assumed",
                "alt": "Funnel showing how $1,000 of Google Search ads becomes clicks, leads and customers for a small business in Houston and The Woodlands",
                "caption": "About $200 per customer here. Whether that’s good depends on what a customer is worth to you.",
            },
            "setup": {
                "type": "steps",
                "title": "Your first Google Search campaign",
                "sub": "A simple build for a local business",
                "steps": [["Set up tracking", "Count calls and form fills as conversions before launch."], ["Create the campaign", "Create > Campaign > Leads > Search."], ["Set the area", "Target where you serve, by city or radius."], ["Pick 10-20 keywords", "Specific buying phrases, in phrase or exact match."], ["Add negatives", "Jobs, DIY, free, training, parts."], ["Write 2 ads, check weekly", "Read search terms every week for the first month."]],
                "alt": "Six steps to set up a first Google Search ads campaign for a small business in Houston and The Woodlands",
                "caption": "Tracking comes first. Without it, you’re guessing.",
            },
            "before": {
                "type": "checklist",
                "title": "Before you spend your first ad dollar",
                "items": ["Calls answered or returned within minutes", "Phone number tappable on mobile", "One page per service you advertise", "Google Business Profile complete", "At least a handful of recent reviews", "Call and form tracking set up", "A clear offer in one sentence", "A number for what one customer is worth"],
                "alt": "Checklist of steps to finish before advertising a small business in Houston and The Woodlands",
                "caption": "Ads multiply whatever is already there, including the problems.",
            },
        },
    },

    # ------------------------------------------------------------------ post 3: no money
    {
        "slug": "how-to-market-a-small-business-with-no-money",
        "title": "How to Market a Small Business With No Money",
        "seo_title": "How to Market a Small Business With No Money: 4-Week Plan",
        "desc": "How to market a small business with no money: a four-week, zero-dollar plan with daily tasks, free tools, review scripts and what to do after it works.",
        "category": "Strategy",
        "icons": ["Google Business Profile", "Nextdoor", "Instagram"],
        "art": "b6",
        "hero": "receipt",
        "hero_alt": "Illustration of a receipt for a guide on how to market a small business with no money in Houston and The Woodlands",
        "related": ["google-business-profile-number-one-asset", "complete-guide-google-reviews", "email-marketing-basics"],
        "sections": [
            (None, f"""<p>Say you just opened a two-chair barbershop off FM 2920 in Tomball. Rent is paid, the chairs are in, and the marketing budget is exactly zero. What do you do on Monday?</p>
<p><b>The short answer:</b> you can market a small business with no money by trading time for reach. Claim your free listings on Google, Apple Maps and Bing, ask every customer for a review, show up in the local groups and partnerships where your customers already spend time, and start a simple email or text list. Plan on four to five hours a week.</p>
<p>This page turns that into a four-week challenge. Every task is free. Each week builds on the one before. If you follow it, by day 28 you’ll be easier to find, easier to trust and in contact with every customer you’ve served.</p>
<!--fig:challenge-->"""),

            ("Can you really market a business for free?", f"""<p>Yes, with one honest catch: free marketing costs time, and it’s slower than paid ads. A $500 Google Ads campaign can make the phone ring this week. A complete Business Profile and 25 reviews might take two months to show up in calls. The difference is that the free work keeps paying after you stop doing it. Ads stop the day the card stops.</p>
<p>Think of it like a garden instead of a grocery store. The grocery store is faster. The garden is cheaper and keeps producing, but only if you water it every week.</p>
<p>Three rules for the next four weeks:</p>
<ul>
<li><b>Block the time.</b> Four or five hours a week on the calendar, same days every week.</li>
<li><b>Finish before you start something new.</b> A half-finished profile on six platforms is worse than a finished one on two.</li>
<li><b>Write down where every new customer came from.</b> A notebook by the register is fine.</li>
</ul>"""),

            ("Week 1: get found on Google, Apple Maps and Bing", f"""<p>Most local searches end on a map. This week you make sure you’re on all of them, with the same name, address, phone and hours everywhere.</p>
<p><b>Day 1-2: Google Business Profile.</b> Google says you can manage how your business shows up on Maps and Search at no charge, per {SRC['gbp']}. Search “my business” while signed in to start or claim it. Pick the most specific primary category you can (“Barber shop,” not “Hair salon”), add every service, your hours and at least ten real photos of the shop, your work and your team. If you go to customers, set a service area instead of showing your home address. Our guide to the {L('/blog/google-business-profile-number-one-asset/', 'Business Profile')} goes field by field.</p>
<p><b>Day 3: Apple Maps.</b> Use {SRC['apple']} to claim your location on Maps and add your logo, hours and photos. A lot of iPhone users in The Woodlands and Sugar Land never open Google Maps at all.</p>
<p><b>Day 4: Bing Places.</b> Microsoft relaunched it in late 2025, per {SRC['bing']}. You can import your Google listing, which takes about ten minutes.</p>
<p><b>Day 5: Your website, or a page that stands in for one.</b> If you have a site, make sure your phone number is tappable on a phone and your town is in the first line. If you don’t, your Business Profile is your website for now. That’s fine for the first month.</p>
<p><b>Day 6: Google Search Console.</b> If you do have a website, verify it in Search Console. It’s free and shows which searches already find you. A Tomball shop might learn it gets seen for “barber near 249” and nothing for “kids haircut Tomball,” which tells you what to add to the site and the profile.</p>
<p><b>Day 7: Check your work like a stranger would.</b> On your phone, search what you do plus your town, in Google Maps and Apple Maps. Then search your business name. Is the phone number right? Are the hours right? Is there an old listing from a previous owner at your address? Fix anything wrong now, before reviews start landing on the wrong profile.</p>
<!--fig:week1-->"""),

            ("Week 2: turn happy customers into reviews and referrals", f"""<p>Being on the map isn’t enough if your listing has two reviews from 2023. {SRC['bl']} found that 74% of consumers only care about reviews from the last three months and 68% will only use a business with four stars or more.</p>
<!--fig:reviews-->
<p><b>Day 1: get your review link.</b> On your profile, go to <b>Read Reviews &gt; Get more reviews</b>, per {SRC['revlink']}. Copy the link and save the QR code. Print the QR code and tape it by the register.</p>
<p><b>Day 2: write the ask.</b> Keep it short and personal. A text after the visit works well:</p>
<p><i>“Thanks for coming in today, Chris. If you have 30 seconds, a Google review helps a small shop like ours more than you’d think: [link]. Either way, see you in three weeks.”</i></p>
<p><b>Day 3-7: ask everyone.</b> Not just the customers you think loved it. Google bans offering discounts or freebies for reviews, and {SRC['ftc']} adds its own rules on fake and incentivized reviews. Ask everyone, offer nothing for it and reply to every review you get, good or bad. The {SRC['bl2']} found 89% of consumers expect owners to respond.</p>
<!--fig:askflow-->
<p><b>The referral ask.</b> At the same time, hand every happy customer two business cards: one to keep, one to give away. It’s the oldest trick there is and it still works. Our {L('/blog/complete-guide-google-reviews/', 'complete guide to Google reviews')} has more scripts and handles the bad-review question.</p>"""),

            ("Week 3: show up where your neighbors already are", f"""<p>You can’t afford to build an audience from scratch, so borrow one. This week is about the places in your town where your customers already gather, online and in person.</p>
<p><b>Nextdoor.</b> Set up a free Business Page through {SRC['ndlocal']}. Since Nextdoor’s August 2026 {SRC['ndpromo']}, promotion has to come from that page, not your personal account. Post something useful, not an ad: a “what to check before the first freeze” tip from a plumber or the week’s open slots from a barber.</p>
<p><b>Facebook groups.</b> Most towns around Houston have large community groups for Spring, Cypress, Pearland or Clear Lake. Read each group’s rules first. Many only allow business posts on one day a week. Answer questions well and people will tag you without being asked.</p>
<p><b>One partner.</b> Find a business that serves your customer but doesn’t compete with you. A barber and the coffee shop next door. A dog groomer and a vet. Swap cards, cross-post each other once a month, refer each other honestly.</p>
<p><b>One local event.</b> Chamber mixers, school fairs, farmers markets and church festivals are often free or close to it to attend. Go to one, bring cards and actually talk to people.</p>
<!--fig:local-->
<p><b>Phone video.</b> One 30-second video a week of you doing the work, posted to Instagram, Facebook and your Business Profile. Nobody needs a production. A fade, start to finish, filmed in one take, is plenty. Our {L('/blog/content-marketing-service-businesses/', 'content guide for service businesses')} has more ideas you can film on a phone.</p>"""),

            ("Week 4: start a list and ask for the next visit", f"""<p>Everything so far helps strangers find you. Week four keeps the people you already won from drifting away, which is where free marketing quietly makes the most money.</p>
<p><b>Day 1: pick a free email tool.</b> {SRC['mc']} lists a free plan with up to 250 contacts and 500 sends a month, which is plenty for a new business. Other tools have similar free tiers.</p>
<p><b>Day 2: collect contacts the honest way.</b> Ask at checkout: “Want a text when I have an open slot or a deal?” Write down only the people who say yes. For texting in Texas, read our {L('/blog/sms-marketing-small-business-texas-rules/', 'SMS rules guide')} before sending anything promotional.</p>
<p><b>Day 3: send the first email.</b> Short. Who you are, what’s new, one reason to come back. Per {SRC['canspam']}, include your postal address and an unsubscribe link and honor opt-outs within 10 business days. {L('/blog/email-marketing-basics/', 'Email marketing basics')} has templates.</p>
<p><b>Day 4-5: rebook at checkout.</b> “Same time in three weeks?” is the cheapest marketing ever invented. Track how many people say yes.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Free tool</th><th>What it does for you</th><th>The catch</th></tr></thead>
<tbody>
<tr><td>Google Business Profile</td><td>Shows you on Google Maps and Search</td><td>Needs fresh photos, posts and reviews to stay strong</td></tr>
<tr><td>Apple Business</td><td>Controls your Apple Maps listing</td><td>Separate login and setup from Google</td></tr>
<tr><td>Bing Places</td><td>Bing, Bing Maps and Microsoft Copilot</td><td>Smaller audience than Google</td></tr>
<tr><td>Nextdoor Business Page</td><td>Neighbor recommendations</td><td>Promotion only from the Business Page</td></tr>
<tr><td>Mailchimp free plan</td><td>Email to past customers</td><td>250 contacts, 500 sends a month</td></tr>
<tr><td>Google Search Console</td><td>Shows what searches find your site</td><td>Needs a website to verify</td></tr>
<tr><td>Meta Business Suite</td><td>Schedules Facebook and Instagram posts</td><td>Organic reach is small without ads</td></tr>
</tbody></table></div>"""),

            ("What the four weeks could look like: a worked example", f"""<p>Back to the hypothetical barbershop in Tomball, to make this concrete. None of these numbers are real; they’re here to show how the pieces stack.</p>
<p><b>Week 1.</b> The owner claims the Business Profile, picks “Barber shop,” lists fades, beard trims, kids’ cuts and hot towel shaves, and uploads 14 photos. Apple Maps and Bing take one evening. At the end of the week the shop shows up on the map, but well below three barbers with 200 reviews each.</p>
<p><b>Week 2.</b> Every customer gets the review text. Say 40 people come in and 12 leave a review. That’s 12 more than last week, all with recent dates, which is exactly what searchers look at.</p>
<p><b>Week 3.</b> A Business Page goes up on Nextdoor. The owner posts a short video of a skin fade in the Tomball community Facebook group on the day the group allows business posts, and drops cards at the coffee shop two doors down in exchange for a stack of theirs.</p>
<p><b>Week 4.</b> Every customer is asked “want a text when I have an open slot?” Twenty-five say yes. On a slow Tuesday, one text goes out (“Two open chairs this afternoon”) and four people book.</p>
<p>Nothing dramatic. But by day 28 the shop has a real listing on three maps, a dozen fresh reviews, one partner, a small list and a notebook that shows where each new customer came from. That’s more than plenty of businesses that have been open for five years.</p>"""),

            ("What happens after the four weeks?", f"""<p>The challenge gets everything set up. After that, it turns into a routine of about three hours a week.</p>
<!--fig:routine-->
<p>Keep the notebook going. After 90 days, look at where customers came from. Maybe it’s mostly Google, maybe it’s the coffee shop next door. That tells you where to spend your first marketing dollar, whenever you have one. When that day comes, our guide on {L(ADV, 'how to advertise a small business')} ranks paid channels, and our list of {L(MORE, '21 ways to get more customers')} has more free and low-cost moves.</p>
<p>For more local ideas grouped by budget, see our {L(IDEAS, 'small business marketing ideas for The Woodlands')}. And if you want a second brain on the business side for free, {SRC['score']} offers free, confidential mentoring, and {SRC['sbdc']} offers no-cost advising for businesses in Central and North Harris County.</p>"""),

            ("What can’t free marketing do?", f"""<p>Free marketing has real limits, and it’s better to know them now than to be disappointed in week six.</p>
<!--fig:limits-->
<ul>
<li><b>It can’t make demand appear overnight.</b> If you need 40 new customers by the end of the month, ads are faster.</li>
<li><b>It can’t win a very crowded search on its own.</b> “Personal injury lawyer Houston” is a fight between firms spending serious money. A new practice won’t win the map pack there with reviews alone in the first year.</li>
<li><b>It can’t fix a weak offer.</b> If the price is wrong or the service is ordinary, more visibility just tells more people.</li>
</ul>
<p>When you’re ready to put money behind what’s working, our {L('/services/web-design-seo-pr/', 'web design and SEO team')} and {L('/services/search-marketing/', 'search marketing team')} work with small businesses across Houston and The Woodlands. Tell us about your business and goals and a senior strategist will build a plan that fits what you can spend. You can <a href="/contact/">get in touch</a> whenever you’re ready.</p>"""),
        ],
        "faq": [
            ("How can I promote my business for free on Google?",
             "Create or claim your Google Business Profile, which Google lets you manage at no charge. Choose the most specific category, add every service, your hours and real photos, then ask every customer for a review using the link under Read Reviews and Get more reviews. Post updates or offers on the profile and reply to every review. These steps help you appear in Google Maps results."),
            ("What is the cheapest form of marketing for a small business?",
             "Word of mouth from existing customers is the cheapest, followed closely by Google reviews and your free Business Profile. Asking for referrals, rebooking customers at checkout and emailing past customers cost almost nothing and usually bring in more business than a first round of paid ads. Once those are working, paid channels have a better chance of paying for themselves."),
            ("How do I get my first customers with no marketing budget?",
             "Start with people who already know you: friends, past coworkers and neighbors. Tell them what you do and ask them to tell one person. Claim your free Google, Apple Maps and Bing listings, join local Facebook and Nextdoor groups as a business, and partner with a nearby business that shares your customer. Ask every early customer for a review right away."),
            ("Is social media marketing free for small businesses?",
             "Posting is free, but reach is limited. Facebook and Instagram show your organic posts to a small share of your followers, so free social media works best as proof that you're active and good at what you do, not as your main source of new customers. Short phone videos of your work and helpful posts in local groups tend to get more attention than promotional posts."),
            ("How many hours a week should I spend on marketing?",
             "For a small local business with no budget, four to five hours a week is a realistic starting point while you set things up, dropping to about three hours once the routine is in place. Block the same time slots every week. Consistency matters more than volume: a review request after every visit beats a burst of activity once a quarter."),
        ],
        "figures": {
            "challenge": {
                "type": "stats",
                "title": "The four-week challenge at a glance",
                "stats": [["$0", "in ad spend or software"], ["4-5 hrs", "a week during setup"], ["4 weeks", "to finish the setup"], ["3 hrs", "a week after that"]],
                "note": "Hours are our estimate for a single-location business",
                "alt": "Stat tiles summarizing a zero-budget four-week marketing plan for a small business in Houston and The Woodlands",
                "caption": "Time is the budget. Block it like an appointment.",
            },
            "week1": {
                "type": "checklist",
                "title": "Week 1 checklist: get found",
                "items": ["Claim or create your Google Business Profile", "Pick the most specific primary category", "Add every service and your real hours", "Upload ten or more real photos", "Claim your Apple Maps listing", "Import your listing into Bing Places", "Same name, address and phone everywhere", "Tap-to-call number on your website"],
                "alt": "Week one checklist for free local listings when marketing a small business with no money in Houston and The Woodlands",
                "caption": "Do these once, do them well, and they keep working.",
            },
            "reviews": {
                "type": "columns",
                "title": "What shoppers say about local reviews",
                "sub": "BrightLocal Local Consumer Review Survey 2026, US adults",
                "labels": ["Read reviews", "Expect replies", "Last 3 months", "Need 4+ stars", "Need 20+"],
                "values": [97, 89, 74, 68, 47],
                "highlight": [2],
                "y_label": "% of consumers",
                "note": "Source: BrightLocal 2026. 47% won’t use a business with fewer than 20 reviews",
                "alt": "Column chart of consumer review habits for small businesses marketing with no money in Houston and The Woodlands",
                "caption": "Recency matters as much as count. Ask every week, not once.",
            },
            "local": {
                "type": "map",
                "title": "Free places to show up around Houston",
                "sub": "Community groups, partners and events near your shop",
                "highlight": ["Tomball", "The Woodlands", "Spring", "Cypress", "Pearland", "Clear Lake", "Sugar Land"],
                "alt": "Map of Houston-area towns such as Tomball, The Woodlands, Spring, Cypress and Pearland where small businesses can market for free",
                "caption": "Pick the groups and events inside the area you can serve.",
            },
            "askflow": {
                "type": "funnel",
                "title": "How a review request turns into customers",
                "stages": [["Customer finishes visit", "Same day"], ["Text with review link", "Within hours"], ["Review posted", "Days"], ["You reply", "Within a week"], ["Next searcher trusts you", "Ongoing"]],
                "note": "Illustrative example of the flow",
                "alt": "Funnel showing a review request flow for a small business marketing with no money in Houston and The Woodlands",
                "caption": "Each step is free. Skipping the reply is the most common miss.",
            },
            "routine": {
                "type": "steps",
                "title": "The three-hour weekly routine",
                "sub": "What to keep doing after the challenge",
                "steps": [["Monday, 30 min", "Send review requests from last week’s customers."], ["Tuesday, 30 min", "Reply to every review and message."], ["Wednesday, 45 min", "Film and post one short video."], ["Thursday, 30 min", "Post on your Business Profile and Nextdoor."], ["Friday, 45 min", "Text or email past customers; log new-customer sources."]],
                "alt": "Weekly marketing routine for a small business with no budget in Houston and The Woodlands",
                "caption": "Boring on purpose. The businesses that win on free marketing are the ones that don’t skip weeks.",
            },
            "limits": {
                "type": "compare",
                "title": "What free marketing can and can’t do",
                "left": {"title": "Free marketing can’t", "items": ["Fill your calendar this week", "Win the hardest searches alone", "Fix a weak offer or price", "Reach people far outside your area"]},
                "right": {"title": "Free marketing can", "items": ["Get you on every map", "Build reviews that keep selling", "Bring past customers back", "Show you where to spend first"]},
                "alt": "Comparison of what free marketing can and cannot do for a small business in Houston and The Woodlands",
                "caption": "Use the free work to learn where your first paid dollar should go.",
            },
        },
    },
]
