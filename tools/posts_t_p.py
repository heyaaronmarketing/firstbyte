"""Refresh batch (module t_p): three existing thin seasonal posts rewritten in place, same slugs.

The three posts are related, so each targets a different search intent:
1. seasonal-marketing-greater-houston: "seasonal marketing for small business / seasonal marketing calendar" read
   as evergreen demand patterns by industry in Greater Houston (weather, school, money and event drivers; how to
   find your own curve; lead times; slow-season spend). Not a dated calendar: that's houston-marketing-calendar-2027.
2. holiday-marketing-checklist: "holiday marketing checklist" (September-to-January checklist with 2026 and 2027
   dates, GBP special hours, email/SMS rules, shipping cutoffs, ad pacing, January follow-up).
3. back-to-school-marketing-woodlands: "back to school marketing ideas" for The Woodlands (timeline, districts,
   which businesses get the bump, health requirements, TEFA money, targeting, September second wave).

Research:
- KPRC Click2Houston (Feb 20, 2026): average last freeze at the official Houston site (near Bush) about Feb 15,
  30-year average Feb 16; Hobby about Jan 26.
- KPRC Click2Houston (Nov 15, 2023): NWS Houston's average first freeze about Dec 9 at Bush, Dec 14 at Hobby;
  about 30% chance of a freeze at Bush by Dec 1.
- Community Impact (Jan 21, 2026): Conroe ISD 2026-27 calendar, first day Aug 12, 2026, last day May 27, 2027;
  Kacy Arnold Elementary opens Aug 2026 in Spring, Grand Oaks Junior High Aug 2027.
- Community Impact (Mar 18, 2026): Zonda study projects Conroe ISD at almost 73,000 students by 2030-31.
- Texas Comptroller: back-to-school sales tax holiday Aug 7-9, 2026, items under $100, $142.5 million expected
  savings; emergency supplies holiday Apr 25-27, 2026 (generators under $3,000 etc.); ENERGY STAR and WaterSense
  holiday May 23-25, 2026 (air conditioners $6,000 or less).
- Google Ads Help, About seasonality adjustments: for short events of 1-7 days; less effective past 14 days;
  Smart Bidding already accounts for many seasonal patterns.
- Google Trends Help FAQ: data normalized and scaled 0-100.
- NRF (Oct 15, 2026): holiday sales Nov 1-Dec 31 forecast to grow 4.2% to $1.013 trillion; 325,000-375,000
  seasonal hires.
- NRF (Jul 14, 2026): K-12 back-to-school $43.3 billion, $863.86 per household; 62% had started by early July.
- USPS (Sept 22, 2026): recommended 2026 holiday ship dates, Ground Advantage and First-Class Dec 17, Priority
  Mail Dec 18, Priority Mail Express Dec 19 (contiguous US).
- Google Business Profile Help, How to set special hours (steps; confirm holiday hours even if unchanged).
- Gmail Email sender guidelines FAQ: bulk sender about 5,000 messages a day to personal Gmail; SPF, DKIM, DMARC;
  one-click unsubscribe; spam rate under 0.1%, never 0.3%; enforcement ramp-up November 2025.
- CFPB on gift cards: generally can't expire in under five years; no inactivity fees in the first 12 months.
- Morgan Lewis on Texas SB 140 (telephone solicitation law covers text messages, Sept 2025).
- Texas DSHS 2026-27 seventh-grade notice: MCV4 and one dose of Tdap required.
- UIL pre-participation physical evaluation page.
- Texas Comptroller release (Jun 30, 2026) and Community Impact (Jun 11, 2026) on Texas Education Freedom
  Accounts: about 102,000 awarded; $10,474 private school, $2,000 homeschool, up to $30,000 with disabilities;
  marketplace with 54,000+ products and services from nearly 2,400 vendors; private school funds 25% Jul 1,
  25% Oct 1, 50% Feb 1, 2027.
Left out (couldn't verify from a primary page in this session): NHC climatology page (blocked), Amex Shop Small
2026 spending figures, Katy and Cy-Fair 2026 start dates (2027 dates live in the calendar post), UIL grade-by-grade
physical schedule.
Competitor/PAA phrasing read for "seasonal marketing", "seasonal marketing ideas for small business", "holiday
marketing checklist", "when to start holiday marketing", "back to school marketing ideas", "back to school marketing
for small business".
"""

A = lambda url, name: f'<a href="{url}" target="_blank" rel="noopener">{name}</a>'  # noqa: E731

SRC = {
    "lastfreeze": A("https://www.click2houston.com/weather/2026/02/20/are-freezes-finished-in-houston/", "KPRC’s look at Houston’s last-freeze records"),
    "firstfreeze": A("https://www.click2houston.com/weather/2023/11/15/chief-meteorologist-frank-billingsley-on-when-to-expect-a-houston-freeze", "National Weather Service figures cited by KPRC"),
    "cisdcal": A("https://communityimpact.com/houston/the-woodlands/education/2026/01/21/conroe-isd-approves-new-attendance-boundary-2026-27-calendar", "Conroe ISD’s 2026-27 calendar"),
    "cisdgrowth": A("https://communityimpact.com/the-woodlands/education/study-conroe-isd-to-see-73000-students-by-2030-31/", "a Zonda study reported by Community Impact"),
    "taxhol": A("https://comptroller.texas.gov/about/media-center/news/20260804-texas-comptroller-don-huffines-announces-1425-million-in-expected-savings-during-texas-sales-tax-holiday-aug-7-9-1785850980791", "Texas Comptroller"),
    "emerg": A("https://comptroller.texas.gov/about/media-center/news/20260416-texans-expected-to-save-more-than-2-million-during-sales-tax-holiday-for-emergency-supplies-april-25-27-1776290703978", "emergency supplies sales tax holiday"),
    "estar": A("https://comptroller.texas.gov/about/media-center/news/20260519-to-translate-sales-tax-holidays-for-water-efficient-and-energy-starr-products-set-for-may-23-25-1779218034393", "ENERGY STAR and water-efficient sales tax holidays"),
    "season": A("https://support.google.com/google-ads/answer/10369906?hl=en", "Google’s seasonality adjustments help page"),
    "trends": A("https://support.google.com/trends/answer/4365533?hl=en", "Google Trends"),
    "nrfhol": A("https://nrf.com/media-center/press-releases/nrf-forecasts-2026-holiday-sales-growth-as-consumers-remain-resilient", "the National Retail Federation’s 2026 forecast"),
    "nrfbts": A("https://nrf.com/media-center/press-releases/majority-of-back-to-school-shoppers-get-a-head-start-on-the-season", "the National Retail Federation’s July 2026 survey"),
    "usps": A("https://about.usps.com/newsroom/national-releases/2026/0922-usps-recommends-2026-holiday-mailing-shipping-dates.htm", "USPS’s recommended 2026 holiday shipping dates"),
    "gbphours": A("https://support.google.com/business/answer/6303076?hl=en", "Google’s special hours instructions"),
    "gmail": A("https://support.google.com/mail/answer/14229414?hl=en-GB", "Gmail’s sender guidelines"),
    "cfpb": A("https://www.consumerfinance.gov/about-us/blog/giving-or-receiving-gift-cards-know-the-terms-and-avoid-surprises/", "Consumer Financial Protection Bureau"),
    "sb140": A("https://www.morganlewis.com/pubs/2025/09/texas-telephone-solicitation-law-now-covers-text-messages", "Texas SB 140"),
    "dshs7": A("https://www.dshs.texas.gov/sites/default/files/LIDS-Immunizations/pdf/seventh-grade-letter-bilingual-2026-27.pdf", "Texas DSHS’s 2026-27 seventh-grade notice"),
    "uil": A("https://www.uiltexas.org/athletics/page/pre-participation-physical-evaluation", "UIL’s pre-participation physical rules"),
    "tefa": A("https://content.govdelivery.com/accounts/TXCOMPT/bulletins/41e6692", "the Comptroller’s July 2026 funding release"),
    "tefaci": A("https://communityimpact.com/central-austin/texas-legislature/more-than-100k-students-have-been-awarded-texas-education-freedom-accounts-here-are-the-next-steps/", "Community Impact"),
}

L = lambda href, text: f'<a href="{href}">{text}</a>'  # noqa: E731

SEASONAL = "/blog/seasonal-marketing-greater-houston/"
HOLIDAY = "/blog/holiday-marketing-checklist/"
BTS = "/blog/back-to-school-marketing-woodlands/"
CAL = "/blog/houston-marketing-calendar-2027/"
RODEO = "/blog/rodeo-season-marketing-houston-the-woodlands/"
STORM = "/blog/hurricane-season-marketing-playbook-houston-the-woodlands/"

