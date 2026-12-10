"""Batch 22 (module v_c): three home-services niche playbooks for Houston and The Woodlands. Mosquito control
marketing, gutter installation and cleaning marketing, and home security and smart home installer marketing.

Research, mosquito post: 4 TAC 7.152 via Cornell LII (ads must carry the business name as licensed; no advertising
without a structural license; bans "safe," "non-toxic," "environmentally friendly," "organic," "all natural," implied
government endorsement such as "EPA Approved," and unsubstantiated claims; covers digital media; last amended Jan. 16,
2023); 4 TAC 7.124 (mosquitoes are named in the Pest Control category); TDA structural pest control business page
($300 commercial business license, responsible certified applicator, $500,000 per occurrence / $1,000,000 aggregate
insurance on form ALS-1101); Click2Houston, Feb. 2, 2026 (Harris County Mosquito and Vector Control director: "There
is no end to mosquito season," about 27,500 female mosquitoes trapped in January, illness most common May to October,
West Nile found in a January sample for the first time in the county's 20-year digital record); ABC13, May 19, 2026
(first Texas human West Nile case of 2026 in Harris County; Harris County had 45 human cases in 2024 and 10 in 2025;
Texas had 976 cases in five years); KBTX, Aug. 21, 2026 (first West Nile death of 2026 in Montgomery County; officials
called the season the worst in over two decades); The Woodlands Township mosquito page (the Township does not spray;
Montgomery County Mosquito Abatement 281-364-4203 and Harris County Mosquito and Vector Control 713-440-4800 handle
it); Google Local Services Ads category list (Pest control services listed) and qualification page; Nextdoor Ads
Manager page (Daily Goal, lifetime budgets, image, video, carousel and lead gen ads) and Nextdoor's small-business
ads page (daily budget billed as 30 days up front); Texas State Law Library ("Texas does not have any laws that
regulate auto-renewing contracts"); Jones Day, May 2026 (FTC click-to-cancel rule vacated by the Eighth Circuit in
2025; ANPRM March 2026, comments due April 13, 2026; ROSCA still enforced); The Woodlands Township 2024 Residential
Development Standards (contractor signs only while work is performed, one sign up to 6 square feet, removed within
48 hours).

Research, gutter post: Google Local Services Ads category list (no gutter category as of Dec. 2026; Roofers,
Handyman and Window cleaning services are listed); NOAA 2026 season outlook (June 1 to Nov. 30, peak mid-September
through October); ABC13 Beryl anniversary piece (landfall July 8, 2024; 63 mph gust in Cypress; the May 2024 derecho
brought 60 to 80 mph gusts and two EF1 tornadoes); Texas A&M Plant Clinic (live oaks drop old leaves roughly late
January through February as new leaves emerge); University of Arkansas extension (pines shed older needles every
fall); Texas Property Code 202.007 (HOAs cannot ban rain barrels or rainwater harvesting systems but may regulate
color, front-yard placement, size, type and shielding); The Woodlands Township 2024 Residential Development Standards
(gutters and downspouts compatible with the home's color are pre-approved; runoff can't hurt neighbors' drainage;
max two rainwater barrels, six feet tall; contractor sign rules); Resident.com, Dec. 1, 2026 (Texas doesn't license
general contractors at the state level).

Research, security post: Texas Occupations Code 1702.105 (alarm systems company: sells, installs, services, monitors
or responds to alarm systems; includes wireless electronic access control devices) and 1702.131 (ads must carry the
company name and address as in DPS records); 37 TAC 35.9 (ads must include the company license number; covers any
promotional media including business cards; no state seal or implied DPS endorsement); 37 TAC 35.6 (right to a
written contract, delivered within seven days of request); DPS statutes and rules PDF (1702.286: give occupants
system and false-alarm information and notify the city within 30 days of installation); DPS license changes page
(since Sept. 1, 2019, alarm and security salespeople no longer need individual licenses; pocket cards no longer
issued); DPS fee schedule (alarm systems installer individual license $37); KBTX, June 1, 2017 (Texas AG settlement
with Vivint over door-to-door sales by unregistered salespeople; three-day cancellation right); Security Sales &
Integration, June 2008 (TBFAA warning on summer door-to-door teams and hidden contract terms); FTC Cooling-Off Rule
consumer page ($25 at home, midnight of the third business day, two copies of a cancellation form); Texas State Law
Library (no Texas auto-renewal statute); Jones Day on the FTC ANPRM and ROSCA; Houston Permitting Center residential
burglar alarm permit ($50 a year; false alarm fees from the fourth alarm; revocation after the seventh); Harris County
Sheriff's Office alarm permit application ($40 residential; false alarm fees $100, $200, then $420); Builder via
Zonda, Nov. 12, 2026 (Houston 34,996 starts in the four quarters through Q3 2026, down 8%, second behind Dallas);
Google LSA category list (Home security listed, no smart home category) and screening page; The Woodlands Township
2024 Residential Development Standards (low-voltage alarms and cameras need no approval; hard-wiring to house power
does). Meta and Google ad-policy specifics for security products were not needed and are not stated.
"""

A = lambda url, name: f'<a href="{url}" target="_blank" rel="noopener">{name}</a>'  # noqa: E731

SRC = {
    # mosquito post
    "tac7152": A("https://www.law.cornell.edu/regulations/texas/4-Tex-Admin-Code-SS-7-152", "4 TAC 7.152"),
    "tac7124": A("https://www.law.cornell.edu/regulations/texas/4-Tex-Admin-Code-SS-7-124", "4 TAC 7.124"),
    "tdabiz": A("https://texasagriculture.gov/RegulatoryPrograms/Pesticides/StructuralPestControlService/StructuralPestControlBusiness.aspx", "the Texas Department of Agriculture’s business license page"),
    "hcmvc": A("https://www.click2houston.com/news/local/2026/02/02/why-recent-cold-snaps-wont-end-mosquito-season-in-harris-county/", "Click2Houston"),
    "wnv26": A("https://abc13.com/post/first-west-nile-case-texas-2026-confirmed-harris-county-dshs-says/19131616/", "ABC13"),
    "mcdeath": A("https://www.kbtx.com/2026/08/21/first-west-nile-virus-death-2026-confirmed-montgomery-county/", "KBTX"),
    "twpspray": A("https://www.thewoodlandstownship-tx.gov/Community/County-Services/Mosquito-Spraying", "The Woodlands Township"),
    "lsacats": A("https://support.google.com/localservices/answer/6224841?hl=en", "Google’s Local Services Ads category list"),
    "lsascreen": A("https://support.google.com/localservices/answer/6230381?hl=en", "Google’s screening page"),
    "ndnam": A("https://business.nextdoor.com/en-us/advertise-with-nam-2026", "Nextdoor’s Ads Manager page"),
    "ndsmb": A("https://business.nextdoor.com/en-us/local/advertise-with-nextdoor-ads-v4-naccta-nb-5pday-qc", "Nextdoor’s small-business ads page"),
    "sll": A("https://sll.texas.gov/faqs/auto-renewing-contracts/", "the Texas State Law Library"),
    "ftcneg": A("https://www.jonesday.com/de/insights/2026/05/ftc-revives-clicktocancel-rule-new-risks-for-subscription-businesses", "Jones Day’s summary of the FTC’s 2026 rulemaking"),
    "twpstd": A("https://www.thewoodlandstownship-tx.gov/files/sharedassets/main/v/2/covenant-administration/documents/2024-residential-standards-recorded-12-10-2024.pdf", "The Woodlands Township’s residential standards"),
    # gutter post
    "noaa": A("https://www.noaa.gov/news-release/noaa-predicts-below-normal-2026-atlantic-hurricane-season", "NOAA"),
    "beryl": A("https://abc13.com/post/hurricane-beryl-anniversary-looking-back-wind-damage-lessons-learned-1-year-storm/17118713/", "ABC13"),
    "liveoak": A("https://plantclinic.tamu.edu/factsheets/live-oak", "the Texas A&amp;M Plant Clinic"),
    "pines": A("https://uaex.uada.edu/media-resources/news/2023/september/09-13-2023-ark-pines-fall.aspx", "University of Arkansas extension foresters"),
    "prop202": A("https://texas.public.law/statutes/tex._prop._code_section_202.007", "Texas Property Code 202.007"),
    "nogc": A("https://resident.com/home-and-living-resources/2026/12/01/texas-doesnt-license-general-contractors-how-to-vet-one-before-you-build-a-new-home", "Texas doesn’t license general contractors"),
    # security post
    "oc105": A("https://texas.public.law/statutes/tex._occ._code_section_1702.105", "Occupations Code 1702.105"),
    "oc131": A("https://texas.public.law/statutes/tex._occ._code_section_1702.131", "Occupations Code 1702.131"),
    "tac359": A("https://www.law.cornell.edu/regulations/texas/37-Tex-Admin-Code-SS-35-9", "37 TAC 35.9"),
    "tac356": A("https://www.law.cornell.edu/regulations/texas/37-Tex-Admin-Code-SS-35-6", "37 TAC 35.6"),
    "psbrules": A("https://www.dps.texas.gov/sites/default/files/documents/rsd/psb/docs/statutesrules.pdf", "the DPS statutes and rules book"),
    "dps2019": A("https://www.dps.texas.gov/section/private-security/license-changes-effective-09012019", "DPS’s license changes page"),
    "dpsfees": A("https://www.dps.texas.gov/RSD/PSB/docs/FeeSchedule.pdf", "DPS’s fee schedule"),
    "agvivint": A("https://www.kbtx.com/content/news/AG-warns-Texans-of-door-to-door-alarm-systems-sales-tactics-425835604.html", "KBTX"),
    "tbfaa": A("https://www.securitysales.com/news/tbfaa-warns-of-unlicensed-door-to-door-alarm-sales/", "Security Sales &amp; Integration"),
    "cooloff": A("https://consumer.ftc.gov/articles/buyers-remorse-ftcs-cooling-rule-may-help", "the FTC’s Cooling-Off Rule"),
    "houpermit": A("https://www.houstonpermittingcenter.org/araba1001", "the Houston Permitting Center"),
    "hcso": A("https://harriscountyso.org/Documents/Services/Harris%20County%20Alarm%20Detail%20Application_Rev.pdf", "the Harris County Sheriff’s Office permit form"),
    "zonda": A("https://www.builderonline.com/?p=178363", "Zonda data reported by Builder"),
}

