"""Refresh batch (posts_t_c): three existing thin posts rewritten in place, same slugs.

1. dental-marketing-the-woodlands-houston (cost-per-new-patient guide: channels ranked by what a patient costs)
2. google-business-profile-suspended-reinstatement (crisis playbook: status check, fix, evidence, appeal, aftermath)
3. streaming-tv-ads-worth-it-small-business (verdict scorecard: when CTV is worth it for a Houston business)

Research, dental: WordStream/LocaliQ 2026 Google Ads benchmarks (dentists: 5.66% CTR, $8.00 CPC, 10.67% conversion
rate, $72.97 cost per lead; all-industry $5.42 CPC, $66.69 CPL); BrightLocal Local Consumer Review Survey 2026 (97%
read reviews, 74% care only about the last three months, 47% won't use a business with fewer than 20 reviews, 89%
expect owner responses, 45% use AI tools for local recommendations); HHS OCR resolution agreements with Elite Dental
Associates (Dallas, $10,000) and New Vision Dental (California, $23,000) over review replies; 22 Tex. Admin. Code
108.53 (fee advertising: minimum-fee disclosure, standard fee and cash-only limits on discounts, dates), 108.55
("General Dentist" notation after the name, font at least as large as the largest service), 108.57 (no painless or
superiority claims, testimonials only from patients of record, "Actual results may vary" on before-and-after photos,
no "free" when the fee is built into a companion procedure), 108.59 (website disclosures) via Cornell LII; Google Local
Services Ads category list (Dentist and Orthodontist; no booking leads or pre-badge ads for health care); Google's
guidelines for representing your business (practitioner profiles); ABC13 on Census 2025 estimates (Houston metro up
126,720).
GBP post: Google's appeals help page (appeals tool, "Appeals can only be submitted once," up to 5 business days,
evidence types, statuses); Google's suspended or disabled profiles page (additional review with new evidence,
account restrictions first, reinstating a profile reinstates owners and managers); Google's fake engagement
restrictions page; Google's guidelines for representing your business (names, virtual offices, co-working signage,
service-area businesses, practitioners); Whitespark on unverified vs disabled vs suspended; Search Engine Roundtable on
Google's 2025 Maps safety numbers (292 million reviews, 13 million fake profiles, 79 million edits, April 2026).
CTV post: Nielsen's August 2026 Gauge (streaming 49.6%, cable 18.9%, broadcast 17.5%, YouTube 15.8%, Netflix 7.7%);
Nexstar's KIAH page citing Nielsen (Houston 6th DMA, 2,797,420 TV households); Vibe's local TV cost guide (open-exchange
CTV $15-30 CPM, 18-30% markup, $50/day, $1,400-1,500 four-week flight); AdWave's Q2 2026 CTV CPM roundup (Media
Dynamics streaming upfront $25.90, $30 daily minimum, vendor fee claims); a network self-serve tool's CPM guide ($25-65
entry CPM, $7 floor claim); AdWave's Netflix guide (no self-serve tool, buy through DSPs, ~$30 CPM per Digiday);
Digiday Feb 2025 (Amazon pushed premium streaming CPMs to about $38-40 from Netflix's $60 in 2022); IAB May 2026 video
ad spend report (digital video over $80B, CTV up 11%).
"""

A = lambda url, name: f'<a href="{url}" target="_blank" rel="noopener">{name}</a>'  # noqa: E731
L = lambda href, text: f'<a href="{href}">{text}</a>'  # noqa: E731

SRC = {
    # dental
    "ws": A("https://www.wordstream.com/blog/2026-google-ads-benchmarks", "WordStream and LocaliQ’s 2026 Google Ads benchmarks"),
    "bl": A("https://www.brightlocal.com/research/local-consumer-review-survey/", "BrightLocal’s 2026 Local Consumer Review Survey"),
    "elite": A("https://www.hhs.gov/hipaa/for-professionals/compliance-enforcement/agreements/elite/index.html", "Elite Dental Associates in Dallas"),
    "newvision": A("https://www.hhs.gov/about/news/2022/12/14/hhs-civil-rights-office-enters-settlement-with-dental-practice-over-disclosures-of-patients-protected-health-information.html", "paid $23,000"),
    "tac53": A("https://www.law.cornell.edu/regulations/texas/22-Tex-Admin-Code-SS-108-53", "22 Tex. Admin. Code § 108.53"),
    "tac55": A("https://www.law.cornell.edu/regulations/texas/22-Tex-Admin-Code-SS-108-55", "§ 108.55"),
    "tac57": A("https://www.law.cornell.edu/regulations/texas/22-Tex-Admin-Code-SS-108-57", "§ 108.57"),
    "tac59": A("https://www.law.cornell.edu/regulations/texas/22-Tex-Admin-Code-SS-108-59", "§ 108.59"),
    "lsa": A("https://support.google.com/localservices/answer/6224841?hl=en", "Google’s Local Services Ads category list"),
    "guide": A("https://support.google.com/business/answer/3038177?hl=en", "Google’s guidelines for representing your business"),
    "abc13": A("https://abc13.com/post/houston-area-tops-latest-us-census-growth-estimates-despite-slowing-population-data-shows/18791745/", "ABC13’s report on the Census estimates"),
    # gbp
    "appeal": A("https://support.google.com/business/answer/13597551?hl=en", "Google’s appeals help page"),
    "fix": A("https://support.google.com/business/answer/4569145?hl=en", "Google’s page on suspended and disabled profiles"),
    "fake": A("https://support.google.com/business/answer/14114287?hl=en", "Google’s fake engagement restrictions page"),
    "ws_status": A("https://whitespark.ca/blog/unverified-vs-disabled-vs-suspended-gbps-whats-the-difference/", "Whitespark’s breakdown of the statuses"),
    "ser": A("https://www.seroundtable.com/google-maps-spam-fighting-2025-41176.html", "Search Engine Roundtable’s summary of Google’s 2025 numbers"),
    # ctv
    "gauge": A("https://www.nielsen.com/news-center/2026/tv-viewing-cools-off-in-nielsens-august-gauge-reports-as-sports-take-a-breather-and-school-resumes/", "Nielsen’s August 2026 Gauge"),
    "nexstar": A("https://www.nexstar.tv/stations/kiah-d-5", "Nexstar, citing Nielsen"),
    "vibe": A("https://www.vibe.co/blog/how-to/local-tv-advertising-cost", "Vibe’s local TV cost guide"),
    "adwave": A("https://adwave.com/resources/average-ctv-cpm-q2-2026", "AdWave’s Q2 2026 CTV CPM roundup"),
    "network": A("https://adsmanager.paramount.com/insights/ctv-advertising-cost", "one network’s own self-serve pricing guide"),
    "netflix": A("https://adwave.com/resources/netflix-advertising-small-business", "AdWave’s guide to Netflix for small businesses"),
    "digiday": A("https://digiday.com/media-buying/amazons-impact-on-the-streaming-ad-market-has-opened-ctv-door-to-small-business-advertisers", "Digiday"),
    "iab": A("https://www.iab.com/news/u-s-digital-video-ad-spend-to-surpass-80b-in-2026/", "the IAB’s May 2026 video ad spend report"),
}

DENTAL = "/blog/dental-marketing-the-woodlands-houston/"
GBP = "/blog/google-business-profile-suspended-reinstatement/"
CTV = "/blog/streaming-tv-ads-worth-it-small-business/"