POSTS = [
    # ------------------------------------------------------------------ post 1: seasonal demand by industry
    {
        "slug": "seasonal-marketing-greater-houston",
        "date": "2026-02-26",
        "modified": "2026-11-28",
        "title": "Seasonal Marketing in Greater Houston: When Demand Peaks for Your Industry, and What to Do in the Slow Months",
        "seo_title": "Seasonal Marketing Calendar for Greater Houston by Industry",
        "desc": "When demand peaks and dips for Houston and The Woodlands businesses by industry, how to find your own curve, when to start campaigns and what to do when slow.",
        "category": "Strategy",
        "icons": ["Google Ads", "Google Analytics", "Google Business Profile"],
        "art": "b2",
        "hero": "growth",
        "hero_alt": "Illustration of a rising growth line for seasonal marketing patterns by industry in Greater Houston and The Woodlands",
        "related": ["houston-marketing-calendar-2027", "hurricane-season-marketing-playbook-houston-the-woodlands", "set-a-marketing-budget-small-business"],
        "sections": [
            (None, f"""<p>February 15 and December 9.</p>
<p>Those are roughly the average last and first freeze dates at the official Houston weather station near Bush Intercontinental, per {SRC['lastfreeze']} and {SRC['firstfreeze']}. Between them sits most of the year that matters to a lawn crew in Spring, a pool builder in Katy or a pest company in Kingwood. Outside them sits a plumber’s best week of the year, if a hard freeze actually shows up.</p>
<p>That’s Houston seasonality in a nutshell. Snow and sleigh bells have very little to do with it. Our seasons come from heat, storms, the odd freeze, school calendars, tax deadlines and insurance resets, and they hit each industry differently.</p>
<p><b>Short answer:</b> seasonal marketing in Greater Houston means matching spend and message to when local demand actually moves. Map your monthly demand from three years of invoices and search data, start campaigns four to twelve weeks before your peak, and spend the slow months selling maintenance, prebooking and reviews instead of going dark.</p>
<p>This post is the evergreen version: demand patterns by industry, how to find your own curve, and what to do with it. If you want specific 2027 dates, our {L(CAL, 'Houston marketing calendar for 2027')} has them month by month. Two seasons get their own deep dives, {L(RODEO, 'rodeo season')} and {L(STORM, 'hurricane season')}, so we only touch on them here.</p>"""),

            ("What actually drives seasonal demand in Houston?", f"""<p>Four forces, in roughly this order of importance for local businesses.</p>
<p><b>Weather.</b> Heat builds from May and doesn’t really let go until October. Spring brings storms and hail. Hurricane season runs June 1 through November 30, and freezes, when they come, are concentrated between December and February. Weather-driven businesses (HVAC, roofing, plumbing, tree service, pools, lawn, pest) see their demand curve drawn by the sky.</p>
<p><b>The school calendar.</b> Most Houston-area districts start in the second week of August. Conroe ISD, which covers most of The Woodlands, started August 12, 2026 and finishes May 27, 2027, per {SRC['cisdcal']}. That calendar moves haircut appointments, tutoring sign-ups, family vacations, restaurant traffic and the whole rhythm of summer.</p>
<p><b>The money calendar.</b> Tax refunds land in February and March. Insurance deductibles and dental benefits reset on January 1, which pulls elective healthcare into November and December. Year-end budgets in B2B get spent or lost in Q4. Texas also runs sales tax holidays: an {SRC['emerg']} in late April, {SRC['estar']} over Memorial Day weekend (air conditioners up to $6,000 qualified in 2026), and the back-to-school weekend in August.</p>
<p><b>Events and culture.</b> Rodeo from late February into March, the holidays, Lunar New Year, Ramadan (which moves about 11 days earlier each year), graduation season, big conventions downtown. These matter enormously for restaurants, hospitality and retail, and barely at all for a foundation repair company.</p>
<!--fig:anchors-->
<p>Most businesses are driven by one of these more than the others. Knowing which one is yours is half the work.</p>"""),

            ("Seasonal demand by industry in Houston and The Woodlands", f"""<p>Here’s how the year tends to break down for the businesses we see most around Greater Houston. This is a mix of what the weather and calendars force and what we’ve seen in accounts we’ve run. Your own data beats it, every time, but it’s a decent starting map.</p>
<div class="bp-tbl"><table>
<thead><tr><th>Industry</th><th>Busy season</th><th>Slow season</th><th>What to sell in the slow months</th></tr></thead>
<tbody>
<tr><td>HVAC</td><td>May to September, plus freeze snaps</td><td>Late October to early December, March</td><td>Tune-ups, maintenance plans, replacement financing before summer</td></tr>
<tr><td>Plumbing</td><td>Freeze events, Thanksgiving week, summer slab and sewer issues</td><td>Mild stretches of spring and fall</td><td>Water heater replacement, whole-home repipes, inspections</td></tr>
<tr><td>Roofing</td><td>Spring hail and storm season, after named storms</td><td>Midwinter, dry late summer</td><td>Inspections, insurance-claim education, gutters</td></tr>
<tr><td>Lawn and irrigation</td><td>March to October</td><td>December to February</td><td>Prepaid annual plans, freeze-prep for irrigation, tree work</td></tr>
<tr><td>Pest control</td><td>March to September (termite swarms in spring, mosquitoes in summer)</td><td>December and January</td><td>Annual contracts, rodent work (rodents move indoors when it cools)</td></tr>
<tr><td>Pool builders</td><td>Sales January to May for summer swimming</td><td>September to November</td><td>Design consults for spring builds, outdoor living add-ons</td></tr>
<tr><td>Dental and orthodontics</td><td>Summer break, November and December benefit use</td><td>January to February</td><td>New-patient specials, Invisalign consults, whitening</td></tr>
<tr><td>Med spas</td><td>Pre-summer, pre-holiday</td><td>August, January</td><td>Packages, memberships, gift cards</td></tr>
<tr><td>Gyms and studios</td><td>January, late spring</td><td>Late summer, December</td><td>Challenges, intro offers timed to school schedules</td></tr>
<tr><td>Restaurants</td><td>December, rodeo, spring patio season</td><td>August heat, January</td><td>Catering, private dining, happy hour, delivery</td></tr>
<tr><td>Retail boutiques</td><td>November to December, back-to-school</td><td>January, late summer</td><td>Events, loyalty, email list growth</td></tr>
<tr><td>CPAs and tax prep</td><td>January to April 15, plus October extensions</td><td>May to August</td><td>Bookkeeping, planning, entity setup</td></tr>
<tr><td>Movers</td><td>Late May to August</td><td>November to February</td><td>Discounted off-peak dates, commercial moves</td></tr>
<tr><td>Wedding venues</td><td>Bookings after December and February engagements; fall and spring weddings</td><td>Summer weekends</td><td>Weekday and summer pricing, corporate events</td></tr>
</tbody></table></div>
<p>Two patterns jump out. First, a lot of Houston businesses have a winter lull and a summer lull, which is unusual compared with northern markets that only have one. Second, the slow season is often when the next busy season is sold. Pool builders are the clearest case: the people who want to swim in June sign in February.</p>"""),

            ("When do HVAC, plumbing and roofing searches peak in Houston?", f"""<p>The weather trades are the easiest to read and the easiest to get wrong. Heat drives AC repair from May onward, and it shows up in search almost to the day. The first 95-degree week of the year produces a jump in “AC not cooling” searches across Cypress, Pearland and The Woodlands that any HVAC owner can feel in the phones.</p>
<!--fig:demand-->
<p>The mistake is waiting for that jump to turn ads on. By then, every competitor’s budget is maxed out, cost per click is at its yearly high, and your techs are booked anyway. The cheaper money is in March and April: tune-up campaigns, maintenance plan sign-ups and replacement financing offers, sold to people whose systems are 14 years old and sound like it. Our {L('/blog/hvac-marketing-houston-the-woodlands/', 'HVAC marketing guide')} covers that sequence.</p>
<p>Plumbing and roofing are spikier. A hard freeze can produce a week of pipe-burst calls that beats a normal month, and a hailstorm over Katy can do the same for roofers. You can’t schedule those, but you can have the campaigns built, paused and ready. We keep “freeze” and “storm” ad groups sitting in accounts year-round with the copy already approved, so turning them on takes five minutes instead of an afternoon. See the {L('/blog/roofing-marketing-houston-storm-season/', 'roofing storm season post')} and our {L(STORM, 'hurricane playbook')} for the storm side, including when to pause ads.</p>"""),

            ("Lawn, pest, pool and outdoor work: the spring ramp", f"""<p>For outdoor businesses, the season starts with the last freeze. Once nights stay above freezing, St. Augustine starts waking up, weeds follow, termites swarm, and people start thinking about their backyard.</p>
<p>Geography matters more than most owners assume. The official Houston station averages its last freeze around February 15, while Hobby, closer to the coast, averages about January 26 over the last 30 years. Inland and farther north, in Conroe, Magnolia and Montgomery, freezes tend to hang around longer. A lawn company serving both Pearland and Magnolia is running two slightly different seasons.</p>
<!--fig:freeze-->
<p>Practical moves for this group:</p>
<ul>
<li>Sell annual plans in January and February, when owners are planning and crews have room. Prepaid plans smooth cash flow through the dead months.</li>
<li>Start search ads two to four weeks ahead of your local green-up, not when the phones start.</li>
<li>Run separate campaigns or ad groups for north and south service areas if your season differs by a few weeks.</li>
<li>Push rodent, tree and irrigation winterizing work in November and December so crews stay busy.</li>
</ul>
<p>Our posts on {L('/blog/how-to-get-more-lawn-care-customers-the-woodlands/', 'getting more lawn care customers')}, {L('/blog/how-to-get-more-pest-control-customers-houston/', 'pest control marketing')} and {L('/blog/pool-builder-marketing-houston-the-woodlands/', 'pool builder marketing')} go deeper on each.</p>"""),

            ("Healthcare, wellness and fitness: the money calendar", f"""<p>These businesses run on benefit resets and resolutions more than weather.</p>
<p>Dental, vision, dermatology and physical therapy see a November and December push as patients try to use benefits before they reset, and as families who’ve already hit their deductible schedule everything they can. January then goes quiet for elective care, because deductibles start over. A December message like “Use your 2026 benefits before they reset” is specific, true and works. Keep health-related ads within Meta and Google’s health data rules; our {L('/blog/hipaa-compliant-marketing-healthcare-houston/', 'HIPAA-compliant marketing post')} explains the limits on tracking.</p>
<p>Fitness flips it. January is the big month, with a second bump in late spring as people think about summer. Late summer, when Houston heat makes everyone want to sit in the AC, is often the slowest stretch. Studios in The Woodlands also feel the school calendar: mid-morning classes fill once school starts and thin out in June and July.</p>
<p>Med spas see pre-summer and pre-holiday demand and lean on gift cards in December. The trick there is using January and August to run memberships and packages, so the slow months are already sold.</p>"""),

            ("Restaurants, retail and events", f"""<p>This group lives on the event calendar. December is the biggest month for most restaurants and boutiques in Houston, between holiday parties, gift shopping and family in town. Our {L(HOLIDAY, 'holiday marketing checklist')} covers that stretch week by week.</p>
<p>Rodeo season changes traffic patterns across the city from late February into March, and not only near NRG. Spring patio season is short but real. Then August heat flattens foot traffic at outdoor shopping areas like Market Street and Hughes Landing in The Woodlands, while back-to-school spending lifts retail and family dining for a few weeks. Our {L(BTS, 'back-to-school marketing guide for The Woodlands')} covers that window.</p>
<p>For restaurants, the slow-season answer is usually catering, private dining and weekday programming. Our {L('/blog/restaurant-marketing-the-woodlands-houston/', 'restaurant marketing guide')} has the detail.</p>"""),

            ("How do you find your own seasonal pattern?", f"""<p>Industry averages are a start. Your business has its own curve, and it’s probably sitting in your accounting software already.</p>
<!--fig:find-->
<p>A few notes on each source.</p>
<p><b>Your invoices.</b> Pull three years of revenue or job counts by month. One year lies (one odd storm or freeze skews it). Three years shows the shape.</p>
<p><b>Google Trends.</b> Set location to Houston, pick five years, and search your main service terms. {SRC['trends']} normalizes the data and scales it from 0 to 100, so it shows shape, not volume. That’s exactly what you want here.</p>
<p><b>Keyword Planner.</b> Inside Google Ads, under Tools, Keyword Planner shows monthly search volume for the last 12 months for Houston-area terms. It’s rough but directionally useful.</p>
<p><b>Google Business Profile performance.</b> Calls, direction requests and website clicks by month show local demand without ad spend muddying it.</p>
<p><b>GA4.</b> Sessions and conversions by month, split by organic versus paid. Our {L('/blog/track-form-submissions-phone-calls-ga4-google-ads/', 'GA4 tracking guide')} covers getting conversions recorded correctly.</p>
<p>Lay them on one chart. The gap between when searches start rising and when your revenue rises is your lead time, and that gap tells you when campaigns should launch.</p>"""),

            ("How far ahead should you start a seasonal campaign?", f"""<p>Longer than most people think, and longer for bigger purchases. A $90 tune-up gets booked a week out. A $70,000 pool gets designed months before anyone digs.</p>
<!--fig:lead-->
<p>These are lead times we use as starting points when planning, not hard rules. A short way to set yours: take the gap between search interest rising and revenue rising, add two weeks for ad accounts to learn, and add time for creative production if you need new photos or video.</p>
<p>Search ads can start fairly late because they catch demand that already exists. Social ads, video, direct mail and SEO content need the most runway. A blog post or landing page published in May for a July peak is usually too late to rank; we’d publish in February. Our {L('/blog/eddm-direct-mail-cost-the-woodlands-houston/', 'EDDM direct mail guide')} covers print lead times, which run several weeks once you include design, printing and USPS delivery.</p>"""),

            ("Should you cut ad spend in the slow season?", f"""<p>Trim it. Don’t kill it.</p>
<p>Turning everything off in the slow months has a few costs that don’t show up right away. Google Ads Smart Bidding loses recent conversion data and has to relearn when you restart, usually right when you need it most. Your competitors keep the branded and service searches that do happen. And you lose the cheapest clicks of the year, because fewer advertisers are in the auction.</p>
<!--fig:spend-->
<p>What we do instead is shape the budget. Keep search running at a lower daily budget, move part of the spend into remarketing and email, and point the rest at slow-season offers. Then ramp in steps of 20% to 30% a week ahead of the peak rather than doubling overnight.</p>
<p>One tool gets misused a lot here. Google’s seasonality adjustments tell Smart Bidding to expect a conversion rate change for a short event. {SRC['season']} says they’re ideal for events of one to seven days and may be less effective beyond 14, and that Smart Bidding already accounts for many seasonal patterns. So use them for a three-day sale or a one-week freeze push, not for “summer.” For long seasons, adjust budgets and targets instead. Our {L('/blog/small-business-guide-google-ads-2026/', 'Google Ads guide for small businesses')} covers bid strategy basics, and the {L('/blog/set-a-marketing-budget-small-business/', 'marketing budget guide')} covers how to set the annual total.</p>"""),

            ("What to do in the slow months", f"""<p>Slow months are where the next busy season gets set up. A list we work through with clients each year:</p>
<!--fig:slow-->
<p>Reviews deserve a special mention. Ask every busy-season customer for a review while the job is fresh, and you go into the slow months with a stronger map pack presence than you had in spring. Our {L('/blog/complete-guide-google-reviews/', 'Google reviews guide')} has request scripts that work.</p>
<p>And use the quiet to fix the website. Nobody wants to rebuild a booking page in July when the phones are ringing. Updating service pages, page speed and seasonal landing pages in the off-season is the cheapest time to do it.</p>"""),

            ("Build a one-page seasonal plan", f"""<p>Here’s the version we’d want every Houston owner to have pinned above the desk. One row per month. For each: expected demand (high, medium, low, based on your own three-year data), the main message, the offer, which channels are on, and the budget as a share of the year.</p>
<p>Add two “break glass” rows that don’t belong to a month: what you’ll do if a hard freeze is forecast, and what you’ll do if a named storm heads for the Gulf Coast. Those plans are worth writing in calm weather. Then check the dated calendar in our {L(CAL, '2027 Houston marketing calendar')} for the specific events and school dates that move your months around.</p>
<p>If you’d rather have a senior strategist build that plan with you around your numbers, <a href="/contact/">get in touch</a>. We work with businesses across The Woodlands and Greater Houston on {L('/services/search-marketing/', 'search')}, {L('/services/paid-social-advertising/', 'paid social')} and the rest of the mix.</p>"""),
        ],
        "faq": [
            ("What is the slowest month for small businesses in Houston?",
             "It depends on the industry. For many Houston service and retail businesses, January and late August are the two slowest stretches: January because holiday spending is over and insurance deductibles reset, August because the heat keeps people indoors and families are focused on school. HVAC is the exception in August. Pull three years of your own monthly revenue to find your actual low points before planning around them."),
            ("When should a Houston HVAC company start marketing for summer?",
             "Start in March and April with tune-up and maintenance plan campaigns, and have replacement and financing offers running by late April. Demand for AC repair in Houston usually climbs sharply with the first run of 90-plus degree days in May. Waiting for that jump means buying clicks at the year's highest prices while your crews are already booked. Spring work also builds the remarketing lists you'll use all summer."),
            ("Does Houston weather really change what people search for?",
             "Yes, and quickly. Heat waves lift AC repair searches, freezes lift burst pipe and plumbing searches, and storms lift roofing, tree removal and water damage searches within hours. Google Trends set to the Houston area shows this clearly across five years of data. Weather-driven businesses should keep freeze and storm ad groups built and paused year-round so they can switch them on the moment a forecast changes."),
            ("Should I stop running Google Ads during my slow season in The Woodlands?",
             "Usually not entirely. Cutting to zero means Smart Bidding loses recent data and must relearn when you restart, and competitors keep the searches that still happen. Most businesses do better lowering daily budgets, shifting money to remarketing and slow-season offers, then ramping up in steps a few weeks before the peak. Clicks are often cheaper in the off-season because fewer advertisers are bidding."),
            ("How do I use Google Trends to plan seasonal marketing for a Houston business?",
             "Open Google Trends, set the location to the Houston metro area and the time range to five years, then enter your main service terms. The chart shows relative interest on a 0 to 100 scale, which reveals when demand rises and falls each year. Compare that with your own monthly revenue. The gap between search interest rising and revenue rising is your lead time for launching campaigns."),
        ],
        "figures": {
            "anchors": {
                "type": "stats",
                "title": "Four dates that shape a Houston business year",
                "stats": [["Feb 15", "average last freeze at the official Houston station"], ["Jun 1", "start of Atlantic hurricane season, through Nov 30"], ["Aug 12", "Conroe ISD’s first day of school in 2026"], ["Dec 9", "average first freeze at Bush Intercontinental"]],
                "note": "Sources: KPRC Click2Houston citing NWS Houston records; Community Impact on Conroe ISD’s 2026-27 calendar.",
                "alt": "Stats showing the freeze dates, hurricane season start and Conroe ISD school start that drive seasonal marketing in Houston and The Woodlands",
                "caption": "Weather and school dates move more Houston demand than the holidays do for most service businesses.",
            },
            "demand": {
                "type": "columns",
                "title": "What an HVAC company’s year can look like",
                "sub": "Relative monthly demand for AC repair and replacement, peak month = 100",
                "labels": ["J", "F", "M", "A", "M", "J", "J", "A", "S", "O", "N", "D"],
                "values": [22, 20, 30, 45, 72, 92, 100, 98, 78, 45, 25, 28],
                "highlight": [5, 6, 7],
                "y_label": "Demand",
                "note": "Illustrative example based on typical Houston patterns. Check Google Trends and your own invoices for your curve.",
                "alt": "Column chart of seasonal HVAC demand by month for a business in Houston and The Woodlands, peaking June through August",
                "caption": "The cheapest months to win summer customers are March and April, before the curve turns up.",
            },
            "freeze": {
                "type": "map",
                "title": "Freeze season isn’t the same across Greater Houston",
                "sub": "Inland and northern suburbs tend to see more freeze nights than the coast",
                "highlight": ["Conroe", "Magnolia", "Montgomery", "Willis", "The Woodlands", "Tomball"],
                "note": "Bush (official Houston site) averages a last freeze about Feb 15; Hobby about Jan 26 over 30 years, per KPRC.",
                "alt": "Map of Greater Houston highlighting Conroe, Magnolia, Montgomery and The Woodlands where seasonal freeze risk runs longer",
                "caption": "A lawn or pool business serving both Magnolia and Pearland is running two slightly different seasons.",
            },
            "find": {
                "type": "steps",
                "title": "Find your own seasonal curve in an afternoon",
                "sub": "Five sources, one chart",
                "steps": [["Invoices", "Three years of revenue or job counts by month from your accounting software."], ["Google Trends", "Houston metro, five years, your main service terms. Look at shape, not volume."], ["Keyword Planner", "Monthly search volume for Houston-area terms over the last 12 months."], ["Business Profile", "Calls, direction requests and website clicks by month."], ["Overlay and mark", "Put them on one chart. The gap between searches rising and revenue rising is your lead time."]],
                "alt": "Five steps to find the seasonal demand pattern for a business in Houston or The Woodlands using invoices, Google Trends and Business Profile data",
                "caption": "One year of data lies. Three years shows the real shape.",
            },
            "lead": {
                "type": "bars",
                "title": "How far ahead to start, by purchase size",
                "sub": "Weeks before the peak to launch campaigns",
                "items": [["Pool builds, remodels", 12, "10 to 12 wks"], ["Wedding and event venues", 10, "8 to 12 wks"], ["Holiday parties and catering", 9, "8 to 10 wks"], ["Back-to-school services", 7, "6 to 8 wks"], ["HVAC tune-ups and plans", 6, "4 to 6 wks"], ["Lawn and pest season", 3, "2 to 4 wks"]],
                "highlight": [0],
                "note": "Our planning ranges from accounts we’ve run, not survey data. Add time for new photos or video.",
                "alt": "Bar chart of seasonal campaign lead times by industry for businesses in Houston and The Woodlands",
                "caption": "Bigger purchases need longer runways, and SEO content needs the longest of all.",
            },
            "spend": {
                "type": "compare",
                "title": "Slow season: going dark vs. shaping spend",
                "left": {"title": "Turn everything off", "items": ["Smart Bidding loses recent data", "Competitors keep the searches that still happen", "Relearning period hits right at the peak", "No remarketing list built for the busy season"]},
                "right": {"title": "Shape the budget", "items": ["Search stays on at a lower daily budget", "Money shifts to remarketing, email and off-season offers", "Ramp 20% to 30% a week before the peak", "Seasonality adjustments only for 1 to 7 day events"]},
                "alt": "Comparison of turning ads off versus shaping ad spend in the slow season for Houston and The Woodlands businesses",
                "caption": "Off-season clicks are often the cheapest of the year because fewer advertisers bid.",
            },
            "slow": {
                "type": "checklist",
                "title": "Slow-season checklist",
                "sub": "Work done now that pays off at the peak",
                "items": ["Sell maintenance plans or memberships", "Offer prebooking for the busy season", "Ask every recent customer for a review", "Update service and seasonal landing pages", "Fix page speed and booking flow", "Clean and grow the email list", "Shoot photos and video for next season", "Build paused freeze and storm campaigns", "Hire and train before the rush"],
                "alt": "Checklist of slow-season marketing tasks for small businesses in Houston and The Woodlands",
                "caption": "The slow months are when the next busy season gets sold.",
            },
        },
    },

    # ------------------------------------------------------------------ post 2: holiday checklist
    {
        "slug": "holiday-marketing-checklist",
        "date": "2026-03-12",
        "modified": "2026-11-28",
        "title": "Holiday Marketing Checklist for Houston and The Woodlands Businesses: September to January",
        "seo_title": "Holiday Marketing Checklist for Houston Businesses",
        "desc": "A month-by-month holiday marketing checklist for Houston and The Woodlands businesses: offers, Google hours, email rules, shipping cutoffs, ads and January.",
        "category": "Local marketing",
        "icons": ["Google Business Profile", "Meta", "Google Ads"],
        "art": "b4",
        "hero": "cart",
        "hero_alt": "Illustration of a shopping cart for a holiday marketing checklist for businesses in Houston and The Woodlands",
        "related": ["boutique-retail-store-marketing-the-woodlands", "email-marketing-basics", "seasonal-marketing-greater-houston"],
        "sections": [
            (None, f"""<p>If it’s already Thanksgiving weekend when you find this, skip down to the December section and do those items this week. Everything above it is for next year.</p>
<p>Everyone else, start in September. The holiday season is short, crowded and expensive to advertise in, and almost every holiday problem we get called about started as prep that was left too late: wrong hours on Google, a promo email that went to spam, ads launched the week every national retailer bid up the auction.</p>
<p><b>Short answer:</b> a holiday marketing checklist for a Houston business runs in five windows. September is offers, budget and creative. October is your website, Google Business Profile hours and email list. November is launch, around Black Friday and Small Business Saturday. December is shipping cutoffs and last-minute pushes. January is follow-up, reviews and repeat customers.</p>
<p>This is the holiday stretch only. For the rest of the year, see our {L(SEASONAL, 'guide to seasonal demand by industry in Greater Houston')}, and for every 2027 date in one place, the {L(CAL, '2027 Houston marketing calendar')}.</p>"""),

            ("How big is the holiday season for Houston businesses?", f"""<p>Big enough that a weak December can sink a retailer’s year. {SRC['nrfhol']} expects November and December sales to grow 4.2% over 2025 to about $1.013 trillion, with 325,000 to 375,000 seasonal hires nationwide.</p>
<!--fig:size-->
<p>Service businesses feel it differently. A plumber’s Thanksgiving week is full of kitchen drains. Dentists and dermatologists fill up as patients use benefits before January resets them. Restaurants live on private parties. Med spas and salons sell gift cards. Very few local businesses in The Woodlands, Katy or Sugar Land get to ignore the season entirely.</p>"""),

            ("Holiday dates for 2026 and 2027", f"""<p>The dates that matter most for planning. Thanksgiving falls on the fourth Thursday of November, so the whole Black Friday cluster moves each year.</p>
<div class="bp-tbl"><table>
<thead><tr><th>Date</th><th>2026</th><th>2027</th><th>What to do</th></tr></thead>
<tbody>
<tr><td>Thanksgiving</td><td>Thu, Nov 26</td><td>Thu, Nov 25</td><td>Set special hours; plumbers and caterers staff up</td></tr>
<tr><td>Black Friday</td><td>Fri, Nov 27</td><td>Fri, Nov 26</td><td>Main sale opens; email the list early morning</td></tr>
<tr><td>Small Business Saturday</td><td>Sat, Nov 28</td><td>Sat, Nov 27</td><td>In-store event, local social push, Google posts</td></tr>
<tr><td>Cyber Monday</td><td>Mon, Nov 30</td><td>Mon, Nov 29</td><td>Online offer, last call email in the evening</td></tr>
<tr><td>USPS Ground Advantage cutoff</td><td>Thu, Dec 17</td><td>Check USPS in September</td><td>“Order by” banner on site and in emails</td></tr>
<tr><td>USPS Priority Mail cutoff</td><td>Fri, Dec 18</td><td>Check USPS in September</td><td>Switch messaging to pickup and gift cards</td></tr>
<tr><td>USPS Priority Mail Express cutoff</td><td>Sat, Dec 19</td><td>Check USPS in September</td><td>Last shipping push</td></tr>
<tr><td>Christmas Day</td><td>Friday</td><td>Saturday</td><td>Special hours; digital gift cards right up to the day</td></tr>
<tr><td>New Year’s Day</td><td>Fri, Jan 1, 2027</td><td>Sat, Jan 1, 2028</td><td>Special hours; January offers go live</td></tr>
</tbody></table></div>
<p>Shipping cutoffs are from {SRC['usps']} for the contiguous U.S. USPS usually publishes the next year’s dates in September.</p>"""),

            ("September: offers, budget and creative", f"""<p>September feels early. It isn’t. This is when you make the decisions that everything else depends on.</p>
<!--fig:sept-->
<p><b>Pick offers that protect margin.</b> A 40% off sitewide sale is a national retailer’s game. Local businesses usually do better with a gift-with-purchase, a bundle, a bonus gift card (“buy $100, get a $20 card for January”), or early access for the email list. The bonus card has a nice side effect: it brings people back in your slowest month.</p>
<p><b>Get gift cards right.</b> Under federal rules, per the {SRC['cfpb']}, gift cards generally can’t expire in less than five years, and they can’t carry inactivity fees in the first 12 months. Print terms clearly and make sure your point-of-sale system can sell digital cards, because last-minute shoppers will want them on December 23.</p>
<p><b>Set the budget.</b> Holiday ad costs run higher than the rest of the year because national brands flood Meta and Google from mid-November. In accounts we’ve run, the fix is starting earlier with a lower daily budget and building remarketing audiences in October, so November spend goes to people who already know you.</p>
<p><b>Book the shoot.</b> Holiday photos and short videos of your actual store, team, products or dining room beat stock every time. Shoot in September or early October, while you still have time to edit.</p>
<p><b>Restaurants and venues:</b> holiday party bookings for December often start in September and October. Get your private dining page and inquiry form up now. Our {L('/blog/restaurant-marketing-the-woodlands-houston/', 'restaurant marketing guide')} covers private events.</p>"""),

            ("October: website, Google Business Profile and email list", f"""<p><b>Website.</b> Build one holiday page with your offers, gift cards, hours, shipping and pickup deadlines, and link to it from the homepage. Check it on a phone. Speed matters more than usual because more of your traffic is mobile and impatient; our post on {L('/blog/how-fast-should-your-website-load/', 'how fast your website should load')} has the targets.</p>
<p><b>Google Business Profile special hours.</b> This is the most skipped item on the list and the one that causes the angriest reviews. Set holiday hours for Thanksgiving, Christmas Eve, Christmas, New Year’s Eve and New Year’s Day. {SRC['gbphours']} recommend confirming hours for official holidays even if they match your regular schedule, which tells customers (and Google) the hours are accurate.</p>
<!--fig:gbp-->
<p>Also add a holiday offer post and fresh photos to your profile. Our {L('/blog/google-business-profile-number-one-asset/', 'Google Business Profile guide')} covers posts and photos in detail.</p>
<p><b>Email list.</b> Clean it before you need it. {SRC['gmail']} define a bulk sender as anyone sending close to 5,000 or more messages a day to personal Gmail accounts, and require SPF, DKIM and DMARC, a one-click unsubscribe for marketing mail, and a user-reported spam rate under 0.1% (never reaching 0.3%). Gmail said it was ramping up enforcement in November 2025. Even if you’re smaller than that, the same practices keep you out of spam folders. Remove addresses that haven’t opened in a year, and send a couple of normal emails in October so your first holiday email isn’t a cold start. Our {L('/blog/email-marketing-basics/', 'email marketing basics')} post has more.</p>
<p><b>Text messages.</b> Only text people who opted in. Texas tightened its rules with {SRC['sb140']}, which brought marketing texts under the state’s telephone solicitation law. Read our {L('/blog/sms-marketing-small-business-texas-rules/', 'Texas SMS marketing rules')} before you send a single holiday text.</p>
<p><b>Tracking.</b> Test that online sales, calls and form fills record correctly in GA4 and your ad accounts. Finding a broken tag on December 10 is a bad day.</p>"""),

            ("When should Houston businesses start holiday ads?", f"""<p>For most local businesses, start light in late October and ramp through November. Searches for gifts and holiday services build gradually, and getting your ads running before the Black Friday crush gives the platforms time to learn.</p>
<!--fig:pacing-->
<p>Black Friday through Cyber Monday is the one stretch where Google’s seasonality adjustments make sense for online sellers. {SRC['season']} says they suit short events of one to seven days, so a four-day sale fits. Set it only if you expect conversion rates to jump well above normal, and don’t use one for the whole of December.</p>
<p>On Meta, refresh creative every two to three weeks in a small local audience. Ads that show the same people the same image five times a week stop working fast. Use remarketing lists built in October, and split your audience: people who bought last year get a different message from people who’ve never heard of you.</p>
<p>On Small Business Saturday, the local angle is your advantage. Shoppers at Market Street, Hughes Landing, Old Town Spring or downtown Conroe are out on purpose to buy local. Post on your Business Profile and social the day before and the morning of, with your hours and one clear reason to visit.</p>"""),

            ("December: shipping, pickup and the last-minute shopper", f"""<p><b>Put the shipping cutoff everywhere.</b> Your site banner, your emails and your social posts should say “Order by December 17 for Christmas delivery” (using the current year’s USPS dates), then switch to pickup, local delivery and gift cards.</p>
<p><b>Offer local pickup or delivery.</b> For a Woodlands or Spring shop, “order by 2 p.m., pick up by 5” is a real advantage over national retailers in the last week. Draw your delivery area by drive time, not miles.</p>
<!--fig:radius-->
<p><b>Push digital gift cards from December 20.</b> This is the most reliable last-minute offer for restaurants, salons, med spas and gyms. One email and one social post a day, the last few days before Christmas, is reasonable.</p>
<p><b>Extend hours and say so.</b> If you’re open late, update Google special hours and post it. “Open until 8 p.m. through December 23” is useful information for someone shopping on their phone at a red light on Woodlands Parkway.</p>
<p><b>Have a freeze plan.</b> The average first freeze at Bush is around December 9, per {SRC['firstfreeze']}. If a hard freeze hits during your busiest week, decide in advance whether you close, delay deliveries or shift to online. Plumbers and HVAC companies should have freeze ads built and ready.</p>"""),

            ("Holiday marketing for service businesses", f"""<p>Not every business sells gifts. For service companies, the holidays are a different checklist.</p>
<!--fig:service-->
<p>A dental office in Kingwood or a physical therapy clinic in Sugar Land should be emailing patients in November about using benefits before January 1. An HVAC company can run heating tune-ups and freeze-prep offers. A cleaning company can sell pre-party and post-party cleans. A law or CPA firm can use December to book year-end planning meetings. Each gets one clear, seasonal reason to call now.</p>"""),

            ("January: follow-up turns holiday buyers into regulars", f"""<p>The work most businesses skip is the work that pays the longest.</p>
<!--fig:january-->
<p>Send a thank-you email to everyone who bought in November and December. Ask for reviews from happy customers in the first two weeks of January while the experience is fresh; our {L('/blog/complete-guide-google-reviews/', 'Google reviews guide')} has request scripts. Remind gift card recipients to use them, which brings new customers through your door in a slow month. Then run a short post-mortem: which offers sold, which emails got opened, which ads produced real sales, and what you’ll change next year.</p>
<p>Write those notes down in January. In September, you won’t remember.</p>"""),

            ("What should holiday emails and posts actually say?", f"""<p>Less than you think. The holiday inbox is a mess, and the emails that get opened read like a note from a shop the customer already likes, not a circular.</p>
<p>Subject lines we’d test for a boutique near Market Street (swap in your own details):</p>
<ul>
<li>“Early access for our list: holiday sale opens Thursday night”</li>
<li>“Saturday is Small Business Saturday. Here’s what we’re doing”</li>
<li>“Order by Dec. 17 for Christmas delivery (or pick up through the 23rd)”</li>
<li>“Still shopping? Gift cards arrive in your inbox in two minutes”</li>
</ul>
<p>Each one carries a date or a deadline and a reason to open now. Notice that none of them says “HUGE SALE.” Spam filters and tired shoppers both ignore that.</p>
<p>A Small Business Saturday post for your Business Profile and Instagram can be this short:</p>
<blockquote><p>“Open 9 to 6 this Saturday on Market Street. Coffee from 9 to noon, a free gift with every purchase over $50, and the gift wrapping is on us. Come say hi.”</p></blockquote>
<p>Hours, a specific perk, a place. That’s the whole job.</p>
<p>How often to send: for most local retailers, one or two emails a week through November, a burst of three or four between Black Friday and Cyber Monday, then one a week until the last-minute gift card push. Restaurants and service businesses can send less. Watch unsubscribes and spam complaints after every send; if either jumps, slow down. Sending more email to a list that’s already annoyed is how good domains end up in spam folders right before Christmas.</p>
<p>Write the whole sequence in October, load it into your email tool and schedule it. December is not the month to be writing copy at 11 p.m.</p>"""),

            ("Holiday marketing mistakes we see in Houston", f"""<ul>
<li>Wrong hours on Google on Christmas Eve. Every year.</li>
<li>The first email in six months is the Black Friday email, and it lands in spam.</li>
<li>Launching ads the Monday before Thanksgiving, at peak prices, with no audience history.</li>
<li>Discounting so deep the busiest month of the year makes no money.</li>
<li>No digital gift card option, so last-minute shoppers go elsewhere.</li>
<li>Texting customers who never opted in.</li>
<li>No January follow-up, so holiday buyers stay one-time buyers.</li>
</ul>
<p>Retailers can find more in our {L('/blog/boutique-retail-store-marketing-the-woodlands/', 'boutique retail marketing guide')}, and online sellers should look at the {L('/blog/ecommerce-email-sms-flows-klaviyo/', 'email and SMS flows post')} for automations that run through the season. If you want a senior strategist to build next season’s plan around your offers and numbers, <a href="/contact/">get in touch</a>.</p>"""),
        ],
        "faq": [
            ("When should a Houston business start holiday marketing?",
             "Planning should start in September: offers, budget, gift cards and photography. Website updates, Google Business Profile holiday hours and email list cleanup belong in October. Ads can start at a low budget in late October and ramp through November, so the platforms have learned before Black Friday drives costs up. Restaurants and venues taking holiday party bookings should start promoting private events in September."),
            ("How do I set holiday hours on Google for my business in The Woodlands?",
             "Open your Business Profile, choose Edit profile, then Hours, then Edit next to Special hours. Pick the holiday date, set your open and close times or mark it closed, and save. Google recommends confirming hours for official holidays even when they're unchanged. Do it for Thanksgiving, Christmas Eve, Christmas Day, New Year's Eve and New Year's Day, ideally in October."),
            ("What are the USPS holiday shipping deadlines for 2026?",
             "For delivery by Christmas in the contiguous U.S., USPS recommended mailing by December 17 for Ground Advantage and First-Class Mail, December 18 for Priority Mail and December 19 for Priority Mail Express. Put the earliest cutoff that applies to your shipping method on your website and in emails, then switch your messaging to local pickup, delivery and gift cards once it passes."),
            ("Is Small Business Saturday worth promoting for a local shop in Houston?",
             "Yes, for most local retailers, restaurants and service businesses with a storefront. Shoppers go out that day specifically to buy local, so you're competing with fewer national brands for attention. Post your hours and one clear reason to visit on your Google Business Profile and social channels the day before and the morning of, and send one email to your list. A small in-store event or gift-with-purchase helps."),
            ("Can gift cards expire in Texas?",
             "Under federal rules, gift cards generally can't be sold with an expiration date less than five years out, and they can't charge inactivity or service fees during the first 12 months. Texas businesses selling gift cards should print the terms clearly, keep the receipt process simple, and offer digital cards for last-minute shoppers. Ask your attorney or accountant about state-specific rules for unclaimed balances."),
        ],
        "figures": {
            "size": {
                "type": "stats",
                "title": "The 2026 holiday season in four numbers",
                "stats": [["$1.01T", "forecast U.S. holiday sales, Nov 1 to Dec 31"], ["4.2%", "forecast growth over 2025"], ["Dec 17", "USPS Ground Advantage cutoff for Christmas"], ["0.3%", "Gmail spam rate your email must never reach"]],
                "note": "Sources: NRF (Oct 15, 2026), USPS (Sept 22, 2026), Gmail sender guidelines.",
                "alt": "Stats on 2026 holiday sales, shipping cutoffs and email rules for businesses in Houston and The Woodlands",
                "caption": "A bigger season also means a more crowded, more expensive one for local advertisers.",
            },
            "sept": {
                "type": "checklist",
                "title": "September holiday checklist",
                "sub": "Decisions that everything else depends on",
                "items": ["Choose offers that protect margin", "Bonus gift card for January visits", "Digital gift cards set up and tested", "Holiday ad budget set by week", "Photo and video shoot booked", "Private event and party page live", "Staffing plan for peak weeks", "Holiday email and social calendar drafted"],
                "alt": "September holiday marketing checklist for small businesses in Houston and The Woodlands",
                "caption": "September feels early. For holiday party bookings and creative, it’s on time.",
            },
            "gbp": {
                "type": "steps",
                "title": "Set holiday hours on Google Business Profile",
                "sub": "Do this in October for every holiday date",
                "steps": [["Open your profile", "Search your business name on Google while signed in, or open Business Profile Manager."], ["Edit profile, then Hours", "Find the Business hours section."], ["Special hours", "Click Edit next to Special hours and pick the date."], ["Set or close", "Enter open and close times, or leave Closed checked. Confirm even unchanged holidays."], ["Save and post", "Save, then add a Google post with your holiday hours and offer."]],
                "alt": "Steps to set holiday special hours on Google Business Profile for a business in The Woodlands or Houston",
                "caption": f"Based on {SRC['gbphours']}. Wrong holiday hours cause some of the angriest reviews we see.",
            },
            "pacing": {
                "type": "columns",
                "title": "Holiday ad budget by week",
                "sub": "Share of holiday ad spend, late October through December",
                "labels": ["Oct 26", "Nov 2", "Nov 9", "Nov 16", "Nov 23", "Nov 30", "Dec 7", "Dec 14", "Dec 21"],
                "values": [35, 45, 55, 70, 100, 75, 70, 80, 50],
                "highlight": [4],
                "y_label": "Relative spend",
                "note": "Illustrative example for a local retailer. Service businesses often flatten the November peak.",
                "alt": "Column chart of weekly holiday ad budget pacing for a retailer in Houston and The Woodlands",
                "caption": "Start early at a low budget, peak at Black Friday week, push again before the shipping cutoff.",
            },
            "radius": {
                "type": "map",
                "title": "A last-week delivery area drawn by drive time",
                "sub": "Example for a gift shop based in The Woodlands",
                "highlight": ["The Woodlands", "Shenandoah", "Spring", "Conroe", "Tomball", "Magnolia"],
                "note": "Illustrative example. Base it on where your driver can get and back in an afternoon.",
                "alt": "Map of a holiday local delivery area around The Woodlands, Spring, Conroe, Tomball and Magnolia in Greater Houston",
                "caption": "After the shipping cutoffs pass, local pickup and delivery are your edge over national retailers.",
            },
            "service": {
                "type": "compare",
                "title": "Retail vs. service holiday playbooks",
                "left": {"title": "Retail and gifts", "items": ["Black Friday and Small Business Saturday offers", "Shipping cutoffs on every page", "Gift cards and bundles", "Last-minute pickup and delivery"]},
                "right": {"title": "Service businesses", "items": ["Use-your-benefits reminders before Jan 1", "Freeze prep and heating tune-ups", "Pre-party and post-party services", "Year-end planning meetings for B2B"]},
                "alt": "Comparison of holiday marketing tactics for retailers and service businesses in Houston and The Woodlands",
                "caption": "Service businesses still get a holiday season. It just has a different reason to call.",
            },
            "january": {
                "type": "funnel",
                "title": "Holiday buyers to repeat customers",
                "stages": [["Holiday customers", "400"], ["Thank-you email opened", "180"], ["Leave a review", "40"], ["Return with gift card or offer", "90"], ["Visit again by March", "60"]],
                "note": "Illustrative example. Your numbers depend on list quality and offer.",
                "alt": "Funnel showing holiday customers turning into repeat customers after January follow-up for a business in The Woodlands, Houston",
                "caption": "January follow-up is the cheapest marketing of the year, because the customers are already yours.",
            },
        },
    },

    # ------------------------------------------------------------------ post 3: back-to-school, The Woodlands
    {
        "slug": "back-to-school-marketing-woodlands",
        "date": "2026-03-05",
        "modified": "2026-11-28",
        "title": "Back-to-School Marketing for The Woodlands Businesses: Timeline, Targeting and Ideas That Work",
        "seo_title": "Back-to-School Marketing for The Woodlands Businesses",
        "desc": "Back-to-school marketing for The Woodlands and north Houston: when parents start shopping, which businesses get the bump, targeting, ad ideas and timing.",
        "category": "Local marketing",
        "icons": ["Google Ads", "Facebook", "Google Business Profile"],
        "art": "b5",
        "hero": "pins",
        "hero_alt": "Illustration of map pins for back-to-school marketing for businesses in The Woodlands and north Houston",
        "related": ["tutoring-center-marketing-houston", "private-school-enrollment-marketing-the-woodlands-houston", "seasonal-marketing-greater-houston"],
        "sections": [
            (None, f"""<p>$863.86. That’s what families with kids in elementary through high school planned to spend on back-to-school in 2026, according to {SRC['nrfbts']}. K-12 spending nationally hit a record $43.3 billion. And 62% of shoppers had already started by early July.</p>
<p>In The Woodlands, that early start runs into a hard deadline. Conroe ISD, which covers most of the community, started classes on August 12, 2026, per {SRC['cisdcal']}. So the real window is about six weeks, from early July to mid-August, followed by a second, quieter wave in September when families settle into routines.</p>
<!--fig:spend-->
<p><b>Short answer:</b> back-to-school marketing in The Woodlands works best when it starts in early July, peaks around the Texas sales tax holiday in early August and the first day of school in mid-August, then shifts in September to routine services like tutoring, activities, dental checkups and after-school care. Target by school zone and child age, not just ZIP code.</p>
<p>This guide covers the timeline, the districts, which businesses get the biggest bump and how to reach parents. For the exact 2027 start dates for Conroe, Katy, Cy-Fair and other districts, see our {L(CAL, '2027 Houston marketing calendar')}.</p>"""),

            ("When do Woodlands families start back-to-school shopping?", f"""<p>Earlier than most local businesses start advertising. NRF’s survey found most shoppers start before mid-July, and plenty of Woodlands families are buying uniforms, shoes and supplies before they leave for summer vacation.</p>
<!--fig:timeline-->
<p>The Texas sales tax holiday is the anchor for retailers. In 2026 it ran August 7 to 9, and most clothing, footwear, school supplies and backpacks under $100 were tax-free, whether bought in store, online, by phone or by mail. The {SRC['taxhol']} estimated $142.5 million in savings statewide. Dates and qualifying items are set by state law, so check the Comptroller’s site each summer.</p>
<p>For service businesses, the timing is different. Haircuts, physicals, eye exams and dental cleanings get booked in the last three weeks of July. Tutoring, music lessons and activities pick up after the first week of school, once families see their actual schedules. If you only advertise in August, you miss half of both.</p>"""),

            ("Which school districts serve The Woodlands?", f"""<p>More than one, and that matters for targeting. Most of The Woodlands is in Conroe ISD. Creekside Park, on the Harris County side, is in Tomball ISD, and Magnolia ISD sits to the west. Families in Spring, Shenandoah and the Grand Parkway corridor may be in Conroe, Spring, Klein or Tomball ISD depending on the street.</p>
<!--fig:districts-->
<p>Conroe ISD is growing. {SRC['cisdgrowth']} projects enrollment at almost 73,000 students by 2030-31. Kacy Arnold Elementary opened in August 2026 in Spring, and Grand Oaks Junior High is set to open in August 2027, per {SRC['cisdcal']}. New schools mean new families, new routines and new neighborhoods that haven’t picked their dentist, tutor or martial arts studio yet. Our {L('/blog/new-mover-marketing-the-woodlands-houston/', 'new mover marketing guide')} covers how to reach them.</p>
<p>Districts also set different calendars, so a business serving The Woodlands and Magnolia may see two slightly different back-to-school weeks. Check each district’s calendar each spring.</p>"""),

            ("Which businesses get the biggest back-to-school bump?", f"""<p>Retail gets the headlines, but plenty of service businesses do just as well. Here’s what Woodlands-area parents search for, roughly when, and the offer that tends to fit.</p>
<div class="bp-tbl"><table>
<thead><tr><th>Business</th><th>What parents search</th><th>Peak window</th><th>Offer that fits</th></tr></thead>
<tbody>
<tr><td>Clothing, shoes, uniforms</td><td>“school uniforms the woodlands,” “kids shoes near me”</td><td>Early July to tax-free weekend</td><td>Tax-free weekend event, bundle pricing</td></tr>
<tr><td>Hair salons and barbers</td><td>“kids haircut the woodlands”</td><td>Last 3 weeks of July</td><td>Back-to-school cut packages, online booking</td></tr>
<tr><td>Pediatric dental and orthodontics</td><td>“pediatric dentist near me,” “braces consultation”</td><td>June to early August</td><td>Summer checkup slots, free ortho consult</td></tr>
<tr><td>Optometrists</td><td>“kids eye exam spring tx”</td><td>July</td><td>Exam plus frames package</td></tr>
<tr><td>Pediatricians and urgent care</td><td>“sports physical near me,” “7th grade shots”</td><td>July to first week of school</td><td>Walk-in physicals, vaccine clinic hours</td></tr>
<tr><td>Tutoring and test prep</td><td>“math tutor the woodlands,” “SAT prep”</td><td>Late August to October</td><td>Free assessment, fall packages</td></tr>
<tr><td>Private schools</td><td>“private school the woodlands”</td><td>Spring for next year, August for late enrollees</td><td>Tours, scholarship and TEFA info</td></tr>
<tr><td>Dance, martial arts, music</td><td>“dance classes for kids near me”</td><td>Late August to September</td><td>Trial class, fall session sign-up</td></tr>
<tr><td>Daycare and after-school care</td><td>“after school care the woodlands”</td><td>June to August</td><td>Tour booking, pickup route info</td></tr>
<tr><td>Restaurants and meal prep</td><td>“family meal deals,” “kids eat free”</td><td>First weeks of school</td><td>Weeknight family deals, school lunch catering</td></tr>
</tbody></table></div>
<p>We have deeper guides for several of these: {L('/blog/tutoring-center-marketing-houston/', 'tutoring centers')}, {L('/blog/private-school-enrollment-marketing-the-woodlands-houston/', 'private schools')}, {L('/blog/dance-studio-marketing-the-woodlands-houston/', 'dance studios')}, {L('/blog/martial-arts-studio-marketing-the-woodlands-houston/', 'martial arts')}, {L('/blog/daycare-marketing-houston-the-woodlands/', 'daycare')}, {L('/blog/orthodontist-marketing-the-woodlands-houston/', 'orthodontists')} and {L('/blog/hair-salon-barbershop-marketing-the-woodlands-houston/', 'salons and barbers')}.</p>"""),

            ("Health requirements create predictable searches", f"""<p>Some back-to-school demand is created by rules, which makes it easy to plan around.</p>
<p>Every Texas seventh grader needs the meningococcal conjugate vaccine (MCV4) and one dose of Tdap to attend school, per {SRC['dshs7']}. That turns into a search spike for “7th grade shots” and “Tdap near me” every July. Student athletes need physicals under {SRC['uil']}, which drives “sports physical near me” searches before practices start in late July and early August.</p>
<p>For pediatricians, family practices and urgent care clinics in The Woodlands, Spring and Conroe, those are two of the most predictable campaigns of the year. Build a landing page for each, list walk-in or extended hours, and make online booking obvious. Keep health ads within Google and Meta’s health policies; our {L('/blog/urgent-care-clinic-marketing-houston/', 'urgent care marketing guide')} and {L('/blog/hipaa-compliant-marketing-healthcare-houston/', 'HIPAA-compliant marketing post')} explain the limits.</p>"""),

            ("Texas Education Freedom Accounts: new money for 2026-27", f"""<p>This is the biggest change in back-to-school spending in Texas in years. The 2026-27 school year is the first for Texas Education Freedom Accounts, the state’s education savings account program. According to {SRC['tefaci']}, about 102,000 students were awarded accounts. Most received $10,474 toward private school tuition and related costs, homeschool students up to $2,000, and students with disabilities up to $30,000 depending on need.</p>
<!--fig:tefa-->
<p>Families don’t get to spend it anywhere they like. Purchases go through an approved marketplace, which opened with more than 54,000 products and services from nearly 2,400 vendors, per {SRC['tefa']}. Private school funds arrive in installments: 25% on July 1, 25% on October 1, and 50% on February 1, 2027.</p>
<p>For private schools, tutors, therapy providers and education businesses in The Woodlands, two things follow. If you’re approved, say so in your ads, landing pages and Google Business Profile, because parents are searching for it. If you’re not, look at the provider requirements on EducationFreedom.Texas.gov before next year’s application window. Program details can change between years, so check the current rules before you build a campaign around them.</p>"""),

            ("How should a Woodlands business target back-to-school ads?", f"""<p><b>Google Ads.</b> Search catches parents who already know what they need. Build ad groups around specific services and include local terms: “kids haircut the woodlands,” “sports physical spring tx,” “after school program creekside park.” Add negatives early: jobs, careers, teacher, salary, free printable, homework help (unless you offer it), and district names when people are searching for district pages. Location targeting should match the area you serve, not all of Harris and Montgomery counties.</p>
<!--fig:keywords-->
<p><b>Meta.</b> Facebook and Instagram are good for reaching parents before they search. Meta’s detailed targeting options have narrowed over the past few years, so let your creative and location do most of the work. An ad showing real kids (with parental permission) at your studio, with a clear offer and the first day of school on screen, finds parents because everyone else scrolls past.</p>
<p>Sample ad copy for a martial arts studio near Research Forest:</p>
<blockquote><p>“Fall classes start August 24. Ages 5 to 12, right off Research Forest Drive. Try a free class this week and see if it fits your school-night schedule.”</p></blockquote>
<p><b>Google Business Profile.</b> Update hours for the school year (after-school hours matter), add a back-to-school post, and upload fresh photos. Parents check the map listing before they call.</p>
<p><b>Local channels.</b> School PTO directories, spirit nights, team sponsorships and community newsletters still reach Woodlands parents well. Our {L('/blog/local-sponsorships-youth-sports-the-woodlands-houston/', 'youth sports sponsorship guide')} covers how to make those pay off, and the {L('/blog/eddm-direct-mail-cost-the-woodlands-houston/', 'EDDM direct mail guide')} explains mailing by neighborhood.</p>"""),

            ("The September second wave", f"""<p>Most back-to-school marketing stops the day school starts. That’s a mistake for service businesses, because a second wave starts right after.</p>
<!--fig:waves-->
<p>Once families have their schedules, they figure out what isn’t working. A struggling student needs a tutor by late September. A kid who didn’t make the team wants dance or karate instead. Parents juggling carpool want a closer after-school program. Busy families eat out more on weeknights. This wave is quieter but often converts better, because the need is specific.</p>
<p>Run a separate September campaign with routine-based messaging: “Weeknight classes that fit around homework,” “Pickup from Conroe ISD campuses,” “Tutoring sessions after 4 p.m.” Our {L('/blog/music-lessons-school-marketing-the-woodlands-houston/', 'music school marketing guide')} has examples built around the fall session.</p>"""),

            ("Retailers and restaurants: making the tax-free weekend work", f"""<p>For shops, the sales tax holiday is the one weekend of the summer when parents are actively looking for a reason to buy. The state is already advertising it for you. Your job is to make sure families know you’re part of it and why they should come to you instead of a big-box store on I-45.</p>
<p>Things that work for local retailers in The Woodlands and Spring:</p>
<ul>
<li>Say it plainly: “Tax-free weekend starts Friday. Uniforms, shoes and backpacks under $100.” Parents search “tax free weekend the woodlands” and want to know who’s in.</li>
<li>Extend hours Friday night and Sunday afternoon, and update Google special hours to match.</li>
<li>Bundle by grade (“kindergarten starter kit,” “middle school uniform pack”) so the under-$100 limit is easy to hit per item.</li>
<li>Email your list the Monday before, and again Friday morning.</li>
<li>Offer something a big store can’t: fitting help, school-specific uniform knowledge, a free name label.</li>
</ul>
<p>Restaurants play a different game. The first two weeks of school change family schedules across north Houston. Lunch traffic near campuses shifts, weeknight dinners get rushed, and “kids eat free” searches climb. A weeknight family bundle, online ordering for pickup at 5:30, and a spirit night partnership with a nearby elementary school all fit the moment. Spirit nights in particular bring in families who live within a mile, which is exactly the customer a neighborhood restaurant wants to keep.</p>"""),

            ("A six-week back-to-school plan", f"""<p>Here’s how we’d lay it out for a service business in The Woodlands, counting back from a mid-August first day of school.</p>
<p><b>Week 1 (late June).</b> Pick one offer and one landing page per service. Update Google Business Profile hours and photos. Check that online booking works on a phone.</p>
<p><b>Week 2 (early July).</b> Launch search campaigns at a modest budget. Start Meta ads with real photos or short video of your space. Email past customers with the offer and a booking link.</p>
<p><b>Weeks 3 and 4 (mid to late July).</b> Increase search budgets as bookings pick up. Post twice a week on social. Send a reminder email to anyone who opened the first one but didn’t book.</p>
<p><b>Week 5 (tax-free weekend).</b> Retailers peak. Service businesses push last appointment slots before school starts.</p>
<p><b>Week 6 (first week of school).</b> Pause the “get ready” messaging and switch to routine-based ads for the September wave.</p>
<p>The plan isn’t complicated. What usually breaks it is starting in week 5.</p>"""),

            ("Measure it so next year is easier", f"""<p>Back-to-school is short, so you won’t get much data in one season. Track it carefully and you’ll know exactly what to repeat next July.</p>
<!--fig:funnel-->
<p>Tag every campaign with its season and offer, use a tracked phone number on ads and landing pages, and log every booking or enrollment with its source. In October, compare the cost per enrolled student or booked appointment across channels. Our {L('/blog/track-form-submissions-phone-calls-ga4-google-ads/', 'GA4 and Google Ads tracking guide')} covers setup.</p>
<p>Back-to-school is one window in a longer year. Our {L(SEASONAL, 'guide to seasonal demand by industry in Greater Houston')} covers the rest, and the {L(HOLIDAY, 'holiday marketing checklist')} picks up in September for the next big push.</p>
<p>Common mistakes we see: ads that start the week before school when the shopping is mostly done, one generic “back to school sale” message for every audience, no booking link for haircuts and physicals, and no September follow-up. If you’d like a senior strategist to build a back-to-school plan around your business and goals, <a href="/contact/">get in touch</a>.</p>"""),
        ],
        "faq": [
            ("When should businesses in The Woodlands start back-to-school marketing?",
             "Start in early July. National survey data shows most families begin shopping before mid-July, and Conroe ISD classes began August 12 in 2026. Retailers should build up to the Texas sales tax holiday in early August, while service businesses such as salons, pediatricians and dentists should promote July appointments. Tutoring, activities and after-school programs should run a second campaign in late August and September."),
            ("When is the Texas back-to-school sales tax holiday?",
             "In 2026 it ran Friday, August 7, through Sunday, August 9. Most clothing, footwear, school supplies and backpacks priced under $100 were exempt from state and local sales tax, whether bought in store, online, by phone or by mail. State law sets the dates and qualifying items, so check the Texas Comptroller's website each summer before building a campaign around the weekend."),
            ("What school district is The Woodlands, TX in?",
             "Most of The Woodlands is in Conroe ISD. Creekside Park, on the Harris County side, is in Tomball ISD, and Magnolia ISD borders the west side. Nearby Spring and Grand Parkway neighborhoods may fall in Conroe, Spring, Klein or Tomball ISD. Businesses targeting families should check which district calendar applies to the neighborhoods they serve, since start dates and breaks differ."),
            ("Can tutoring centers in Houston accept Texas Education Freedom Account funds?",
             "Approved providers can. Texas Education Freedom Account funds are spent through a state marketplace that opened in July 2026 with nearly 2,400 vendors, including tutoring groups and therapy providers. Businesses that want to accept the funds need to apply and be approved through EducationFreedom.Texas.gov. Approved providers should mention it clearly in ads, on landing pages and on their Google Business Profile."),
            ("What are good back-to-school promotion ideas for a small business near The Woodlands?",
             "Tie the offer to a real deadline or need: a tax-free weekend event for retailers, back-to-school haircut packages, walk-in sports physicals, free tutoring assessments, trial classes before fall sessions start, or weeknight family meal deals once school begins. Promote on Google search, Facebook and Instagram, your Google Business Profile and local school channels. Then run a September follow-up aimed at families adjusting their routines."),
        ],
        "figures": {
            "timeline": {
                "type": "steps",
                "title": "The back-to-school window in The Woodlands",
                "sub": "How demand moves from July to September",
                "steps": [["Early July", "Uniforms, shoes and supplies start. Book haircuts, exams and physicals."], ["Mid to late July", "Appointments fill. Sports physicals and 7th grade vaccines peak."], ["Tax-free weekend", "Early August. The anchor for clothing, shoes and supplies under $100."], ["First day of school", "Conroe ISD started Aug 12 in 2026. Shopping drops off fast."], ["Late Aug to Sept", "Second wave: tutoring, activities, after-school care, weeknight dining."]],
                "alt": "Timeline of back-to-school marketing windows for businesses in The Woodlands and north Houston from July to September",
                "caption": "Retail demand ends at the first day of school. Service demand gets a second wind.",
            },
            "districts": {
                "type": "map",
                "title": "School districts around The Woodlands",
                "sub": "Conroe ISD covers most of it; Creekside Park is Tomball ISD; Magnolia ISD to the west",
                "highlight": ["The Woodlands", "Conroe", "Tomball", "Magnolia", "Spring", "Shenandoah"],
                "note": "Simplified. District lines follow streets, not towns. Check the district map for the neighborhoods you serve.",
                "alt": "Map of school districts and towns around The Woodlands including Conroe, Tomball, Magnolia and Spring for back-to-school marketing",
                "caption": "A business serving several districts may see more than one back-to-school week.",
            },
            "tefa": {
                "type": "bars",
                "title": "Texas Education Freedom Account awards, 2026-27",
                "sub": "Maximum annual amounts by student type",
                "items": [["Homeschool students", 2000, "$2,000"], ["Private school students", 10474, "$10,474"], ["Students with disabilities", 30000, "up to $30,000"]],
                "highlight": [1],
                "note": "Source: Community Impact (June 11, 2026). Funds are spent through an approved state marketplace.",
                "alt": "Bar chart of Texas Education Freedom Account amounts for 2026-27 relevant to private schools and tutors in The Woodlands and Houston",
                "caption": "About 102,000 students were awarded accounts in the program’s first year.",
            },
            "keywords": {
                "type": "checklist",
                "title": "Back-to-school Google Ads setup",
                "sub": "For a service business near The Woodlands",
                "items": ["One ad group per service, not one for everything", "Local terms: the woodlands, spring tx, creekside park", "Negatives: jobs, careers, teacher, salary", "Negatives: free printable, district portal searches", "Location matches your real service area", "Ad schedule covers evenings when parents search", "Landing page with booking link and hours", "Call tracking on ads and landing pages"],
                "alt": "Checklist for setting up back-to-school Google Ads for a business in The Woodlands and Spring, TX",
                "caption": "Negatives keep budget away from teachers job-hunting and parents looking for the district portal.",
            },
            "waves": {
                "type": "compare",
                "title": "August shoppers vs. September routine-builders",
                "left": {"title": "August: getting ready", "items": ["Clothes, shoes, supplies", "Haircuts, physicals, exams", "Driven by deadlines", "Price and convenience win"]},
                "right": {"title": "September: fixing the routine", "items": ["Tutors, activities, after-school care", "Driven by a specific problem", "Schedule fit and location win", "Often converts better per lead"]},
                "alt": "Comparison of August and September back-to-school customers for businesses in The Woodlands and Houston",
                "caption": "Most businesses stop advertising when school starts. The second wave is quieter and less crowded.",
            },
            "spend": {
                "type": "stats",
                "title": "Back-to-school by the numbers",
                "stats": [["$864", "average planned K-12 spend per household, 2026"], ["62%", "of shoppers had started by early July"], ["$43.3B", "record U.S. K-12 back-to-school spending"], ["73K", "projected Conroe ISD enrollment by 2030-31"]],
                "note": "Sources: NRF (July 14, 2026); Community Impact on Zonda’s Conroe ISD study (March 2026).",
                "alt": "Stats on back-to-school spending and Conroe ISD enrollment growth for businesses in The Woodlands and Houston",
                "caption": "The money is real, and it gets spent earlier than most local ads start.",
            },
            "funnel": {
                "type": "funnel",
                "title": "From parent search to enrolled student",
                "stages": [["Ad clicks in Aug and Sept", "600"], ["Landing page inquiries", "60"], ["Trial class or assessment booked", "30"], ["Showed up", "22"], ["Enrolled for fall", "12"]],
                "note": "Illustrative example for a tutoring center or activity studio. Plug in your own rates.",
                "alt": "Funnel showing back-to-school ad clicks becoming enrolled students for a business in The Woodlands, Houston",
                "caption": "Judge back-to-school campaigns on enrollments or bookings, not clicks.",
            },
        },
    },
]