L = lambda href, text: f'<a href="{href}">{text}</a>'  # noqa: E731

POSTS = [
    # ------------------------------------------------------------------ post 1: mosquito control
    {
        "slug": "mosquito-control-marketing-the-woodlands-houston",
        "title": "Mosquito Control Marketing in The Woodlands and Houston",
        "seo_title": "Mosquito Control Marketing: The Woodlands & Houston",
        "desc": "How mosquito control companies in The Woodlands and Houston sell recurring plans: season timing, TDA ad rules, Nextdoor, street clusters and Google Ads.",
        "category": "Local marketing",
        "icons": ["Google Ads", "Nextdoor", "Google Business Profile"],
        "art": "b2",
        "hero": "pest",
        "hero_alt": "Illustration of pest control for mosquito control marketing in The Woodlands and Houston",
        "related": ["how-to-get-more-pest-control-customers-houston", "pest-control-google-ads-guide", "maintenance-plan-membership-marketing-home-services"],
        "sections": [
            (None, f"""<p>27,500. That’s roughly how many female mosquitoes Harris County’s traps caught in <i>January</i> 2026, per {SRC['hcmvc']}. The county’s mosquito control director put it bluntly in the same story: “There is no end to mosquito season.”</p>
<p>That number is the whole business case for a mosquito control company in Houston. You aren’t selling a spray. You’re selling a subscription in a place where the product never goes out of season, to homeowners who mostly think about mosquitoes from May to September.</p>
<p><b>The short answer:</b> mosquito control companies in The Woodlands and Houston grow fastest by selling recurring season plans in February and March, before the first bad weekend, then filling routes street by street with neighbor referrals and Nextdoor. Google Ads catches the urgent searches. Every ad has to follow the Texas Department of Agriculture’s advertising rule, which bans words like “safe” and “natural.”</p>
<!--fig:numbers-->
<p>This post is about mosquito work specifically. If you run a general pest company and want the full-year picture (termites, rodents, roaches), our guide to {L('/blog/how-to-get-more-pest-control-customers-houston/', 'getting more pest control customers in Houston')} covers it, and the campaign mechanics are in our {L('/blog/pest-control-google-ads-guide/', 'pest control Google Ads guide')}. We’ll link to both instead of repeating them.</p>"""),

            ("How long is mosquito season in Houston and The Woodlands?", f"""<p>Biologically, all year. Commercially, about nine months, with a hard peak in summer.</p>
<p>Harris County’s own experts say freezes are usually too short to kill the population, and that it would take a week or more of hard freeze to make a real dent, per {SRC['hcmvc']}. Mosquito-borne illness is most common from May through October, but cases are showing up later in the year, and the county found West Nile in a January sample for the first time in its 20-year digital record.</p>
<p>2026 was a rough year. The first human West Nile case in Texas this year was a Harris County resident, confirmed in May, per {SRC['wnv26']}. Harris County had 45 human cases in 2024 and 10 in 2025. In August, Montgomery County confirmed its first West Nile death of 2026, and local officials called it the worst season in more than two decades, per {SRC['mcdeath']}.</p>
<p>What that means for marketing is that demand doesn’t follow the mosquitoes. It follows the homeowner’s attention. Searches climb on the first warm weekend of spring, jump after heavy rain, and spike again whenever West Nile makes the evening news. They fade in October even though the bugs don’t.</p>
<!--fig:season-->
<p>So the calendar we’d run looks like this. February and March are for selling plans to people who remember last summer. April through September is for catching urgent searches and filling routes. October and November are for renewals and fall event sprays (Halloween parties, Thanksgiving in the backyard). December and January are for retention and planning.</p>"""),

            ("What Texas rules apply to mosquito control advertising?", f"""<p>Mosquitoes are named in the Pest Control license category under {SRC['tac7124']}, so a company spraying yards for hire needs a structural pest control business license from the Texas Department of Agriculture. The commercial license costs $300, needs a responsible certified applicator and requires at least $500,000 per occurrence and $1,000,000 aggregate in insurance, per {SRC['tdabiz']}. You can’t advertise structural pest control services without that license at all.</p>
<p>The advertising rule itself is {SRC['tac7152']}. It covers digital ads, recorded phone messages and anything else aimed at the public. Every ad has to carry your business name exactly as it appears on the license. And it bans a list of claims that mosquito companies love to use.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Claim you see in mosquito ads</th><th>Allowed under 4 TAC 7.152?</th><th>Say this instead</th></tr></thead>
<tbody>
<tr><td>“Safe for kids and pets”</td><td>No. Safety claims are banned, even with “when used as directed”</td><td>“We explain re-entry times before every visit”</td></tr>
<tr><td>“All natural” or “organic”</td><td>No</td><td>Name the product type truthfully and offer the label on request</td></tr>
<tr><td>“Eco-friendly” or “environmentally friendly”</td><td>No</td><td>Describe what you do: “We treat breeding spots and resting areas”</td></tr>
<tr><td>“EPA approved”</td><td>No. Implies government endorsement</td><td>Leave it out</td></tr>
<tr><td>“Prevents West Nile”</td><td>Only if you can back it up, and you can’t</td><td>“Fewer mosquitoes in your yard between visits”</td></tr>
<tr><td>“Free re-service between visits”</td><td>Yes, if you actually do it</td><td>Put the terms on the landing page</td></tr>
</tbody></table></div>
<p>The “natural” one stings, because a lot of companies sell botanical product lines and homeowners ask for them. You can tell a customer which product you use. You can’t turn it into a safety or environmental promise in an ad. When in doubt, describe the service, not the chemistry. This isn’t legal advice; your TDA rep or attorney gets the final word.</p>"""),

            ("Don’t compete with the county. Explain the difference.", f"""<p>Homeowners regularly ask why they’d pay for something the county already does. It’s a fair question, and your marketing should answer it calmly.</p>
<p>In The Woodlands, the Township itself doesn’t spray for mosquitoes. Control is handled by whichever county your address is in: Montgomery County Mosquito Abatement for most of the Township, Harris County Mosquito and Vector Control for the Harris County side, per {SRC['twpspray']}. The counties run surveillance and larviciding and spray when needed.</p>
<p>That’s public health work at neighborhood scale. What you sell is different: your crew walks one yard, finds the clogged gutter and the plant saucers holding water, treats the shady spots under decks and shrubs where adult mosquitoes rest, and comes back every few weeks. Say that. It’s true, and it doesn’t pick a fight with the county.</p>
<p>Two things to avoid. First, anything that implies the county endorses you. 4 TAC 7.152 bans implied government endorsement, so “county-recommended” or “approved by the health department” is out. Second, panic. When a positive West Nile sample hits the news in Spring or Kingwood, it’s fine to run more budget. It isn’t fine to run ads that read like a health alert. Point people to the county’s line for public spraying questions and offer your service for their yard. That reads as a local business that knows the area, which is what you want.</p>"""),

            ("How to sell recurring mosquito plans instead of one-time sprays", f"""<p>The money in mosquito control is the season plan. A one-time spray before a backyard party is a fine way to meet a customer, but it’s a bad business if that’s all you sell.</p>
<!--fig:plans-->
<p>A few things we’d build into the offer and the marketing around it:</p>
<ul>
<li><b>Name the visit interval.</b> Most residential programs run on a fixed cycle of a few weeks. Put the number on the page so the customer knows what they’re buying.</li>
<li><b>Price per visit and per season.</b> Show “[your price] per visit” and “[your price] for the season” side by side. Seasonal prepay should be the obvious deal.</li>
<li><b>Bundle the event spray.</b> Plan members get the pre-party treatment included or discounted. That turns your one-time customers into an upsell path.</li>
<li><b>Re-service promise, in writing.</b> If mosquitoes come back between visits and you’ll return, say so and define it.</li>
<li><b>Easy pause and cancel.</b> More on that below. It sells more plans than it loses.</li>
</ul>
<p>The general mechanics of selling service plans (pricing tiers, payment cadence, renewal emails) are in our post on {L('/blog/maintenance-plan-membership-marketing-home-services/', 'maintenance plan marketing for home services')}. For mosquito companies the twist is the season: your renewal email goes out in late winter, not on the signup anniversary.</p>
<h3>Auto-renewal: Texas law is thin, so be clearer than required</h3>
<p>Texas has no general statute regulating auto-renewing consumer contracts, per {SRC['sll']}. At the federal level, the FTC’s 2024 click-to-cancel rule was vacated by the Eighth Circuit in 2025, and the agency restarted rulemaking in March 2026, per {SRC['ftcneg']}. The FTC still enforces ROSCA against online signups that hide terms or make canceling hard.</p>
<p>Our advice is simple. Say “renews each spring unless you cancel” next to the price. Send a reminder before the first renewal charge. Let people cancel the way they signed up. A mosquito customer who felt trapped writes the kind of Nextdoor post that costs you a whole subdivision.</p>"""),

            ("Neighborhood marketing: routes, referrals and Nextdoor", f"""<p>Mosquito control is a density business. Ten customers on one street in Alden Bridge are worth a lot more than ten customers scattered from Magnolia to Humble, because the truck drives less and the crew finishes earlier. Your marketing should chase density on purpose.</p>
<!--fig:map-->
<p><b>Street clusters.</b> After every first visit, leave a door hanger at the two houses on each side and the three across the street. Offer a neighbor rate when three or more homes on a street sign up. Mosquitoes don’t respect fences, and homeowners know it, which makes this an easy pitch.</p>
<p><b>Yard signs, carefully.</b> In The Woodlands, contractor signs are allowed only while work is being performed at the site, one sign of up to six square feet, removed within 48 hours after the work is done, per {SRC['twpstd']}. A recurring service doesn’t get a permanent sign. Put it out on visit day and pick it up. Other HOAs in Spring, Cypress and Kingwood have their own rules; our post on {L('/blog/business-sign-rules-the-woodlands-houston/', 'business sign rules in The Woodlands and Houston')} covers the basics.</p>
<p><b>Nextdoor.</b> This is where mosquito complaints actually get posted, usually as “who do you use for mosquitoes?” Claim your free business page and ask happy customers to recommend you there. For paid reach, Nextdoor’s Ads Manager supports image, video, carousel and lead gen ads, with a daily goal or a lifetime budget, per {SRC['ndnam']}. On the small-business self-serve product, Nextdoor bills your daily budget times 30 up front once the ad is approved, per {SRC['ndsmb']}, so start small. We wrote a full breakdown of {L('/blog/is-nextdoor-advertising-worth-it/', 'whether Nextdoor advertising is worth it')}.</p>
<p>One etiquette rule: answer recommendation threads as a business only when someone asks, and keep it short. A wall of promotional comments gets you muted fast.</p>"""),

            ("Google Ads and Local Services Ads for mosquito searches", f"""<p>Search catches the homeowner who has already been bitten. Our {L('/blog/pest-control-google-ads-guide/', 'pest control Google Ads guide')} covers structure and bidding; here’s what’s specific to mosquitoes.</p>
<p><b>Keywords worth bidding on:</b> “mosquito control the woodlands,” “mosquito spraying near me,” “yard mosquito treatment spring tx,” “mosquito service cypress,” “backyard mosquito spray before party,” “mosquito misting system houston” (if you install them).</p>
<p><b>Negatives to add on day one:</b> repellent, spray bottle, bug zapper, trap, DIY, home depot, lowes, county, city of houston, west nile symptoms, bite, itch, jobs, salary, license exam, how to become. Keep them in a shared exclusion list (in Google Ads, Tools, then Shared library, then Exclusion lists) so every campaign uses the same one.</p>
<p><b>Sample ad copy</b> (it follows 4 TAC 7.152 because it makes no safety or environmental claims and you’d include your licensed business name):</p>
<ul>
<li>Headline: Mosquito Service in The Woodlands</li>
<li>Headline: Season Plans, Visits Every 3 Weeks</li>
<li>Headline: TDA Licensed, Locally Owned</li>
<li>Description: We treat the shady spots and standing water where mosquitoes breed. Re-service between visits. Book online in two minutes.</li>
</ul>
<p><b>Local Services Ads.</b> “Pest control services” is on {SRC['lsacats']}, and Google verifies state licenses and runs background checks for providers, per {SRC['lsascreen']}. LSA tends to bring the urgent one-time job; search ads and your landing page are where you sell the plan. We compared the two in {L('/blog/local-services-ads-vs-google-ads-home-services/', 'Local Services Ads vs. Google Ads')}.</p>
<p><b>Budget.</b> In accounts we’ve run for home services, a single-area mosquito search campaign in peak season usually needs somewhere around $1,500 to $4,000 a month to produce steady calls, with less in the shoulder months. Treat that as a starting range, not a benchmark; your cost per click depends on how many companies are fighting over your ZIP codes.</p>
<!--fig:budget-->"""),

            ("Google Business Profile, reviews and the speed problem", f"""<p>In mosquito season, the first company that calls back usually wins the job. Someone who was eaten alive on their patio last night submits three web forms at 7 a.m. Our post on {L('/blog/speed-to-lead-response-time-follow-up-crm/', 'speed to lead')} has the numbers and the setup; for a mosquito company, the minimum is an instant text reply and a callback within the hour.</p>
<p>Your Business Profile should list mosquito control as its own service, with a description, and your photos should show your crew, your trucks and real yards around The Woodlands, not stock photos of a mosquito under a microscope. Add service areas that match your routes, not every town in Greater Houston.</p>
<p>Reviews matter more here than in most trades, because the customer can’t see the work. Ask after the third visit, not the first: by then they’ve had an evening outside without getting bitten, and that’s what they’ll write about. Our {L('/blog/complete-guide-google-reviews/', 'complete guide to Google reviews')} covers the ask and the follow-up.</p>
<!--fig:mistakes-->"""),

            ("A first-season plan for a mosquito control company", f"""<p>Here’s how we’d sequence the first season if a Houston-area mosquito company handed us a blank slate in January.</p>
<!--fig:plan90-->
<p>What to track: plan signups (not just leads), cost per signed plan by channel, the share of one-time customers who convert to a plan, renewal rate in the following spring, and customers per route mile. That last one doesn’t show up in any ad dashboard, but it’s the number that decides whether your trucks make money.</p>
<p>Our {L('/services/search-marketing/', 'search marketing team')} builds the Google side and our {L('/services/paid-social-advertising/', 'paid social team')} handles Nextdoor and Meta. Tell us about your routes, your service areas and how many plans you want to sell next season, and a senior strategist will build a plan around it. If that sounds useful, <a href="/contact/">get in touch</a>.</p>"""),
        ],
        "faq": [
            ("How much does mosquito control cost per month in The Woodlands?",
             "Most residential mosquito programs in the Houston area are priced per visit on a cycle of a few weeks, with a discount for prepaying the season. Prices depend on yard size, tree cover and whether you add misting or event sprays, so get quotes from two or three licensed companies. For a business setting prices, show both the per-visit price and the season price on your page."),
            ("Do I need a license to spray for mosquitoes in Texas?",
             "Yes. Mosquitoes fall under the Pest Control category of the Texas Department of Agriculture’s structural pest control licensing. A company spraying yards for hire needs a commercial business license, a responsible certified applicator and the required insurance. Texas rules also say you can’t advertise structural pest control services without a license, and every ad must show the business name exactly as licensed."),
            ("Can a mosquito company say its spray is safe for pets in Texas?",
             "No. The Texas Department of Agriculture’s advertising rule bans safety claims such as safe, harmless or non-toxic to humans and pets, even with the words when used as directed. It also bans claims like organic, all natural and environmentally friendly. Companies can explain re-entry times and share product labels with customers, but those claims can’t appear in advertising."),
            ("Does Montgomery County spray for mosquitoes in The Woodlands?",
             "Yes. The Woodlands Township does not spray for mosquitoes itself. Mosquito control is handled by the county based on your address: Montgomery County Mosquito Abatement for most of the Township and Harris County Mosquito and Vector Control for the Harris County portion. The counties run surveillance and larviciding and spray when needed. Private companies treat individual yards on a regular schedule."),
            ("When should a mosquito control company start advertising in Houston?",
             "Start selling season plans in February and early March, before the first warm weekend, when homeowners still remember last summer and you can fill routes ahead of the rush. Keep search ads running from April through October for urgent calls, and send renewal reminders in late winter. Mosquitoes stay active in Harris County year-round, so a small budget in winter can still pay off."),
        ],
        "figures": {
            "numbers": {
                "type": "stats",
                "title": "Houston’s mosquito year in four numbers",
                "stats": [["27,500", "Female mosquitoes trapped in Harris County in January 2026"], ["May-Oct", "When mosquito-borne illness is most common"], ["45", "Human West Nile cases in Harris County in 2024"], ["20+ yrs", "Montgomery County’s 2026 season, worst in two decades"]],
                "note": "Sources: Click2Houston, ABC13, KBTX",
                "alt": "Mosquito season statistics for Houston and The Woodlands mosquito control marketing: January trap counts, peak months and West Nile cases",
                "caption": "The bugs never fully leave. Homeowner attention does, and that’s what your calendar follows.",
            },
            "season": {
                "type": "columns",
                "title": "When homeowners think about mosquitoes",
                "sub": "Relative demand for mosquito service, by month",
                "labels": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
                "values": [8, 15, 35, 60, 85, 100, 95, 90, 75, 45, 20, 10],
                "highlight": [5, 6],
                "y_label": "Relative interest",
                "note": "Illustrative example based on the seasonal pattern; check Google Trends and your own call logs",
                "alt": "Column chart of seasonal mosquito control demand for Houston and The Woodlands companies, peaking in June and July",
                "caption": "Sell plans on the left side of this chart. Answer phones on the right.",
            },
            "plans": {
                "type": "compare",
                "title": "One-time spray vs. season plan",
                "left": {"title": "One-time spray", "items": ["Booked the day before a party", "Customer forgets you by August", "New ad spend for every job", "Crew drives all over town", "No reason to leave a review"]},
                "right": {"title": "Season plan", "items": ["Sold in February and March", "Visits on a set cycle", "One acquisition cost, many visits", "Routes fill street by street", "Reviews after visit three"]},
                "alt": "Comparison of one-time mosquito sprays and recurring season plans for mosquito control companies in Houston and The Woodlands",
                "caption": "Keep the one-time spray. Treat it as the first step toward a plan.",
            },
            "map": {
                "type": "map",
                "title": "Build density before you build reach",
                "sub": "North Houston suburbs where wooded lots and drainage keep mosquito demand high",
                "highlight": ["The Woodlands", "Spring", "Conroe", "Kingwood", "Cypress", "Tomball", "Magnolia", "Shenandoah"],
                "alt": "Map of mosquito control service areas around The Woodlands, Spring, Conroe, Kingwood and Cypress in Greater Houston",
                "caption": "Pick two or three areas your trucks already drive and win them first.",
            },
            "budget": {
                "type": "bars",
                "title": "Where a peak-month mosquito budget might go",
                "sub": "One service area, May through August",
                "items": [["Google search ads", 55, "$1.5K-$2.5K"], ["Local Services Ads", 25, "$500-$1K"], ["Nextdoor ads", 10, "$200-$400"], ["Door hangers and signs", 10, "$150-$300"]],
                "highlight": [0],
                "note": "Illustrative example from our experience; not a benchmark",
                "alt": "Bar chart of an illustrative monthly mosquito control marketing budget split for a Houston or The Woodlands company",
                "caption": "Shift money toward search in summer and toward plan offers in late winter.",
            },
            "mistakes": {
                "type": "checklist",
                "title": "Mistakes we see in mosquito marketing",
                "sub": "Most of them cost money, a few cost a TDA complaint",
                "items": ["“Safe for kids and pets” in the headline", "No licensed business name on the ad", "Starting ads in May instead of February", "Selling only one-time sprays", "Hiding the auto-renewal terms", "Service area set to all of Greater Houston", "Permanent yard signs in HOA neighborhoods", "Calling leads back the next day"],
                "alt": "Checklist of common mosquito control marketing mistakes for companies in Houston and The Woodlands",
                "caption": f"The first two are covered by {SRC['tac7152']}. The rest are just expensive.",
            },
            "plan90": {
                "type": "steps",
                "title": "Your first mosquito season, step by step",
                "sub": "Starting from scratch in January",
                "steps": [["January", "Fix the license name on every ad, page and truck. Build the plan page and pricing."], ["February", "Email and text past customers with season plans. Launch plan-focused search ads."], ["March", "Door hangers around every new customer. Claim Nextdoor and ask for recommendations."], ["April-August", "Full search budget, LSA on, one-hour callbacks, reviews after visit three."], ["September-October", "Fall event sprays, renewal list built, notes on which streets paid off."]],
                "alt": "Step-by-step first-season marketing plan for a mosquito control company in The Woodlands and Houston",
                "caption": "The work you do in January and February decides how full your summer routes are.",
            },
        },
    },

    # ------------------------------------------------------------------ post 2: gutters
    {
        "slug": "gutter-company-marketing-houston",
        "title": "Gutter Installation and Cleaning Marketing in Houston",
        "seo_title": "Gutter Company Marketing in Houston & The Woodlands",
        "desc": "A month-by-month marketing plan for Houston gutter companies: storm timing, oak and pine debris in The Woodlands, upsells, LSA limits and before/after ads.",
        "category": "Local marketing",
        "icons": ["Google Ads", "Meta", "Google Business Profile"],
        "art": "b3",
        "hero": "roof",
        "hero_alt": "Illustration of a roofline for gutter installation and cleaning marketing in Houston and The Woodlands",
        "related": ["roofing-marketing-houston-storm-season", "hurricane-season-marketing-playbook-houston-the-woodlands", "tree-service-marketing-houston-the-woodlands"],
        "sections": [
            (None, f"""<p>Picture a gutter company in Spring with two crews and a decent Google rating. In February the phones are dead. In late March, live oak leaves come down all over Klein and The Woodlands, and suddenly there’s a two-week wait. In June a tropical storm shows up on the forecast and everyone wants their gutters cleared by Friday. By October the pine needles start, and nobody has called the customers from last spring.</p>
<p>That’s a hypothetical, but if you run a gutter company in Houston it probably sounds familiar. The work is seasonal in a predictable way. Most gutter marketing isn’t planned around it.</p>
<p><b>The short answer:</b> gutter companies in Houston get the most from marketing by timing it to three predictable spikes (spring oak leaf drop, the run-up to hurricane season and fall pine needles), selling cleaning plans that bring customers back twice a year, using before-and-after photos in every ad, and running Google search ads, because Local Services Ads has no gutter category.</p>
<!--fig:spikes-->"""),

            ("When do Houston homeowners actually need gutter work?", f"""<p>Gutter demand around Houston comes from trees and storms, and both run on a calendar you can plan for.</p>
<p><b>Spring oak drop.</b> Live oaks aren’t truly evergreen. They drop their old leaves as new ones come in, usually from late January through February according to {SRC['liveoak']}, and in practice the mess often runs into March around Houston. Add the tassels (oak catkins) and you have the year’s worst clog season in older neighborhoods with big trees: the Heights, Memorial, Kingwood, Bellaire, and most of The Woodlands.</p>
<p><b>Fall pine needles.</b> Pines shed older needles every fall, per {SRC['pines']}. The Woodlands, Conroe, Magnolia and Kingwood sit in pine country, so the second clog season arrives from October into December.</p>
<p><b>Storm prep and storm damage.</b> Hurricane season runs June 1 to Nov. 30, with the historical peak from mid-September through October, per {SRC['noaa']}. Houston also gets wind events outside that window. The May 2024 derecho brought 60 to 80 mph gusts and two EF1 tornadoes, and Beryl came ashore two months later on July 8, 2024, with a 63 mph gust measured in Cypress, per {SRC['beryl']}. Every storm like that bends gutters, rips downspouts off and drops limbs into them.</p>
<!--fig:calendar-->
<p>Put those together and you get two cleaning seasons, one storm-prep push in late May and June, a storm-repair surge that you can’t schedule but can prepare for, and a winter lull that’s ideal for selling installations, because the crews have time.</p>"""),

            ("A month-by-month gutter marketing plan for Houston", f"""<p>This is how we’d run the year. Adjust the edges for your part of town; north of the Grand Parkway, pine season matters more, while inside the Loop the oaks dominate.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Months</th><th>What homeowners want</th><th>What to market</th><th>Channels</th></tr></thead>
<tbody>
<tr><td>January-February</td><td>Not much, until leaves start falling</td><td>New gutter installs, gutter guards, plan renewals</td><td>Email to past customers, search ads on install terms</td></tr>
<tr><td>March-April</td><td>Oak leaves and tassels out of gutters</td><td>Spring cleaning, cleaning plans</td><td>Search ads, Business Profile posts, Meta before/after ads</td></tr>
<tr><td>May-June</td><td>Get ready before storms</td><td>Storm-prep cleaning, downspout checks, repairs</td><td>Search ads, email, Nextdoor</td></tr>
<tr><td>July-September</td><td>Repairs after wind and rain</td><td>Repairs, reattachment, full replacement</td><td>Search ads with storm ad group ready to switch on</td></tr>
<tr><td>October-December</td><td>Pine needles and leaves out of gutters</td><td>Fall cleaning, gutter guards before winter rain</td><td>Search ads, email, Meta retargeting</td></tr>
</tbody></table></div>
<p>The key move is in January and February. Most gutter companies treat winter as dead time. It’s actually the best time to sell installations and guards, because the homeowner isn’t in a hurry and your crew can schedule the job next week instead of next month. Use it to email last year’s cleaning customers about guards, and run search ads on “gutter installation,” “gutter replacement” and “gutter guards” while competitors are paused.</p>
<p>Our post on {L('/blog/seasonal-marketing-greater-houston/', 'seasonal marketing in Greater Houston')} has the wider picture of how weather moves demand across trades.</p>"""),

            ("How to market storm and hurricane prep without being an ambulance chaser", f"""<p>Storm marketing is where gutter companies make money and lose reputations. The line is simple: before a storm, you’re helping people prepare. After a storm, you’re a repair company with a schedule. Don’t write ads that sound like you’re cheering for the next hurricane.</p>
<p>What we’d build in May, so it’s ready before June 1:</p>
<!--fig:stormkit-->
<p>When a named storm gets close, run the prep campaign for a few days, then pause it once the storm is two days out and crews can’t safely get on roofs. After it passes, flip on the repair ad group, update your Business Profile hours and post honestly about how far out you’re booking. If you’re three weeks out, say three weeks. People forgive a wait. They don’t forgive a company that promised Tuesday and showed up the following Friday.</p>
<p>Our {L('/blog/hurricane-season-marketing-playbook-houston-the-woodlands/', 'hurricane season marketing playbook')} walks through the before, during and after in more detail, and roofers will find a lot of overlap with our {L('/blog/roofing-marketing-houston-storm-season/', 'roofing storm-season guide')}. Since Texas doesn’t license general contractors at the state level (see {SRC['nogc']}), storm chasers can set up shop fast after a big event. A real address, real reviews and photos of local jobs are the easiest way to look like the company that will still be here next year.</p>"""),

            ("Upsells that turn one cleaning into a customer for years", f"""<p>A single gutter cleaning is a small ticket. The companies that grow treat it as a way into the house, then sell the next thing honestly. The ladder below is illustrative; your own pricing and order will vary.</p>
<!--fig:upsell-->
<p><b>Twice-a-year cleaning plans.</b> The obvious one. Spring for oaks, fall for pines. Lock in the dates when you sell the plan so the customer doesn’t have to call. Our post on {L('/blog/maintenance-plan-membership-marketing-home-services/', 'maintenance plans for home services')} covers pricing and renewals.</p>
<p><b>Gutter guards.</b> Sell them with photos from the customer’s own roof. After two cleanings in a season, a homeowner under big pines is very open to the idea. Be honest that guards reduce cleaning rather than end it, because some debris still sits on top.</p>
<p><b>Downspout extensions and drainage.</b> Water pooling near the slab is a real worry in Houston’s clay soil. If you don’t do drainage work, partner with someone who does and refer it.</p>
<p><b>Rain barrels.</b> A nice add-on, and Texas law helps. HOAs can’t ban rain barrels or rainwater harvesting systems, though they can regulate color, keep them out of the front yard and set rules for size and shielding where they’re visible, per {SRC['prop202']}. In The Woodlands, the Township’s standards allow up to two barrels or tanks, no taller than six feet, per {SRC['twpstd']}.</p>
<p><b>Bundles with other exterior services.</b> Window cleaning and pressure washing pair naturally with gutters. If you offer them, sell them on the same visit. Our post on {L('/blog/pressure-washing-marketing-houston-the-woodlands/', 'pressure washing marketing')} covers that side.</p>"""),

            ("Can gutter companies use Google Local Services Ads?", f"""<p>Not as gutter companies. As of December 2026, there’s no gutter cleaning or gutter installation category on {SRC['lsacats']}. Roofers, Handyman and Window cleaning services are listed, so a company that genuinely does those trades can run LSA under them. A gutter-only shop can’t, and shouldn’t try to squeeze in under a category whose jobs it doesn’t do.</p>
<p>That makes Google search ads the main paid channel. Some specifics:</p>
<p><b>Keywords:</b> “gutter cleaning the woodlands,” “gutter cleaning near me,” “new gutters houston,” “k-style gutters,” “gutter installation spring tx,” “gutter guards katy,” “gutter repair after storm,” “downspout repair.”</p>
<p><b>Negatives:</b> diy, how to, ladder, rental, home depot, lowes, vinyl gutter kit, parts, jobs, hiring, salary. If you don’t do commercial work, add commercial and warehouse too.</p>
<p><b>Ad groups by job,</b> not by town: cleaning, installation, guards, repair. Each one gets its own landing page. A homeowner pricing new gutters doesn’t want to land on a cleaning special.</p>
<p><b>Sample headlines:</b> “Gutter Cleaning in The Woodlands” / “Before-and-After Photos Every Job” / “Spring and Fall Cleaning Plans” / “New Gutters, Measured On Site.”</p>
<p>If you’ve been paying for shared leads instead, our comparison of {L('/blog/angi-vs-thumbtack-leads-worth-it-contractors/', 'Angi vs. Thumbtack for contractors')} is worth a read before you renew. In accounts we’ve run for home services, a gutter search campaign covering one or two parts of Houston usually starts around $1,000 to $3,000 a month in season, and less in winter; take that as our experience, not a benchmark.</p>"""),

            ("Before-and-after creative: the best ad a gutter company has", f"""<p>A gutter full of black sludge and sprouting weeds next to the same gutter clean is the most persuasive ad you can run, and your crews take those photos for free on every job. Make it a rule: a before shot and an after shot, same angle, every house.</p>
<!--fig:creative-->
<p>On Meta, run those pairs as carousel or side-by-side image ads targeted to homeowners within your service radius. Retarget site visitors with the same photos. On your Business Profile, post a few each week with the neighborhood in the caption (“Cleared oak tassels in Creekside Park this week”). On Nextdoor, before-and-after posts on your business page tend to do better than discounts.</p>
<p>Two cautions. Don’t show street numbers or faces without permission. And use your own photos only; stock photos of spotless copper gutters on a Connecticut colonial don’t sell anyone in Katy. Our post on {L('/blog/facebook-instagram-ads-local-businesses/', 'Facebook and Instagram ads for local businesses')} covers the setup.</p>"""),

            ("HOA rules gutter companies should know", f"""<p>Many of your customers live under an HOA, and knowing the rules makes you look like the expert.</p>
<p>In The Woodlands, gutters and downspouts in a color compatible with the home are pre-approved under the Township’s residential standards, and they have to be installed so runoff doesn’t hurt drainage on neighboring lots, per {SRC['twpstd']}. That’s a useful line for your install page: “Matching-color gutters are pre-approved in The Woodlands.” A homeowner who wants a contrasting color or an attached rainwater tank may need to submit plans first.</p>
<p>Signs are the other HOA issue. The Woodlands allows one contractor sign of up to six square feet on the lot only while work is underway, and it has to come down within 48 hours of finishing. Other master-planned communities in Cypress, Katy and Kingwood have their own versions. Our post on {L('/blog/business-sign-rules-the-woodlands-houston/', 'sign rules in The Woodlands and Houston')} has more.</p>
<!--fig:map-->"""),

            ("Your first 90 days", f"""<p>If we started with a gutter company tomorrow, the first quarter would look like this:</p>
<ul>
<li><b>Days 1-30:</b> Business Profile cleaned up with services listed separately (cleaning, installation, guards, repair), real photos uploaded, call tracking on every number, separate landing pages for each job type, search campaigns built by job with the negative list above.</li>
<li><b>Days 31-60:</b> Email and text to every past customer with the next seasonal offer, before-and-after photos flowing into Meta ads and Business Profile posts, review requests sent the same day a job is finished.</li>
<li><b>Days 61-90:</b> Storm kit built and paused, cleaning plan offer live on the site, first look at cost per booked job by channel, budget moved to whatever booked the most jobs per dollar.</li>
</ul>
<p>A quick note on the Business Profile, since it’s free and most gutter companies leave it half-done. List cleaning, installation, guards and repair as separate services with a sentence each. Set service areas that match where your crews actually drive, not every town between Katy and Baytown. Answer every review, including the cranky one about a ladder scuff on the siding, because the next homeowner reads your reply more closely than the complaint. And keep posting job photos through the slow months; a profile that went quiet in January looks closed in March.</p>
<p>What to track: booked jobs (not form fills), cost per booked job, plan signups, average ticket including upsells, and how many cleaning customers came back for the next season. Our post on {L('/blog/call-tracking-which-ads-make-phone-ring/', 'call tracking')} shows how to connect phone calls to the ad that produced them.</p>
<p>Our {L('/services/search-marketing/', 'search marketing team')} builds and manages the Google side, and our {L('/services/creative-branding/', 'creative team')} can turn your job photos into ads that look like they came from a real company. Tell us about your crews, your service area and which season you want to fill, and a senior strategist will put together a plan. If you’re ready, <a href="/contact/">get in touch</a>.</p>"""),
        ],
        "faq": [
            ("How often should gutters be cleaned in The Woodlands?",
             "Most homes in The Woodlands need gutter cleaning at least twice a year: once in spring after live oaks drop their old leaves and tassels, and once in late fall after pines shed their needles. Homes under heavy pine cover may need a third cleaning. Clearing gutters before hurricane season starts on June 1 also helps them handle heavy tropical rain."),
            ("Do I need HOA approval to install gutters in The Woodlands?",
             "Usually not for standard gutters. The Woodlands Township’s residential standards pre-approve gutters and downspouts in a color compatible with the home, as long as runoff doesn’t affect drainage on neighboring lots. Attached or underground rainwater tanks require plans, and different colors or unusual designs may need review. Check with the Township before starting anything outside the standard."),
            ("Is there a Google Local Services Ads category for gutter cleaning?",
             "No. As of December 2026, Google’s Local Services Ads category list doesn’t include gutter cleaning or gutter installation. Companies that also do roofing, handyman or window cleaning work can qualify under those categories for those jobs. Gutter-only companies rely on regular Google search ads, their Google Business Profile and other channels such as Meta and Nextdoor."),
            ("How much should a gutter company spend on Google Ads in Houston?",
             "In our experience, a gutter company covering one or two parts of Houston usually starts around $1,000 to $3,000 a month in the busy spring and fall seasons, with less in winter. The right number depends on competition in your ZIP codes, your close rate and your average ticket. Track cost per booked job, not cost per click, before raising the budget."),
            ("Can my HOA stop me from installing a rain barrel in Texas?",
             "No. Texas Property Code 202.007 bars HOAs from prohibiting rain barrels or rainwater harvesting systems. HOAs can still require a color consistent with the home, keep barrels out of the area between the house and the street, and regulate size, type and shielding where barrels are visible. In The Woodlands, the Township allows up to two barrels or tanks no taller than six feet."),
        ],
        "figures": {
            "spikes": {
                "type": "stats",
                "title": "The gutter year around Houston",
                "stats": [["Feb-Mar", "Live oak leaf and tassel drop"], ["Jun 1", "Hurricane season begins"], ["Sep-Oct", "Historical storm peak"], ["Oct-Dec", "Pine needle season up north"]],
                "note": "Sources: Texas A&M Plant Clinic, NOAA, University of Arkansas extension",
                "alt": "Key seasonal dates for gutter cleaning and installation marketing in Houston and The Woodlands",
                "caption": "Three of these four you can see coming months ahead.",
            },
            "calendar": {
                "type": "columns",
                "title": "Gutter demand by month",
                "sub": "Cleaning and repair calls, relative to the busiest month",
                "labels": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
                "values": [20, 35, 90, 80, 60, 70, 55, 50, 55, 65, 100, 70],
                "highlight": [2, 10],
                "y_label": "Relative demand",
                "note": "Illustrative example; storm years add sharp spikes in summer and fall",
                "alt": "Column chart of seasonal gutter cleaning demand in Houston and The Woodlands peaking in March and November",
                "caption": "Two cleaning peaks, a storm-prep bump, and a winter gap that’s perfect for installs.",
            },
            "stormkit": {
                "type": "checklist",
                "title": "Storm kit for a gutter company",
                "sub": "Build it in May, keep it paused",
                "items": ["Storm-prep ad group with its own landing page", "Repair ad group ready to switch on", "Business Profile posts written in advance", "Email and text to past customers drafted", "Booking-window message for after the storm", "Photo checklist for damage documentation", "Crew safety cutoff for roof work", "Backup phone answering if power goes out"],
                "alt": "Checklist of hurricane and storm marketing prep for gutter companies in Houston and The Woodlands",
                "caption": f"Season dates from {SRC['noaa']}. The peak runs mid-September through October.",
            },
            "upsell": {
                "type": "funnel",
                "title": "From one cleaning to a long-term customer",
                "stages": [["First cleaning", "[your price]"], ["Twice-a-year plan", "Spring and fall"], ["Gutter guards", "Quoted from photos"], ["Downspouts and drainage", "Add or refer"], ["Full replacement", "Years later"]],
                "note": "Illustrative example",
                "alt": "Funnel of gutter company upsells from a single cleaning to plans, guards and replacement for Houston and The Woodlands homeowners",
                "caption": "Every step starts with a customer who trusted the first visit.",
            },
            "creative": {
                "type": "compare",
                "title": "Gutter ads that work, and ones that don’t",
                "left": {"title": "Generic ad", "items": ["Stock photo of shiny gutters", "“Best prices in Houston”", "Same ad all year", "No neighborhood named", "Discount is the only hook"]},
                "right": {"title": "Before-and-after ad", "items": ["Real photos from this week", "“Oak tassels cleared in Creekside”", "Matched to the season", "Neighborhood in the caption", "Plan offer after the photo"]},
                "alt": "Comparison of generic and before-and-after gutter ads for gutter companies in Houston and The Woodlands",
                "caption": "Your crews already have the best creative on their phones.",
            },
            "map": {
                "type": "map",
                "title": "Oak country and pine country",
                "sub": "Where gutter demand tends to come from around Houston",
                "highlight": ["The Woodlands", "Kingwood", "Conroe", "Magnolia", "Heights", "Memorial", "Bellaire", "Spring"],
                "alt": "Map of Houston and The Woodlands neighborhoods with heavy oak and pine cover that drive gutter cleaning demand",
                "caption": "Big old oaks inside the Loop, pines up north. Both mean full gutters.",
            },
        },
    },

    # ------------------------------------------------------------------ post 3: home security and smart home
    {
        "slug": "home-security-smart-home-installer-marketing-houston",
        "title": "Home Security and Smart Home Installer Marketing in Houston",
        "seo_title": "Home Security Installer Marketing in Houston",
        "desc": "Marketing for Houston home security and smart home installers: Texas DPS ad rules, door-to-door reputation, monitoring contracts and new-construction leads.",
        "category": "Local marketing",
        "icons": ["Google Ads", "Google Business Profile", "Meta"],
        "art": "b6",
        "hero": "shield",
        "hero_alt": "Illustration of a shield for home security and smart home installer marketing in Houston",
        "related": ["locksmith-marketing-houston", "home-builder-marketing-houston-montgomery-county", "google-guaranteed-vs-google-verified"],
        "sections": [
            (None, f"""<p>A myth we run into with alarm and smart home companies: “People buy security out of fear, so the ads should scare them.”</p>
<p>They don’t, mostly. Houston homeowners already have doorbell cameras from a big-box store. What they’re looking for from a local installer is someone they trust in their house, someone who sets it up right, and a contract that doesn’t feel like a trap. The industry’s door-to-door history made that trust harder to earn, and fear-heavy ads make it harder still.</p>
<p><b>The short answer:</b> home security and smart home installers in Houston win with trust-first marketing: your Texas DPS license number and company name on every ad (state rules require both), plain-English monitoring contracts with renewal terms up front, strong Google reviews, search ads on high-intent terms, and partnerships with builders and realtors in Houston’s new-construction suburbs.</p>
<!--fig:trust-->"""),

            ("What license does a home security installer need in Texas?", f"""<p>A company that sells, installs, services, monitors or responds to alarm systems is an alarm systems company under {SRC['oc105']}, regulated by the Texas Department of Public Safety’s Private Security Bureau. The same section lets alarm companies sell, install and service electronic access control devices that work over a wireless signal. That’s where a lot of smart home work lands: smart locks, keypads and connected entry systems sold as part of a security package.</p>
<p>Individual installers need their own DPS license; the alarm systems installer individual license fee is $37, per {SRC['dpsfees']}. Here’s a change many owners haven’t caught up with: since Sept. 1, 2019, alarm and security salespeople no longer need an individual license, and DPS stopped issuing pocket cards for them, per {SRC['dps2019']}. Old consumer advice telling homeowners to “ask for the salesperson’s DPS card” is out of date. Your marketing can do the job instead: tell people to look up your company license number.</p>
<p>If you only mount TVs or install smart thermostats and speakers, you may be outside DPS rules. Once you sell, install or monitor anything that works as an alarm, a detection device or access control, assume you’re in, and check with DPS or your attorney. This isn’t legal advice.</p>"""),

            ("What Texas DPS advertising rules apply to alarm companies?", f"""<p>Two rules, and they’re short.</p>
<p>{SRC['oc131']} says any ad by a licensed company has to carry the company name and address as they appear in DPS records. {SRC['tac359']} adds the company license number and defines an ad as any media used to promote the regulated business, including business cards. You can leave off the address if it’s your home address. You also can’t use the Texas state seal or DPS’s name or insignia in a way that suggests the state endorses you.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Where it shows up</th><th>What it needs</th><th>Common miss</th></tr></thead>
<tbody>
<tr><td>Google search ads</td><td>Name and license number on the landing page and, where space allows, in an asset</td><td>License only in the site footer of a different page</td></tr>
<tr><td>Meta and Nextdoor ads</td><td>Company name as licensed; license number in the copy or on the image</td><td>A brand nickname that doesn’t match DPS records</td></tr>
<tr><td>Website</td><td>Name, address (unless residential) and license number</td><td>Number missing from the landing pages ads send traffic to</td></tr>
<tr><td>Trucks, yard signs, door hangers</td><td>Name and license number</td><td>Old wraps from before a name change</td></tr>
<tr><td>Business cards</td><td>Explicitly covered by 37 TAC 35.9</td><td>Installer cards printed without the number</td></tr>
</tbody></table></div>
<p>This is easy to fix and it doubles as marketing. “Texas DPS License [your number]” in a headline or on a yard sign tells a homeowner you’re not a fly-by-night crew. It also gives them something to verify, which matters given the industry’s history.</p>"""),

            ("The door-to-door problem, and how to market against it", f"""<p>Every Houston homeowner over 30 has met a summer alarm salesman, or heard about one. In 2017 the Texas Attorney General announced a settlement with Vivint over door-to-door sales by people who weren’t registered with DPS, and warned that some salespeople pressure homeowners or claim to be from their current provider, per {SRC['agvivint']}. Back in 2008 the Texas Burglar and Fire Alarm Association warned about out-of-state teams that hid contract terms and pushed long monitoring agreements, per {SRC['tbfaa']}.</p>
<p>You may not knock doors at all, but you inherit the reputation. So position against it, without naming competitors:</p>
<!--fig:d2d-->
<p>If you do sell at the door, follow the rules to the letter. The FTC’s Cooling-Off Rule covers sales of $25 or more made at the customer’s home: the buyer can cancel until midnight of the third business day, and you have to tell them so at the time of sale and leave two copies of a cancellation form, per {SRC['cooloff']}. Texas DPS rules also say the client has a right to a written contract, delivered within seven days if they ask for it, per {SRC['tac356']}.</p>
<p>Door-knocking teams also generate a particular kind of online review, so keep your reputation work tight. Our posts on {L('/blog/complete-guide-google-reviews/', 'Google reviews')} and the {L('/blog/fake-reviews-rule-local-businesses/', 'FTC’s fake reviews rule')} cover what you can and can’t do to ask for reviews.</p>"""),

            ("Monitoring contracts and auto-renewal: be clearer than the law requires", f"""<p>Recurring monthly monitoring revenue is what makes a security company valuable. It’s also where most of the complaints come from.</p>
<p>The legal floor in Texas is low. The state has no general law regulating auto-renewing consumer contracts, per {SRC['sll']}. The FTC’s 2024 click-to-cancel rule was struck down by the Eighth Circuit in 2025; the FTC began a new rulemaking in March 2026, and it keeps suing companies under ROSCA, which covers online signups that bury terms or make canceling hard, per {SRC['ftcneg']}. A new federal rule may well arrive. Building your contracts and marketing to that standard now is cheaper than rewriting everything later.</p>
<p>What we’d put on every pricing page and proposal:</p>
<ul>
<li>Monthly monitoring price, contract length and total cost over the term, in the same font size as the equipment price.</li>
<li>Whether the contract renews automatically, for how long, and how to cancel.</li>
<li>What happens to equipment if they cancel early.</li>
<li>A month-to-month option, even if it costs more. Its presence makes the term contract feel like a choice.</li>
<li>A reminder email or text before any renewal date.</li>
</ul>
<p>Plain contracts are also a sales argument. “No surprise renewals. We remind you before your term ends.” is a headline a competitor with a buried clause can’t copy.</p>
<!--fig:contract-->"""),

            ("Permits and false alarms: content homeowners actually need", f"""<p>Here’s a local detail most national brands ignore, and it makes great content for your site and your sales calls.</p>
<p>Homes in Houston city limits (and areas with Houston police response) need a residential burglar alarm permit, which costs $50 a year. The first three false burglar alarms in a 12-month period are free; after that the fees climb, and the permit can be revoked with no police response after the seventh false alarm, per {SRC['houpermit']}. The Harris County Sheriff’s Office runs its own permit program, with a $40 residential permit and false alarm fees of $100, $200 and then $420, per {SRC['hcso']}.</p>
<p>State law also puts duties on you. When you install or activate a system, you have to give the occupant information on how to operate it and on false alarm rules, and notify the city within 30 days, per {SRC['psbrules']} (Occupations Code 1702.286).</p>
<p>Turn that into a page: “Alarm permits in Houston, Harris County and The Woodlands: what you need and what false alarms cost.” It answers a real search, it shows you know the area, and it gives your installers something to send after every job. If your systems include video verification or smart sensors that cut false alarms, this is the place to say so.</p>
<p>In The Woodlands, low-voltage alarm systems and security cameras don’t need covenant approval, though hard-wiring them into the home’s electrical supply does, per {SRC['twpstd']}. That’s worth one line on your Woodlands service page.</p>"""),

            ("New construction: Houston’s best pipeline for installers", f"""<p>Houston builds more new homes than almost anywhere. The metro had 34,996 housing starts in the four quarters through Q3 2026, second only to Dallas, even after an 8% drop from the year before, per {SRC['zonda']}. Most of those homes go up in master-planned communities along the Grand Parkway and up I-45 and 59/69: Bridgeland and Towne Lake in Cypress, Elyson and Cane Island in Katy, The Woodlands Hills and Grand Central Park around Conroe, Harper’s Preserve near Spring.</p>
<!--fig:map-->
<p>A family that just closed on a new home has empty walls, no cameras and a builder package that may or may not include smart locks and a doorbell. That’s the best moment to reach them. A few ways in:</p>
<ul>
<li><b>Builder partnerships.</b> Offer pre-wire at the framing stage, or a move-in package the builder can mention at the design center. Our post on {L('/blog/home-builder-marketing-houston-montgomery-county/', 'home builder marketing in Montgomery County')} explains how builders think about their buyer’s journey.</li>
<li><b>Realtor and lender referrals.</b> A closing gift of a discounted install, offered through agents who sell in your area.</li>
<li><b>New-mover targeting.</b> Mail and digital ads aimed at recent buyers. Our {L('/blog/new-mover-marketing-the-woodlands-houston/', 'new mover marketing guide')} covers data sources and timing.</li>
<li><b>Community presence.</b> Sponsor the new community’s events or its Facebook group, where move-in questions get asked.</li>
</ul>
<p>Retrofitting existing homes is still most of the market in older suburbs like Kingwood, Clear Lake and Sugar Land. But if you want a steady flow of buyers who need everything at once, follow the rooftops.</p>"""),

            ("Google Ads, LSA and the search terms that sell installs", f"""<p>“Home security” is one of the categories on {SRC['lsacats']}, so licensed alarm companies can run Local Services Ads. Google checks state licenses and runs background checks, per {SRC['lsascreen']}. There’s no smart home installer category; “Home theater” is the closest. Our post on {L('/blog/google-guaranteed-vs-google-verified/', 'Google Guaranteed vs. Google Verified')} explains the badges you’ll see.</p>
<p>For search ads, the gap between research and buying intent is wide in this category. Split it:</p>
<!--fig:intent-->
<p><b>Keywords that tend to buy:</b> “home security installation the woodlands,” “alarm company near me,” “security camera installation houston,” “smart lock installation katy,” “alarm monitoring company spring tx,” “switch alarm monitoring company.”</p>
<p><b>Negatives:</b> diy, review, reviews, best camera, vs, reddit, app, login, customer service, cancel, jobs, salary, plus the brand names of national providers if you don’t service their equipment. “Cancel [big brand]” and “switch from [big brand]” can be worth a separate campaign if you can take over existing equipment; a lot of people are searching how to escape a contract.</p>
<p><b>Sample ad copy:</b></p>
<ul>
<li>Headline: Local Alarm Company, The Woodlands</li>
<li>Headline: TX DPS License [your number]</li>
<li>Headline: Month-to-Month Option Available</li>
<li>Description: Cameras, alarms and smart locks installed by our own licensed techs. Renewal terms in writing before you sign. Free in-home quote.</li>
</ul>
<p>In accounts we’ve run for home services, a local security search campaign usually needs about $2,000 to $5,000 a month to generate a steady flow of in-home quotes; take that as our experience, not a benchmark. Track it with {L('/blog/call-tracking-which-ads-make-phone-ring/', 'call tracking')} so you know which keywords produce signed contracts, not just calls.</p>"""),

            ("Mistakes we see, and a 90-day start", f"""<p>The common ones: no license number on ads or trucks, fear-heavy creative with burglars in ski masks, contract terms hidden until the install, chasing cheap DIY-intent clicks, and ignoring the new-construction market because it requires relationships instead of ad spend.</p>
<!--fig:plan-->
<p>What to track: in-home quotes booked, close rate by lead source, monitoring contracts signed, average monthly recurring revenue per customer, cancellation rate in year one and reviews per month. If cancellations spike, look at how the contract was sold before you blame the product.</p>
<p>Locksmiths moving into smart locks will recognize a lot of this; our {L('/blog/locksmith-marketing-houston/', 'locksmith marketing guide')} covers the DPS-licensed locksmith side. Our {L('/services/search-marketing/', 'search marketing team')} runs the Google and LSA side and our {L('/services/web-design-seo-pr/', 'web team')} builds pages that put your license and contract terms where buyers can see them. Tell us about your services, your monitoring model and where you want to grow, and a senior strategist will build a custom plan. When you’re ready, <a href="/contact/">get in touch</a>.</p>"""),
        ],
        "faq": [
            ("Do alarm salespeople need a license in Texas?",
             "Not anymore. Since September 1, 2019, Texas DPS no longer requires an individual license for alarm or security salespeople, and it stopped issuing pocket cards for them. The alarm company itself still needs a DPS license, and installers need individual licenses. Homeowners should look up the company’s license number with DPS before signing, and a reputable company will print it on every ad."),
            ("Does an alarm company have to put its license number on ads in Texas?",
             "Yes. Texas rules require advertisements by licensed security companies to include the company name and address as shown in DPS records, plus the company license number. The address can be left off if it is the owner’s residence. The rule covers any media used to promote the business, including websites, social media ads, trucks, yard signs and business cards."),
            ("Can I cancel a home security contract signed at my door in Texas?",
             "Usually yes, within a short window. The FTC’s Cooling-Off Rule lets buyers cancel most sales of $25 or more made at their home until midnight of the third business day after the sale, and the seller must provide two copies of a cancellation form. After that window, cancellation depends on the contract terms, so read the length, renewal and early termination sections before signing."),
            ("Do I need an alarm permit in Houston?",
             "If your home is inside Houston city limits or gets Houston police response, you need a residential burglar alarm permit, which costs $50 a year according to the Houston Permitting Center. False alarm fees start with the fourth false alarm in 12 months. Homes covered by the Harris County Sheriff’s Office use the county’s program, which charges $40 for a residential permit."),
            ("How do smart home installers get leads from new construction in Houston?",
             "The most reliable sources are builder partnerships, such as pre-wire at framing or move-in packages mentioned at the design center, plus referrals from realtors and lenders who close new homes. New-mover mailers and digital ads aimed at recent buyers in master-planned communities like Bridgeland, Elyson and The Woodlands Hills fill the gaps. Houston had nearly 35,000 housing starts in the year through Q3 2026."),
        ],
        "figures": {
            "trust": {
                "type": "stats",
                "title": "The numbers behind trust in Houston security",
                "stats": [["3 days", "Cooling-off window for sales made at home"], ["$50/yr", "Houston residential alarm permit"], ["34,996", "Houston housing starts, year through Q3 2026"], ["7 days", "To deliver a written contract on request"]],
                "note": "Sources: FTC, Houston Permitting Center, Zonda via Builder, 37 TAC 35.6",
                "alt": "Key facts for home security installer marketing in Houston: cooling-off rule, alarm permit fee, new home starts and contract rules",
                "caption": "Half of selling security in Houston is proving you play by the rules.",
            },
            "d2d": {
                "type": "compare",
                "title": "Positioning against door-knock sales",
                "left": {"title": "What homeowners fear", "items": ["A stranger at the door in July", "Pressure to sign tonight", "Long contract, buried renewal", "Salesperson not from your provider", "Nobody local to call later"]},
                "right": {"title": "What your ads should show", "items": ["Booked appointments only", "Written quote, time to think", "Renewal terms on page one", "DPS license number to look up", "Local office and named techs"]},
                "alt": "Comparison of door-to-door alarm sales fears and trust-building messages for home security installers in Houston",
                "caption": "You don’t have to name anyone. Just be the opposite.",
            },
            "contract": {
                "type": "checklist",
                "title": "What a trustworthy monitoring offer shows",
                "sub": "On the pricing page, the proposal and the contract",
                "items": ["Monthly monitoring price", "Contract length in months", "Total cost over the term", "Auto-renewal terms in plain words", "How to cancel, and the cost", "Who owns the equipment", "Month-to-month option", "Reminder before renewal"],
                "alt": "Checklist of monitoring contract disclosures for home security companies marketing in Houston and The Woodlands",
                "caption": "Texas law doesn’t require most of this. Buyers notice when you do it anyway.",
            },
            "map": {
                "type": "map",
                "title": "Follow the new rooftops",
                "sub": "Growth corridors along the Grand Parkway, I-45 and 59/69",
                "highlight": ["Cypress", "Katy", "Conroe", "Spring", "The Woodlands", "Fulshear", "Magnolia", "New Caney"],
                "alt": "Map of new-construction growth areas around Houston and The Woodlands for home security and smart home installers",
                "caption": "New homeowners need cameras, locks and monitoring all at once.",
            },
            "intent": {
                "type": "bars",
                "title": "Not every security search is a buyer",
                "sub": "Our rough read on intent by search type",
                "items": [["“Alarm installation near me”", 90, "High"], ["“Switch alarm company”", 80, "High"], ["“Security camera install [town]”", 75, "High"], ["“Best smart lock”", 35, "Research"], ["“DIY home security”", 15, "Low"], ["“[Brand] login”", 5, "None"]],
                "highlight": [0],
                "note": "Illustrative example based on our experience",
                "alt": "Bar chart of search intent for home security and smart home installer keywords in Houston",
                "caption": "Bid hard on the top three. Add the bottom two as negatives.",
            },
            "plan": {
                "type": "steps",
                "title": "A 90-day start for a security installer",
                "sub": "In this order",
                "steps": [["Week 1-2", "License number and DPS name on every ad, page, truck and card."], ["Week 3-4", "Pricing page with contract terms; permit and false-alarm page."], ["Month 2", "Search and LSA live; call tracking; review requests after every install."], ["Month 2-3", "Two builder or realtor partnerships pitched in growth areas."], ["Month 3", "Cut keywords with no signed contracts; scale the ones that close."]],
                "alt": "Step-by-step 90-day marketing plan for home security and smart home installers in Houston and The Woodlands",
                "caption": "Compliance first, because it’s also your best trust signal.",
            },
        },
    },
]