POSTS = [
    # ------------------------------------------------------------------ post 1: dental
    {
        "slug": "dental-marketing-the-woodlands-houston",
        "date": "2026-10-08",
        "modified": "2026-11-28",
        "title": "Dental Marketing in The Woodlands & Houston: What Each New Patient Really Costs",
        "seo_title": "Dental Marketing The Woodlands & Houston: Cost per Patient",
        "desc": "Dental marketing in The Woodlands and Houston, ranked by cost per new patient: Google profiles, reviews, Google Ads, LSA, Texas ad rules and front desk.",
        "category": "Local marketing",
        "icons": ["Google Business Profile", "Google Ads", "Meta"],
        "art": "b1",
        "hero": "medical",
        "hero_alt": "Illustration of a dental practice for dental marketing in The Woodlands and Houston",
        "related": ["orthodontist-marketing-the-woodlands-houston", "hipaa-compliant-marketing-healthcare-houston", "complete-guide-google-reviews"],
        "sections": [
            (None, f"""<p>$72.97. That’s the national average cost per lead for dentists on Google Ads in {SRC['ws']}. It’s a useful number and a misleading one, because a lead is a phone call or a form, and plenty of those never sit in your chair.</p>
<p>The number a practice owner in The Woodlands or Houston should care about is cost per new patient: what you spent on a channel, divided by the people from that channel who showed up and were seen. This guide ranks the channels that way.</p>
<p><b>The short answer:</b> dental marketing in The Woodlands and Houston works best in this order. A complete Google Business Profile for the practice and each dentist, a steady flow of recent reviews, procedure pages for implants, Invisalign and emergencies, then Google Ads and Local Services Ads on those procedures. Fix missed calls first, because that’s usually the cheapest new patient you’ll find.</p>
<p>Everything below is about turning that order into numbers you can check in your own practice management software.</p>"""),

            ("How much does dental marketing cost in The Woodlands and Houston?", f"""<p>A common rule of thumb is 3% to 5% of collections, more when you open a location or add a big-ticket service like full-arch implants. It’s a starting point and nothing more. A practice in a Kingwood strip center with a full schedule needs less than a startup off the Grand Parkway trying to fill two new operatories.</p>
<p>Here’s how we’d think about the split at three stages. The ranges are illustrative, built from what we see local practices spend. They aren’t quotes.</p>
<div class="bp-tbl"><table>
<thead><tr><th>Practice stage</th><th>Illustrative monthly spend</th><th>Where most of it goes</th></tr></thead>
<tbody>
<tr><td>Established, schedule mostly full</td><td>$1,500 to $3,500</td><td>Reviews, Business Profile upkeep, a small Google Ads budget on implants or Invisalign</td></tr>
<tr><td>Growing, open chair time most weeks</td><td>$4,000 to $8,000</td><td>Google Ads by procedure, Local Services Ads, procedure pages, call tracking</td></tr>
<tr><td>New location or startup</td><td>$8,000 to $15,000 for 6 months</td><td>Everything above plus Meta ads in a tight radius, a grand-opening push and heavy review requests</td></tr>
</tbody></table></div>
<p>Ad spend and management fees are separate lines, and agencies quote them differently. Our {L('/blog/digital-marketing-cost-the-woodlands-houston/', 'digital marketing cost guide for The Woodlands and Houston')} breaks down how retainers and percentage-of-spend pricing work. For click prices specifically, see our {L('/blog/google-ads-cost-per-click-houston-benchmarks/', 'Houston cost-per-click benchmarks')}.</p>"""),

            ("What is a new dental patient worth?", f"""<p>You can’t judge a $150 cost per new patient until you know what a new patient brings in. Most practices have the data and never pull it.</p>
<p>Pull two numbers from your practice management software for the last 24 months: average collections per new patient in their first year, and the share of new patients still active after two years. Then split by how they came in, because an emergency patient from a Saturday search and a hygiene patient referred by a neighbor behave differently. Last, set a ceiling: the most you’ll pay to acquire one patient, by procedure.</p>
<p>Say your first-year collections per new patient average $900 and roughly half are still active in year two. A $200 cost per new patient is a good trade. An implant consult that converts to a $4,000 case can carry a much higher acquisition cost, which is why implant keywords are worth paying for even at Houston click prices.</p>
<p>The trap is averaging. A blended cost per patient hides that your Invisalign campaign is great and your general “dentist near me” campaign is losing money. Track by procedure where you can.</p>"""),

            ("Dental marketing channels ranked by cost per new patient", f"""<p>Here’s the order we’d expect for a general or cosmetic practice in Montgomery County or north Harris County. Every practice is different, so treat the chart as a shape to test against your own numbers.</p>
<!--fig:channels-->
<div class="bp-tbl"><table>
<thead><tr><th>Channel</th><th>Why it lands where it does</th><th>What to track</th></tr></thead>
<tbody>
<tr><td>Answering missed calls</td><td>The patient already chose you. You just weren’t there.</td><td>Answer rate, calls returned within 15 minutes</td></tr>
<tr><td>Reviews and Business Profile</td><td>Low cost, compounding, and it decides the map pack</td><td>Calls and direction requests in Business Profile Performance</td></tr>
<tr><td>Patient referrals and reactivation</td><td>Warm people, tiny cost per message</td><td>Referral source field at check-in, reactivated recalls</td></tr>
<tr><td>Google Ads (procedure campaigns)</td><td>High intent, high click cost</td><td>Booked appointments by campaign, not clicks</td></tr>
<tr><td>Local Services Ads</td><td>Pay per lead, leans on reviews</td><td>Lead quality, disputed leads, show rate</td></tr>
<tr><td>Meta ads</td><td>Cheaper reach, colder audience</td><td>Show rate on booked offers, not form count</td></tr>
</tbody></table></div>
<p>Notice that the top three cost almost nothing in media. They cost attention, which is why they get skipped.</p>"""),

            ("Google Business Profile for a dental practice in The Woodlands", f"""<p>Most new patients in The Woodlands, Spring and Conroe find a dentist on the map before they ever see a website. Win the map and the rest gets cheaper.</p>
<ul>
<li><b>Primary category.</b> Dentist, Cosmetic dentist, Pediatric dentist, Emergency dental service or a specialist category, whichever matches the work you most want. Add secondary categories only for services you actually provide.</li>
<li><b>Practitioner profiles.</b> {SRC['guide']} allow individual practitioner profiles at a shared location, titled with the practitioner’s name alone. A practice with three dentists can have a profile for the practice and one for each dentist. Practitioners shouldn’t make separate profiles for each specialization, and support staff shouldn’t have profiles at all.</li>
<li><b>Services and insurance.</b> List implants, Invisalign, crowns, same-day emergencies and sedation, with a sentence each. Say which PPO plans you’re in network with on the site, because people search “dentist that takes Cigna near me.”</li>
<li><b>Hours.</b> Exact, including holiday hours. A Saturday emergency search that shows you closed is a patient gone.</li>
<li><b>Photos.</b> The front door from the parking lot, the team, the operatories. Many offices on Research Forest, Kuykendahl or in Sterling Ridge sit in look-alike medical buildings, and a photo of your suite door saves people a lap.</li>
</ul>
<p>Be careful with edits. Changing the name, address and category in one sitting is a classic way to trigger a review, and practitioner profiles set up the wrong way get flagged as duplicates. If that happens, our {L(GBP, 'guide to getting a suspended Google Business Profile reinstated')} walks through the fix. For the ranking side, see {L('/blog/rank-in-google-map-pack-houston/', 'how to rank in the Houston map pack')}.</p>"""),

            ("How do dentists get more Google reviews without HIPAA trouble?", f"""<p>Reviews decide where patients book. In {SRC['bl']}, 97% of consumers read reviews for local businesses, 74% care only about reviews from the last three months, and 47% won’t use a business with fewer than 20. That last one matters for a new associate’s practitioner profile, which starts at zero.</p>
<p>Asking is the easy part. Send one text after the appointment, while the patient is still in the parking lot, with a direct link to the review form. Have the front desk mention it at checkout in one sentence. Ask everyone, not only the patients who seemed happy, because filtering who gets the link breaks Google’s rules.</p>
<p>Replying is where dental practices get hurt. HHS reached a $10,000 resolution with {SRC['elite']} after the practice disclosed patient information in replies to online reviews. A California practice, New Vision Dental, {SRC['newvision']} to HHS over the same kind of replies, which named patients and mentioned treatment and insurance.</p>
<!--fig:replies-->
<p>The safe reply thanks the reviewer, speaks about the practice’s general policies, and moves anything specific to a phone call. It never confirms the reviewer is a patient. Our {L('/blog/hipaa-compliant-marketing-healthcare-houston/', 'HIPAA-compliant marketing guide')} covers tracking pixels and review replies in more depth, and the {L('/blog/complete-guide-google-reviews/', 'complete guide to Google reviews')} has request templates.</p>"""),

            ("Google Ads for dentists in Houston: procedure campaigns, not “dentist”", f"""<p>Per {SRC['ws']}, dentists average a 5.66% click-through rate, $8.00 per click, a 10.67% conversion rate and $72.97 per lead. The all-industry averages are $5.42 per click and $66.69 per lead, so dental clicks run above average and convert better than most. In our experience, implant and Invisalign terms in Houston’s suburbs price well above that dental average.</p>
<!--fig:bench-->
<p>Build campaigns by procedure, each pointed at its own page:</p>
<ul>
<li><b>Implants:</b> “dental implants The Woodlands,” “all on 4 Houston,” “implant dentist near me,” “missing tooth replacement.”</li>
<li><b>Invisalign and clear aligners:</b> “Invisalign Spring TX,” “clear aligners near me.” Read Align’s trademark rules before you write the ad; our {L('/blog/orthodontist-marketing-the-woodlands-houston/', 'orthodontist marketing post')} covers them.</li>
<li><b>Emergency:</b> “emergency dentist open Saturday,” “tooth pain dentist near me,” “broken tooth dentist Conroe.” Call-focused ads, scheduled only for hours someone answers.</li>
<li><b>Brand:</b> your practice name and dentists’ names, so a competitor or a directory doesn’t sit on top of you.</li>
</ul>
<!--fig:negatives-->
<p>A broad “dentist near me” campaign is where most dental budgets leak. It isn’t useless, but give it a smaller budget and a page that leads with insurance and new-patient availability.</p>
<p>Local Services Ads are worth a test once your reviews are strong. Dentist and Orthodontist are both on {SRC['lsa']}. You pay per lead rather than per click, though booking leads and pre-badge ads aren’t available for health care, so patients reach you by call or message. The {L('/blog/local-services-ads-vs-google-ads-home-services/', 'LSA vs. Google Ads comparison')} explains how the two auctions differ. Our {L('/services/search-marketing/', 'search marketing team')} runs both.</p>"""),

            ("Texas dental advertising rules that touch every ad", f"""<p>The Texas State Board of Dental Examiners rules apply to your website, Google ads, Meta ads and mailers alike. A few lines cause most of the problems we see.</p>
<ul>
<li><b>Prices.</b> Under {SRC['tac53']}, an ad with a price has to say it’s a minimum fee that may increase depending on the treatment, give the dates the price is available, and for a discount, state the standard fee and whether the discount is cash only. “$99 new patient special” alone doesn’t cut it.</li>
<li><b>“Free.”</b> {SRC['tac57']} bars implying a service is free or discounted when its cost is built into a companion procedure. Section 108.53 also bars calling something free when a third-party payor such as Medicaid pays for it.</li>
<li><b>Painless and best.</b> The same rule prohibits claiming dental work without pain or discomfort and implying superiority of your materials or services. “Pain-free implants” and “the best dentist in The Woodlands” are both out.</li>
<li><b>Testimonials and photos.</b> Testimonials have to come from patients of record. Before-and-after photos need written consent and the line “Actual results may vary.”</li>
<li><b>General dentists offering specialty services.</b> Under {SRC['tac55']}, a general dentist advertising specialty services must put “General Dentist” or “General Dentistry” right after the name, in type at least as large as the largest service listed.</li>
<li><b>Website disclosures.</b> {SRC['tac59']} says practice sites should show who owns the site, services, office addresses and contact details, and the licensure and qualifications of the dentists.</li>
</ul>
<p>We’re marketers, so have your attorney or the board’s rules be the final word. But if an ad needs an asterisk to stay true, rewrite the ad.</p>"""),

            ("Where Houston-area patients will actually drive from", f"""<p>Dental is a short-drive business. Patients will cross a freeway for an implant consult and won’t cross the street for a cleaning. Set your ad radius and your area pages by service.</p>
<!--fig:map-->
<p>For a practice near Market Street or Hughes Landing, routine care pulls mostly from The Woodlands and Shenandoah, plus Spring along I-45. Implants and sedation can pull from Conroe, Magnolia and Tomball, especially on the 99 corridor. Draw tighter targeting for hygiene and emergency campaigns and wider for big-ticket ones.</p>
<p>The region keeps adding patients. The Houston metro grew by 126,720 people between July 2024 and July 2025, per {SRC['abc13']}, and much of that growth lands in master-planned communities north and west of the city. A new subdivision means new families picking a dentist from Google Maps in their first month, so a page for each nearby community is worth the hour it takes. Our {L('/blog/power-of-local-landing-pages/', 'local landing pages guide')} shows how to write them without duplicate filler.</p>"""),

            ("The front desk is a marketing channel", f"""<p>Most new patients call. Every unanswered call during lunch or at 4:55 p.m. is someone who searched, picked you over the practice down the road, and then called that practice instead.</p>
<!--fig:phones-->
<p>Run the numbers on one ordinary month. Track calls by source with call tracking, record them (with the disclosure your attorney recommends), and listen to ten new-patient calls a week. You’ll hear the same three problems: hold times, “we’re not taking new patients with that plan” when you are, and no attempt to book on the first call.</p>
<p>Fixes that don’t need more ad money: a callback rule for missed calls within 15 minutes, a script that asks for the appointment before the insurance conversation ends, and online booking for hygiene. Our {L('/blog/call-tracking-which-ads-make-phone-ring/', 'call tracking guide')} covers setup, and {L('/blog/speed-to-lead-response-time-follow-up-crm/', 'speed to lead')} covers web forms that sit overnight.</p>"""),

            ("Meta ads for dentists: when they work", f"""<p>Facebook and Instagram are good at two things for a dental practice: filling a new location’s schedule with a clear offer, and staying in front of people researching Invisalign or implants for months.</p>
<p>They’re bad at finding emergency patients, who search instead of scroll. And lead forms with no friction bring in people who forget they filled them out. Add a qualifying question or two (insurance, the treatment they want), call within five minutes, and judge Meta on show rate. Keep your Meta Pixel off any page where a patient enters health details; the HIPAA guide above explains why. Our {L('/services/paid-social-advertising/', 'paid social team')} sets these up when practices want help.</p>
<p>We’ve worked with Omega Dental Specialists, so we know how differently a specialty practice markets from a general one. Specialists live on referrals from general dentists. Generals live on the map pack and the phone.</p>"""),

            ("A first 90 days for a practice in The Woodlands or Houston", f"""<p>If you’re starting over or switching agencies, this is the order we’d work in.</p>
<!--fig:plan-->
<p>By day 90 you should know your cost per new patient by channel and your first-year value per new patient. Budget decisions get much easier after that. If you want a senior strategist to build the plan around your chairs, payer mix and the neighborhoods you serve, <a href="/contact/">get in touch</a>.</p>"""),
        ],
        "faq": [
            ("How much should a dental practice in The Woodlands spend on marketing?",
             "Many practices budget 3% to 5% of collections, with more for a new location or a push into implants or Invisalign. A better method is to work backward from your first-year value per new patient and your measured cost per new patient by channel. An established practice might spend $1,500 to $3,500 a month, while a startup off the Grand Parkway may need several times that for six months."),
            ("What is a good cost per new patient for a dentist in Houston?",
             "It depends on what the patient is worth. If a new patient brings in about $900 in the first year and half stay active, paying $150 to $250 to acquire one is usually a good trade. Implant and full-arch patients can justify far more. Track it by channel and procedure in your practice management software, because a blended average hides which campaigns lose money."),
            ("Can dentists use Google Local Services Ads in Texas?",
             "Yes. Dentist and Orthodontist are both on Google’s Local Services Ads category list, and you pay per lead rather than per click. Booking leads and pre-badge ads aren’t available for health care categories, so patients reach you by call or message. Strong recent reviews matter a lot for LSA ranking, so build those before you put real money into it."),
            ("Can a dentist advertise free exams or new patient specials in Texas?",
             "Yes, with disclosures. Texas dental board rules say an advertised price must be described as a minimum that may increase with treatment, list the dates it’s available, and for discounts, state the standard fee and whether the discount is cash only. You can’t call a service free if its cost is built into another procedure or paid by a third-party payor like Medicaid."),
            ("How should a dentist respond to a negative Google review?",
             "Reply politely without confirming the person is a patient or mentioning any treatment, appointment or insurance details. Thank them, describe your general policy, and invite them to call the office manager directly. HHS has settled with dental practices, including one in Dallas, over review replies that disclosed patient information. Replying to every review, good or bad, still helps, since most consumers expect owners to respond."),
        ],
        "figures": {
            "channels": {
                "type": "bars",
                "title": "Cost per new patient by channel",
                "sub": "General or cosmetic practice, north Houston suburbs",
                "items": [["Returning missed calls", 15, "$15"], ["Reviews and profile work", 40, "$40"], ["Referrals and reactivation", 60, "$60"], ["Local Services Ads", 160, "$160"], ["Google Ads by procedure", 190, "$190"], ["Meta ads", 230, "$230"]],
                "highlight": [0],
                "note": "Illustrative example. Your numbers will differ; the order is what to test.",
                "alt": "Bar chart of illustrative cost per new dental patient by marketing channel in The Woodlands and Houston",
                "caption": "The cheapest new patients come from fixing what you already have.",
            },
            "replies": {
                "type": "compare",
                "title": "Replying to a dental review",
                "left": {"title": "Risky reply", "items": ["“Sorry your crown felt loose, Maria”", "Mentions the visit date or the dentist", "Corrects the patient’s version of events", "Brings up insurance or billing details", "Argues in public"]},
                "right": {"title": "Safer reply", "items": ["Thanks them for the feedback", "Speaks about general office policy", "Never confirms they’re a patient", "Gives the office manager’s direct line", "Short, calm, same day"]},
                "alt": "Comparison of risky and HIPAA-safer Google review replies for dental practices in The Woodlands and Houston",
                "caption": "Write every reply as if a regulator will read it.",
            },
            "bench": {
                "type": "stats",
                "title": "Google Ads benchmarks for dentists",
                "stats": [["$8.00", "average cost per click"], ["10.67%", "average conversion rate"], ["$72.97", "average cost per lead"], ["5.66%", "average click-through rate"]],
                "note": "Source: WordStream and LocaliQ 2026 Google Ads benchmarks (U.S.)",
                "alt": "Google Ads benchmark stats for dentists in 2026, used for dental marketing budgets in Houston and The Woodlands",
                "caption": f"From {SRC['ws']}. In our experience, Houston implant and Invisalign terms price above these.",
            },
            "negatives": {
                "type": "checklist",
                "title": "Negative keywords for dental Google Ads",
                "sub": "Add before launch, then read search terms weekly",
                "items": ["Jobs: hygienist jobs, dental assistant, hiring, salary", "School: dental school, CE courses, DAT", "DIY: home remedy, how to, pull tooth yourself", "Free clinics if you don’t take Medicaid", "Supplies: dental floss, whitening strips, wholesale", "Insurance plans you don’t accept", "Pet dental if you aren’t a vet", "Mobile dentist if you don’t travel"],
                "alt": "Checklist of negative keywords for dentist Google Ads campaigns in Houston and The Woodlands",
                "caption": "Job seekers alone can eat a surprising share of a small dental budget.",
            },
            "map": {
                "type": "map",
                "title": "How far patients drive, by service",
                "sub": "A practice near The Woodlands Town Center",
                "highlight": ["The Woodlands", "Shenandoah", "Spring", "Conroe", "Magnolia", "Tomball"],
                "note": "Routine care: inner towns. Implants and sedation: the wider ring.",
                "alt": "Map of patient draw areas for a dental practice in The Woodlands, Spring, Conroe, Magnolia and Tomball",
                "caption": "Set ad radius and area pages by service, not one circle for everything.",
            },
            "phones": {
                "type": "funnel",
                "title": "Where new-patient calls leak",
                "stages": [["New-patient calls", "100"], ["Answered live", "72"], ["Insurance question handled", "61"], ["Appointment booked", "44"], ["Showed up", "38"]],
                "note": "Illustrative example",
                "alt": "Funnel of new patient phone calls for a dental practice in The Woodlands and Houston, from calls to booked visits",
                "caption": "Listen to ten calls a week and you’ll find the stage that leaks most.",
            },
            "plan": {
                "type": "steps",
                "title": "First 90 days of dental marketing",
                "steps": [["Days 1-15", "Call tracking, answer-rate baseline, missed-call callback rule."], ["Days 16-30", "Business Profile and practitioner profiles cleaned up; review texts live."], ["Days 31-50", "Procedure pages for implants, Invisalign, emergency; Texas rules check."], ["Days 51-75", "Google Ads by procedure with negatives; LSA test if reviews are strong."], ["Days 76-90", "Cost per new patient by channel; move budget to winners."]],
                "alt": "Timeline of the first 90 days of dental marketing for a practice in The Woodlands or Houston",
                "caption": "Ads come after the phones and the profile, on purpose.",
            },
        },
    },

    # ------------------------------------------------------------------ post 2: GBP suspended
    {
        "slug": "google-business-profile-suspended-reinstatement",
        "date": "2026-10-03",
        "modified": "2026-11-28",
        "title": "Google Business Profile Suspended? How to Get Reinstated (Step by Step, Houston Edition)",
        "seo_title": "Google Business Profile Suspended? How to Fix It",
        "desc": "Google Business Profile suspended? A step-by-step reinstatement playbook for Houston and The Woodlands businesses: diagnose, fix, gather proof, appeal once.",
        "category": "Local SEO",
        "icons": ["Google Business Profile", "Google", "Google Ads"],
        "art": "b3",
        "hero": "shield",
        "hero_alt": "Illustration of a shield for getting a suspended Google Business Profile reinstated in Houston and The Woodlands",
        "related": ["change-business-address-google-without-suspension", "google-business-profile-video-verification", "rank-in-google-map-pack-houston"],
        "sections": [
            (None, f"""<p>First rule: don’t create a new profile. It feels like the fast way back onto the map, and it’s the move most likely to keep you off it. Google’s own instructions say not to create a new Business Profile for the same business.</p>
<p>Second rule: you get one appeal. Per {SRC['appeal']}, “Appeals can only be submitted once.” So the appeal goes in after the fixes and the evidence, never as a first reaction.</p>
<p><b>The short answer:</b> to get a suspended Google Business Profile reinstated, find which guideline you broke, fix the profile and your website so they match your real name and address, gather documents that prove both, then submit one appeal through Google’s appeals tool. Decisions can take up to five business days. If it’s denied, you can ask for another review with new evidence.</p>
<p>This playbook is written for businesses in Houston, The Woodlands, Spring, Conroe and Katy, where we see the same handful of triggers again and again.</p>"""),

            ("Is my Google Business Profile suspended, disabled or just unverified?", f"""<p>The words get used loosely, including by Google. They describe different problems with different fixes, so check which one you have before doing anything.</p>
<div class="bp-tbl"><table>
<thead><tr><th>Status</th><th>What the public sees</th><th>What you can do</th><th>First move</th></tr></thead>
<tbody>
<tr><td>Unverified</td><td>Listing usually still visible</td><td>Can’t reply to reviews, post or add photos</td><td>Re-verify, usually by video</td></tr>
<tr><td>Disabled (soft suspension)</td><td>Listing often still visible, but unmanaged</td><td>Locked out of edits until an appeal succeeds</td><td>Fix the violation, then appeal</td></tr>
<tr><td>Suspended (hard suspension)</td><td>Gone from Search and Maps, reviews and photos too</td><td>Can usually still edit and appeal</td><td>Fix, gather evidence, appeal</td></tr>
<tr><td>Account restricted</td><td>Every profile that account owns can go dark</td><td>Can’t create or claim profiles</td><td>Lift the account restriction first</td></tr>
<tr><td>Fake engagement restriction</td><td>Profile stays up, may show a fake-review warning</td><td>New reviews blocked for a set period</td><td>Stop the review scheme, then appeal</td></tr>
</tbody></table></div>
<p>The first four rows follow {SRC['ws_status']}, which matches what we see in practice. The last comes from {SRC['fake']}, which says Google can block new reviews, unpublish existing ones for a set period, and show customers a warning that fake reviews were removed.</p>
<p>If you only lost verification, skip most of this post and read our {L('/blog/google-business-profile-video-verification/', 'video verification guide')}. If the account itself is restricted, {SRC['fix']} says to lift that restriction from the My accounts page before appealing any profile.</p>"""),

            ("Why did Google suspend my business profile?", f"""<p>Google doesn’t always say. The appeals tool usually shows the decision date, a reason and a link to the policy, which narrows it down. Google’s cleanup is large: it removed more than 13 million fake business profiles in 2025 and blocked or removed over 292 million policy-violating reviews, per {SRC['ser']}. Real businesses get caught in a sweep that size.</p>
<!--fig:triggers-->
<p>Around Houston, a few local versions of these come up again and again.</p>
<ul>
<li><b>Executive suites and virtual offices.</b> There are plenty of shared office buildings along Research Forest, I-45 and the Energy Corridor. {SRC['guide']} say virtual offices aren’t eligible, and a co-working office only qualifies with clear signage. A mailbox suite with a suite number on your profile is a suspension waiting to happen.</li>
<li><b>Home-based contractors showing the address.</b> A roofer in Spring or a pool tech in Cypress who serves customers at their homes should hide the address and set a service area. Google allows one service-area profile per business.</li>
<li><b>City-stuffed names.</b> “Woodlands Plumbing Pros | Spring Conroe Houston” on a business registered as “Ruiz Plumbing LLC.” Google’s rules prohibit unnecessary information in the name.</li>
<li><b>Mailing city mismatches.</b> Parts of The Woodlands carry Spring or Magnolia mailing addresses. That’s fine, as long as the profile, website and documents all use the same version.</li>
<li><b>Practitioner duplicates.</b> Medical and dental offices where a doctor’s profile and the practice profile both use the practice name. Practitioner profiles should carry the practitioner’s name only. Our {L(DENTAL, 'dental marketing guide')} covers the right setup.</li>
</ul>"""),

            ("The first hour: what to do and what to leave alone", f"""<p>A suspension feels like an emergency because it is one. The phone stops ringing from Maps the same day. Even so, nearly every mistake that turns a two-week problem into a two-month one gets made in the first hour.</p>
<!--fig:firsthour-->
<p>Screenshot everything: the notice, the email, the appeals tool status, and your profile as it stood (Google’s cached Maps listing, if you still have it open somewhere). Write down every edit made in the last 30 days and who made it. If an employee or an old agency changed the hours, categories or name last week, that’s probably your answer.</p>
<p>Then check who owns the profile. If the only owner is a former manager’s Gmail, sort that out now, because the appeal has to come from an account with access.</p>
<p>One warning while you’re stressed: Google doesn’t cold-call business owners to sell reinstatement. People who promise a guaranteed fix through “a contact at Google” are selling something else. Our post on {L('/blog/google-business-listing-scam-calls/', 'Google business listing scam calls')} has the scripts to hang up on.</p>"""),

            ("Step 1: Fix the profile before you appeal", f"""<p>Appealing a profile that still breaks the rules wastes your one appeal. Google says it plainly: make sure the profile meets all guidelines first.</p>
<ul>
<li><b>Name.</b> Exactly what’s on your signage, your Texas registration and your invoices. No cities, keywords, phone numbers or taglines.</li>
<li><b>Address.</b> A real location where you meet customers, with permanent signage, staffed during your hours. If you serve customers at their location, hide the address and set a service area.</li>
<li><b>Service area.</b> Towns and ZIP codes you actually serve. A Woodlands-based company claiming Galveston, Sugar Land and Huntsville looks like spam even when it isn’t.</li>
<li><b>Categories.</b> The primary category that describes the business, plus real secondaries.</li>
<li><b>Website and citations.</b> Your site’s footer, contact page and schema should show the same name, address and phone as the profile. So should Yelp, Apple Maps, Bing and your chamber listing.</li>
</ul>
<!--fig:servicearea-->
<p>If the suspension followed a move or a rename, the order of operations matters. Our {L('/blog/change-business-address-google-without-suspension/', 'guide to changing your address without a suspension')} walks through it.</p>"""),

            ("Step 2: Gather evidence that matches the profile exactly", f"""<p>{SRC['appeal']} lists official business registration, a business license, tax certificates and utility bills (electricity, phone, cable, internet) as evidence, and asks that the business name and address match the profile. That last part is where appeals fail.</p>
<div class="bp-tbl"><table>
<thead><tr><th>Evidence</th><th>What it proves</th><th>Houston-area notes</th></tr></thead>
<tbody>
<tr><td>Texas business registration</td><td>The legal name exists</td><td>Certificate of formation for an LLC or corporation, or an assumed name certificate if you trade under a DBA</td></tr>
<tr><td>Business license or permit</td><td>You’re allowed to operate there</td><td>Use what applies to you: a state license (TDLR, TREC, a health board) or a city permit</td></tr>
<tr><td>Utility bill or lease</td><td>You occupy that address</td><td>Business name and full suite number, dated within the last few months</td></tr>
<tr><td>Photos of signage</td><td>The location is real and staffed</td><td>Permanent sign, the suite door, the street-facing view</td></tr>
<tr><td>A short walk-up video</td><td>Same, in one take</td><td>Street sign, building, your sign, opening the door, the workspace</td></tr>
<tr><td>Tax documents or bank statement</td><td>The business operates under that name</td><td>Redact account numbers before uploading</td></tr>
</tbody></table></div>
<p>Match spelling, punctuation and suite format. “Ste. 200” on the lease and “#200” on the profile is the kind of difference a reviewer may notice. If documents and profile disagree, change the profile to match the documents, or get corrected documents.</p>
<p>For service-area businesses, the address on your documents still has to be real, even though it stays hidden on the profile. A wrapped truck or van in the video helps.</p>"""),

            ("Step 3: Submit one appeal through the appeals tool", f"""<p>Google’s appeals help page describes the flow. It doesn’t give a menu path inside the profile dashboard, so start from the appeals tool link on that page or in your notice.</p>
<!--fig:appeal-->
<p>Keep the written explanation short and factual. Three or four sentences: what the business is, where it serves customers, what was wrong and what you changed. Skip the history of your company, the frustration and the claim that a competitor reported you. Even if one did, the reviewer is looking at whether the profile follows the rules today.</p>
<p>Don’t submit multiple appeals for the same issue before you hear back, and don’t edit the profile while the appeal is pending. Both are in Google’s guidance, and both slow things down.</p>"""),

            ("How long does Google Business Profile reinstatement take?", f"""<p>Google says appeal reviews and decisions can take up to five business days. In our experience most land inside that window, and a few take longer when Google asks for more information or a video.</p>
<!--fig:numbers-->
<p>The appeals tool shows one of five statuses: Eligible for appeal, Submitted, Approved, Not Approved, or Can’t be appealed. Check it rather than waiting for an email.</p>
<p>If the answer is Not Approved, {SRC['fix']} says you may request an additional review with evidence that wasn’t in the original appeal. So look hard at what was missing. Usually it’s an address the documents don’t support, a name that still doesn’t match, or a location that doesn’t meet the storefront rules. Fixing those gives you a better shot than sending the same lease again.</p>
<p>Two other routes exist. The Google Business Profile Help Community has volunteer Product Experts who can sometimes flag clear-cut cases. And Google Business Profile support can be contacted from the help center when the appeals tool says there’s nothing to appeal but your profile is still down.</p>"""),

            ("What happens to my reviews and rankings after reinstatement?", f"""<p>Usually the reviews come back with the profile, along with photos. Not always. Whitespark notes reviews may not return even after reinstatement, and Google provides a form to report missing ones. If yours are thin after a week, our post on {L('/blog/why-are-my-google-reviews-disappearing/', 'why Google reviews disappear')} covers the recovery path.</p>
<p>Rankings often take a little while to settle. Expect a few days to a few weeks of wobble while Google re-crawls the profile and your site. Per {SRC['fix']}, reinstating a profile reinstates its owner and managers too, so check that your agency or office manager still has access.</p>
<!--fig:calls-->
<p>Then do the boring part. Log the calls and direction requests you lost during the outage using Business Profile Performance, so you know what a suspension costs. That number is the case for keeping the profile clean.</p>"""),

            ("Should you pay someone to get your profile reinstated?", f"""<p>Sometimes. Most single-location suspensions can be fixed by the owner with this playbook and an afternoon of paperwork. Where outside help earns its fee is the messy cases: a business that moved twice in three years, several locations under one account, an old agency that set up duplicate listings, or a denied appeal where nobody can tell what’s still wrong.</p>
<p>What a good helper does is mostly diagnosis. They compare the profile, the website, the citations and the documents line by line, find the mismatch, and write a short appeal with the right evidence attached. What they can’t do is call a friend at Google. Nobody can promise a result, and anyone who guarantees one or asks for your Google password instead of manager access is a red flag.</p>
<p>Ask how they’ll prove the address, what they’ll change before the appeal, and what happens if it’s denied. If the answers are vague, keep your money.</p>"""),

            ("How to keep a Houston business from getting suspended again", f"""<p>Once you’re back, the goal is to give Google’s systems nothing to flag.</p>
<!--fig:prevent-->
<p>Most repeat suspensions we hear about come from an edit made by someone who didn’t know the history. Write down who’s allowed to change the profile, and make big edits one at a time with a few days between them.</p>
<p>Keep earning reviews the right way: same link to every customer, no discounts or gifts, no filtering. The {L('/blog/fake-reviews-rule-local-businesses/', 'FTC fake reviews rule post')} explains why paying for reviews is now a federal problem as well as a Google one. And keep the profile active, as we cover in {L('/blog/google-business-profile-number-one-asset/', 'why your Google Business Profile is your #1 asset')}.</p>
<p>A suspended profile in Houston’s competitive service categories can cost real money every day it’s down. If you’re stuck on a denied appeal, or you want a senior strategist to look at your profile, site and citations before something trips, <a href="/contact/">get in touch</a>. For businesses already back on the map, our {L('/blog/rank-in-google-map-pack-houston/', 'map pack ranking guide')} picks up from here.</p>"""),
        ],
        "faq": [
            ("How do I get my Google Business Profile reinstated after a suspension?",
             "Fix whatever broke Google’s guidelines first, such as a keyword-stuffed name, a virtual office address or a visible home address for a service-area business. Make your website and citations match. Gather documents that show the same name and address, like a Texas business registration, a utility bill and signage photos. Then submit one appeal through Google’s appeals tool and wait for a decision."),
            ("How many times can I appeal a Google Business Profile suspension?",
             "Google’s help page says appeals can only be submitted once, and you shouldn’t file multiple appeals for the same issue before getting a decision. If your appeal is denied, Google lets you request an additional review, but it has to include evidence that wasn’t in the original appeal. That’s why the first appeal should go in only after the profile is fixed and the documents match."),
            ("Will I lose my Google reviews if my business profile is suspended?",
             "A hard suspension hides the profile, including its reviews and photos, from Google Search and Maps. In most cases they return when the profile is reinstated. Some businesses find reviews missing even after reinstatement, and Google has a form to report that. Creating a new profile instead of appealing usually means starting from zero reviews, and it violates Google’s guidelines."),
            ("Can I use a virtual office or coworking space for my Google Business Profile in Houston?",
             "Not a virtual office. Google’s guidelines say virtual offices aren’t eligible for a Business Profile, and P.O. boxes or remote mailboxes aren’t acceptable addresses. A co-working office can qualify only if it maintains clear signage and you serve customers there during stated hours. If you work from home and visit customers, set up a service-area profile and hide the address."),
            ("How long does it take Google to review a Business Profile appeal?",
             "Google says appeal reviews and decisions can take up to five business days. Track progress in the appeals tool, which shows statuses from Submitted to Approved or Not Approved, instead of waiting for an email. Some cases take longer when Google asks for more proof, such as a verification video. Don’t edit the profile or file a second appeal while you wait."),
        ],
        "figures": {
            "triggers": {
                "type": "checklist",
                "title": "Common suspension triggers",
                "sub": "Check your profile against each one",
                "items": ["Keywords or cities added to the business name", "Virtual office, mailbox or unsigned co-working desk", "Home address shown for a service-area business", "Two profiles for the same location", "Practitioner profile using the practice name", "Name, address or category changed all at once", "Website and profile show different details", "Reviews bought, traded or offered a discount"],
                "alt": "Checklist of common reasons a Google Business Profile gets suspended for Houston and The Woodlands businesses",
                "caption": "Most suspensions trace back to one or two of these.",
            },
            "firsthour": {
                "type": "compare",
                "title": "The first hour after a suspension",
                "left": {"title": "Panic moves", "items": ["Create a new profile", "Appeal immediately, before fixing", "Edit the profile five times", "Pay someone with “a contact at Google”", "File several appeals at once"]},
                "right": {"title": "Moves that work", "items": ["Screenshot the notice and status", "List every recent edit and editor", "Confirm who owns the profile", "Fix the violation first", "Then appeal once, with evidence"]},
                "alt": "Comparison of mistakes and correct steps after a Google Business Profile suspension for a Houston business",
                "caption": "You get one appeal. Spend the first hour preparing it.",
            },
            "servicearea": {
                "type": "map",
                "title": "A believable service area",
                "sub": "Example: a contractor based in The Woodlands",
                "highlight": ["The Woodlands", "Shenandoah", "Spring", "Conroe", "Tomball", "Magnolia", "Kingwood"],
                "note": "Illustrative example. List only areas you actually serve.",
                "alt": "Map of a realistic Google Business Profile service area for a contractor in The Woodlands, Spring and Conroe",
                "caption": "Drive-time realistic beats every town in the Houston metro.",
            },
            "appeal": {
                "type": "steps",
                "title": "Submitting the appeal",
                "sub": "From Google’s appeals tool",
                "steps": [["Open the tool", "Use the appeals link in the notice or Google’s help page."], ["Confirm the account", "Confirm, or Switch account to the profile’s owner."], ["Pick profile and decision", "Select the profile, then the decision you’re appealing."], ["Upload evidence", "Choose file, then a short factual explanation."], ["Submit once", "Tick the box, Submit appeal, then stop editing."]],
                "alt": "Steps to submit a Google Business Profile suspension appeal for a business in Houston or The Woodlands",
                "caption": f"Steps from {SRC['appeal']}.",
            },
            "numbers": {
                "type": "stats",
                "title": "Appeal facts and the size of the sweep",
                "stats": [["Once", "appeals can be submitted"], ["5 days", "up to 5 business days for a decision"], ["13M", "fake profiles removed in 2025"], ["292M", "policy-violating reviews blocked or removed in 2025"]],
                "note": "Sources: Google Business Profile Help; Google via Search Engine Roundtable",
                "alt": "Stats on Google Business Profile appeals and Google Maps spam removals relevant to Houston businesses",
                "caption": "A sweep this big catches some legitimate businesses. The appeal is how you get out of it.",
            },
            "calls": {
                "type": "columns",
                "title": "Weekly calls from Maps around a suspension",
                "sub": "Week 0 is the suspension",
                "labels": ["-2", "-1", "0", "1", "2", "3", "4", "5"],
                "values": [92, 95, 30, 6, 8, 55, 80, 90],
                "highlight": [2, 3, 4],
                "y_label": "Calls",
                "note": "Illustrative example. Your Business Profile Performance report shows your real numbers.",
                "alt": "Column chart of illustrative weekly Google Maps calls before, during and after a Business Profile suspension in Houston",
                "caption": "The recovery depends on how fast and how cleanly the appeal goes in.",
            },
            "prevent": {
                "type": "checklist",
                "title": "Keep the profile out of trouble",
                "items": ["One named person approves profile edits", "Big changes one at a time, days apart", "Real name only, no cities or keywords", "Address matches signage, lease and site", "Service area limited to where you work", "Same review link to every customer", "Owner access on a company account", "Quarterly check of name, hours, categories"],
                "alt": "Checklist to prevent Google Business Profile suspensions for businesses in Houston and The Woodlands",
                "caption": "Most of this is process. None of it costs money.",
            },
        },
    },

    # ------------------------------------------------------------------ post 3: streaming TV
    {
        "slug": "streaming-tv-ads-worth-it-small-business",
        "date": "2026-09-26",
        "modified": "2026-11-28",
        "title": "Is Streaming TV Advertising Worth It for a Houston Business? A Straight Answer",
        "seo_title": "Are Streaming TV (CTV) Ads Worth It in Houston?",
        "desc": "Is streaming TV advertising worth it for a Houston or The Woodlands business? A yes/no scorecard, real 2026 CTV costs, reach math and a 60-day test plan.",
        "category": "Strategy",
        "icons": ["YouTube", "Google Ads", "Google Analytics"],
        "art": "b5",
        "hero": "tv",
        "hero_alt": "Illustration of a television for streaming TV advertising in Houston and The Woodlands",
        "related": ["radio-tv-advertising-cost-houston", "youtube-ads-cost-local-business-houston", "billboard-advertising-cost-houston"],
        "sections": [
            (None, f"""<p>Verdict first: for some Houston businesses, yes. For most small ones running their first ads, not yet.</p>
<p><b>The short answer:</b> streaming TV (CTV) advertising is worth it for a Houston or The Woodlands business that sells something considered at home, already captures demand on Google, can spend roughly $3,000 to $5,000 a month for at least six to eight weeks, and will measure lift by ZIP code. Without those, the money usually does more in search.</p>
<p>That’s a different conclusion from the one sales decks reach, so the rest of this post shows the work: what CTV is, what it costs in 2026, how much reach a local budget buys, and a scorecard you can fill in for your own business in five minutes.</p>"""),

            ("What is streaming TV advertising, and why is everyone selling it?", f"""<p>Connected TV means ads that run on a television through a streaming app: YouTube on the living room TV, Hulu, Peacock, Prime Video, Tubi, Roku’s channels and dozens of others. OTT is the broader term that includes the same streams on phones and laptops. Most of these ads are 15 or 30 seconds, full-screen and not skippable.</p>
<p>The sales pitch rests on real viewing shifts. In {SRC['gauge']}, streaming hit 49.6% of all TV watch time, against 18.9% for cable and 17.5% for broadcast. YouTube alone was 15.8%, a record, and Netflix 7.7%.</p>
<!--fig:gauge-->
<p>Money is following. Per {SRC['iab']}, U.S. digital video ad spend is set to pass $80 billion in 2026, with CTV growing 11%. That growth is why every media rep in Houston now has a streaming product, and why you get three calls a month about it.</p>
<p>The difference that matters for a local business: streaming is bought digitally, so you can target a handful of ZIP codes instead of the whole Houston market, cap how often each household sees the ad, and pay only for impressions served. Broadcast can’t do that.</p>"""),

            ("Is streaming TV advertising worth it? The five-minute scorecard", f"""<p>Give yourself a point for each line that’s true today. Not true next quarter. Today.</p>
<!--fig:scorecard-->
<div class="bp-tbl"><table>
<thead><tr><th>Score</th><th>What it means</th><th>What we’d do</th></tr></thead>
<tbody>
<tr><td>7 to 8</td><td>You’re the business CTV was built for</td><td>Run a 6 to 8 week ZIP-level test with a holdout area</td></tr>
<tr><td>4 to 6</td><td>Close, with one or two gaps</td><td>Fix the gaps first (usually search, reviews or the landing page), then test</td></tr>
<tr><td>0 to 3</td><td>CTV would mostly be expensive awareness</td><td>Put the budget into search, your Business Profile and retargeting</td></tr>
</tbody></table></div>
<p>The two lines people skip are search and measurement. CTV creates interest; someone sees your ad on the couch and Googles you later. If you aren’t showing up for that search, or your site can’t turn the visit into a call, the TV ad is paying to send people to a competitor. Our {L('/blog/small-business-guide-google-ads-2026/', 'small business guide to Google Ads')} covers the search side.</p>"""),

            ("How much do streaming TV ads cost in Houston?", f"""<p>CTV is priced by CPM, the cost per thousand impressions. Prices vary by how you buy.</p>
<!--fig:cpm-->
<ul>
<li><b>Open-exchange programmatic.</b> {SRC['vibe']} puts it at $15 to $30 CPM, plus an 18% to 30% buy-side markup for DSP fees, data and verification.</li>
<li><b>Premium streaming apps.</b> {SRC['digiday']} reported in 2025 that Amazon’s pricing had pulled premium CPMs across Amazon, Netflix and Disney+ to roughly $38 to $40, down from Netflix’s $60 in 2022.</li>
<li><b>Entry-level quotes.</b> {SRC['network']} says CTV typically runs $25 to $65 CPM at entry level, and claims its own tool starts at $7. Treat a vendor’s floor as a floor.</li>
<li><b>National upfront reference.</b> {SRC['adwave']} cites a $25.90 streaming primetime upfront CPM for 2026-27. That’s for national buyers, but it tells you what the inventory is worth.</li>
</ul>
<p>Minimums are low now. Vibe says local streaming starts at $50 a day, about $1,400 to $1,500 for a four-week flight, and AdWave lists $30 daily budgets. Netflix has no self-serve tool for small advertisers, per {SRC['netflix']}; you reach it through a DSP or an agency with one, at around a $30 CPM before targeting fees. YouTube on TV screens you can buy directly in Google Ads, which our {L('/blog/youtube-ads-cost-local-business-houston/', 'YouTube ads cost guide')} covers.</p>
<p>Production is the other line. A clean 30-second spot shot locally costs a few thousand dollars and up; our {L('/blog/video-production-cost-houston/', 'video production cost guide')} has ranges, and the {L('/blog/radio-tv-advertising-cost-houston/', 'Houston radio and TV cost guide')} compares streaming with broadcast and cable rates.</p>"""),

            ("How much reach does a local CTV budget buy?", f"""<p>This is the math reps tend to skip. A $1,500 test sounds affordable until you see what it buys.</p>
<div class="bp-tbl"><table>
<thead><tr><th>Monthly budget</th><th>Impressions at a $35 effective CPM</th><th>Households reached 6 times a month</th><th>What that covers</th></tr></thead>
<tbody>
<tr><td>$1,500</td><td>About 43,000</td><td>About 7,000</td><td>A few neighborhoods, not a town</td></tr>
<tr><td>$3,000</td><td>About 86,000</td><td>About 14,000</td><td>Most of one suburb’s target households</td></tr>
<tr><td>$5,000</td><td>About 143,000</td><td>About 24,000</td><td>Two or three ZIP clusters with real frequency</td></tr>
<tr><td>$10,000</td><td>About 286,000</td><td>About 48,000</td><td>A corridor, like I-45 from Spring to Conroe</td></tr>
</tbody></table></div>
<p>Illustrative math: budget divided by CPM, times 1,000, divided by a frequency of six. Real campaigns won’t hit every household evenly.</p>
<p>For scale, Houston is the sixth-largest TV market in the U.S., with 2,797,420 TV households, per {SRC['nexstar']}. A local CTV campaign reaches a sliver of that, on purpose. The question is whether your sliver is the right one, and whether each household sees the ad often enough to remember it. Spreading $3,000 across all of Harris and Montgomery County buys a lot of single impressions nobody recalls.</p>"""),

            ("Which Houston businesses does streaming TV fit?", f"""<p>CTV works best where the decision happens at home, the ticket is high enough to pay for awareness, and the buyer will search for you by name afterward.</p>
<!--fig:fit-->
<p>A pool builder or remodeler in The Woodlands fits nicely. So does a cosmetic or implant dentist with a strong {L(DENTAL, 'new-patient marketing setup')}, a med spa, a private school before enrollment season, a car dealership, or a restaurant group with several locations. A new plumber with eleven reviews doesn’t fit, nor does a B2B firm whose buyers are 40 people at refineries along the Ship Channel. Those businesses have cheaper, more precise options.</p>
<p>Seasonality helps. Houston has predictable windows: AC and roofing before summer, pools in late winter, hurricane prep in June, holiday retail in November. A six-week CTV flight timed to one of those beats a year of thin spend. Our {L('/blog/houston-marketing-calendar-2027/', 'Houston marketing calendar for 2027')} maps them.</p>"""),

            ("Targeting streaming TV ads by ZIP code around Houston", f"""<p>ZIP-level targeting is the main reason a local business should consider CTV at all. Use it carefully.</p>
<!--fig:map-->
<p>Start from your customer list. Map the last 12 months of customers by ZIP, and pick the ZIPs that produce the most revenue per household. For a business near Hughes Landing, that might be a cluster around The Woodlands, Shenandoah and Spring, with Conroe or Magnolia added for higher-ticket work. Then hold out a comparable ZIP or two that get no CTV, so you have something to compare against.</p>
<p>Three cautions. Household targeting on streaming is based on IP addresses and data partners, so expect some spill outside your lines. Audience add-ons (homeowners, income bands, in-market segments) raise the CPM and shrink the pool, which can push frequency too high on a small budget. And regulated categories have extra limits: housing, employment and credit ads restrict demographic targeting on most platforms, so check before you build a home-builder campaign around age or income.</p>
<p>If you want to reach people at a specific place rather than at home, that’s a different tool. See our {L('/blog/geo-fencing-ads-target-customers-nearby/', 'geo-fencing explainer')}.</p>"""),

            ("Where to buy streaming TV ads as a small business", f"""<p>There are four practical routes for a Houston business in 2026.</p>
<div class="bp-tbl"><table>
<thead><tr><th>Route</th><th>Good for</th><th>Watch out for</th></tr></thead>
<tbody>
<tr><td>Self-serve CTV platforms</td><td>Low minimums, ZIP targeting, quick launch</td><td>Which apps you actually run on; ask for the app-level report</td></tr>
<tr><td>YouTube through Google Ads</td><td>You already run Google Ads; TV screens are a device option</td><td>Mixing TV, mobile and desktop views in one report</td></tr>
<tr><td>Media rep or local cable company</td><td>Bundles with broadcast or cable, hands-on help</td><td>Package minimums, fuzzy reporting, long contracts</td></tr>
<tr><td>Agency with a DSP seat</td><td>Premium apps like Netflix, frequency control across apps</td><td>Fees on top of media; ask for the effective CPM</td></tr>
</tbody></table></div>
<p>Whichever route you pick, ask the same questions: which apps and channels will the ad run on, what’s the effective CPM after every fee, what frequency cap is set, and can you get impressions by ZIP code. If a seller can’t answer the last two, you won’t be able to measure the test.</p>
<p>Fees deserve a hard look. {SRC['adwave']} notes a sponsored industry claim that DSP and SSP fees can take 30% to 50% of spend, while flagging that it comes from a vendor. Even at half that, the gap between quoted and effective CPM is real money. Our {L('/services/ctv-ooh-streaming-radio/', 'CTV, OOH and streaming radio team')} buys this way for clients and shares app-level reports.</p>"""),

            ("Making a streaming TV ad that works on a 65-inch screen", f"""<p>CTV is still TV. People are across the room, often half-watching, sometimes with the sound low. The creative rules are old ones.</p>
<ul>
<li><b>Name and logo in the first three seconds,</b> and again at the end. Assume some viewers look away at second four.</li>
<li><b>One message.</b> Pick the single reason to call you. Five offers on screen read as none.</li>
<li><b>Local and recognizable.</b> Your real team, your trucks, a Woodlands street, a Kingwood kitchen you remodeled. Stock footage of a generic family reads as national and gets ignored.</li>
<li><b>A next step that works from the couch.</b> “Search [your name]” or a short, memorable URL. A QR code can help, held on screen long enough to scan.</li>
<li><b>Audio that carries.</b> Clear voiceover, a line that names you. Plenty of viewers listen more than they watch.</li>
</ul>
<p>Make a :15 and a :30 from the same shoot. The :15 is often the better buy for frequency. Specs vary by platform, so get them before the shoot, not after the edit.</p>"""),

            ("Streaming TV mistakes we see local businesses make", f"""<p>Most failed CTV tests fail for predictable reasons, and none of them are about the medium itself.</p>
<ul>
<li><b>Too wide, too thin.</b> Targeting the whole Houston market on a $2,000 budget, so each household sees the ad once and forgets it.</li>
<li><b>Too short.</b> Two weeks, then a verdict. Awareness builds over a flight, and branded search often lags the first impressions by a week or more.</li>
<li><b>No search behind it.</b> The ad works, people search the name, and a competitor’s ad or a directory sits on top.</li>
<li><b>Judging by clicks.</b> Someone exports a CTR report, sees a fraction of a percent, and kills the campaign.</li>
<li><b>Mystery inventory.</b> Cheap CPMs that turn out to be obscure apps or screensaver placements. Ask for the app list before you pay.</li>
</ul>
<p>Every one of these is fixable before launch, which is the point of the scorecard.</p>"""),

            ("How do you measure streaming TV ads?", f"""<p>Nobody clicks a TV. Measuring CTV by click-through rate will make it look like a failure every time. Measure lift instead: what happened in the ZIP codes that saw the ad, compared with the ones that didn’t and with the weeks before.</p>
<!--fig:lift-->
<p>The signals that move first are branded Google searches (Search Console and your brand campaign in Google Ads), direct website visits from the targeted ZIPs in GA4, and calls from those areas through call tracking. Many CTV platforms also report site visits from exposed households, which is useful as a direction rather than proof.</p>
<p>Set up the baseline before launch: four weeks of branded search, direct traffic and calls by ZIP. Without it, any result is a story. Our {L('/blog/call-tracking-which-ads-make-phone-ring/', 'call tracking guide')} covers the phone side, and {L('/blog/measure-marketing-success-metrics/', 'measuring marketing success')} covers the rest.</p>"""),

            ("A 60-day streaming TV test for a Houston business", f"""<p>If your scorecard came back at 7 or higher, this is the test we’d run.</p>
<!--fig:test-->
<p>At the end, compare branded search, direct visits and calls in the test ZIPs with the holdout ZIPs and the baseline. Lift that clearly beats the holdout means you scale the winning ZIPs and keep the creative fresh. Flat results mean CTV isn’t earning its keep for you yet, and that’s worth knowing for $6,000 instead of $60,000.</p>
<p>Retargeting the people who visited your site after the flight is the cheap follow-through; see {L('/blog/retargeting-explained/', 'retargeting explained')}. And if a billboard is also on your list, our {L('/blog/billboard-advertising-cost-houston/', 'Houston billboard cost guide')} compares the two.</p>
<p>If you want a senior strategist to score your business honestly and plan a ZIP-level test, <a href="/contact/">get in touch</a>.</p>"""),
        ],
        "faq": [
            ("Is streaming TV advertising worth it for a small business in Houston?",
             "It can be, if you sell something people decide on at home, already show up when people search your name, and can fund at least $3,000 to $5,000 a month for six to eight weeks. You also need a way to measure lift by ZIP code. Businesses without those usually get more from Google search ads, a strong Business Profile and retargeting first."),
            ("How much does a streaming TV ad campaign cost in The Woodlands?",
             "Self-serve platforms start around $30 to $50 a day, roughly $1,400 to $1,500 for four weeks. CPMs typically land between $15 and $65 depending on the apps and targeting, plus fees. A useful local test is usually $3,000 to $5,000 a month for six to eight weeks, plus a few thousand dollars to produce a 15- and 30-second spot."),
            ("Can I target streaming TV ads by ZIP code in Houston?",
             "Yes. Most CTV platforms let you target ZIP codes, cities or a radius, and you can stack audience filters like homeowners on top. Targeting relies on IP addresses and data partners, so some ads will reach households just outside your area. Audience add-ons raise the CPM. Housing, employment and credit ads carry demographic targeting limits on most platforms."),
            ("Can a local business advertise on Netflix or Hulu?",
             "Yes, though usually not directly. Netflix has no self-serve tool for small advertisers, so local businesses reach it through a demand-side platform or an agency with one, at about a $30 CPM before targeting fees. Hulu and other apps are available through several self-serve CTV platforms. Ask any seller for an app-level report so you know where your ad actually ran."),
            ("How do I know if my streaming TV ads are working?",
             "Measure lift, not clicks. Before launch, record four weeks of branded Google searches, direct website visits and calls by ZIP code. During the flight, compare the ZIPs that saw the ad with a holdout ZIP that didn’t. Rising branded searches and calls in test areas, beyond the holdout, is the signal. Platform-reported site visits from exposed households are useful as supporting evidence."),
        ],
        "figures": {
            "gauge": {
                "type": "stats",
                "title": "Where U.S. TV time went, August 2026",
                "stats": [["49.6%", "of TV time was streaming"], ["15.8%", "was YouTube alone, a record"], ["18.9%", "was cable"], ["17.5%", "was broadcast"]],
                "note": "Source: Nielsen, The Gauge, August 2026 (released October 2026)",
                "alt": "Nielsen Gauge stats on streaming share of TV viewing, context for streaming TV advertising in Houston",
                "caption": f"From {SRC['gauge']}. Local audiences follow the same pattern.",
            },
            "scorecard": {
                "type": "checklist",
                "title": "The CTV scorecard: one point each",
                "sub": "Count only what’s true today",
                "items": ["People decide on what you sell at home", "A customer is worth $1,000 or more", "You rank or advertise for your own name", "Your site turns visits into calls", "You serve a clear set of ZIP codes", "You can fund 6 to 8 weeks at $3,000+ a month", "You have or can shoot a :15 and :30", "You’ll track branded search and calls by ZIP"],
                "alt": "Scorecard checklist to decide if streaming TV ads are worth it for a business in Houston or The Woodlands",
                "caption": "Seven or eight: test it. Three or fewer: fix search first.",
            },
            "cpm": {
                "type": "bars",
                "title": "What streaming TV costs per thousand",
                "sub": "Published 2025-2026 ranges, midpoints shown",
                "items": [["Open-exchange programmatic", 22.5, "$15-30"], ["National streaming upfront", 25.9, "$25.90"], ["Netflix via a DSP", 30, "~$30"], ["Premium apps (Amazon, Netflix, Disney+)", 39, "$38-40"], ["Entry-level vendor quotes", 45, "$25-65"]],
                "highlight": [0],
                "note": "Sources: Vibe; Media Dynamics via AdWave; AdWave citing Digiday; Digiday; a network self-serve guide. Before fees.",
                "alt": "Bar chart of 2026 streaming TV CPM ranges for local advertisers in Houston and The Woodlands",
                "caption": "Fees sit on top. Always ask for the effective CPM.",
            },
            "fit": {
                "type": "compare",
                "title": "Who streaming TV fits",
                "left": {"title": "Poor fit (for now)", "items": ["New business with few reviews", "Low-ticket, impulse purchase", "Customers spread across Texas", "B2B with a short buyer list", "Budget under $1,500 a month"]},
                "right": {"title": "Good fit", "items": ["Pool, remodel, roofing, HVAC", "Cosmetic dental, med spa, private school", "Multi-location restaurant or dealership", "Clear ZIP-code trade area", "Search already captures demand"]},
                "alt": "Comparison of businesses that are a good and poor fit for streaming TV advertising in Houston and The Woodlands",
                "caption": "High ticket, at-home decisions and a clear trade area.",
            },
            "map": {
                "type": "map",
                "title": "A ZIP-level CTV test north of Houston",
                "sub": "Test ZIPs and a holdout chosen from your customer list",
                "highlight": ["The Woodlands", "Shenandoah", "Spring", "Conroe", "Magnolia"],
                "note": "Illustrative example. Keep a comparable holdout area, such as Tomball, with no CTV.",
                "alt": "Map of an illustrative streaming TV ZIP code test across The Woodlands, Spring, Conroe and Magnolia in Houston",
                "caption": "Choose ZIPs by revenue per household, then hold one out.",
            },
            "lift": {
                "type": "funnel",
                "title": "What to measure, in order",
                "stages": [["Impressions served by ZIP", "Platform"], ["Completed views", "Platform"], ["Branded searches", "Search Console"], ["Direct visits from test ZIPs", "GA4"], ["Calls and bookings", "Call tracking"]],
                "alt": "Funnel of streaming TV ad measurement for a Houston business, from impressions to branded searches and calls",
                "caption": "The bottom two stages are the ones that pay for the test.",
            },
            "test": {
                "type": "steps",
                "title": "A 60-day CTV test",
                "steps": [["Weeks -4 to 0", "Baseline branded search, direct visits and calls by ZIP."], ["Week 0", "Shoot a :15 and :30; pick test and holdout ZIPs."], ["Weeks 1-6", "Run at a frequency cap near 3 a week; brand search on."], ["Weeks 7-8", "Retarget site visitors; keep tracking."], ["Day 60", "Compare test vs. holdout vs. baseline; scale or stop."]],
                "alt": "Steps for a 60-day streaming TV advertising test for a business in Houston or The Woodlands",
                "caption": "Illustrative plan. The holdout ZIP is what makes the result believable.",
            },
        },
    },
]
