"""Batch 22 (module v_a): three more local area field guides.
1. marketing-your-business-tomball-magnolia: Tomball, Magnolia and the SH 249 / FM 1488 corridor.
2. marketing-your-business-league-city-galveston: League City, Webster and Galveston Island down I-45 south.
3. marketing-your-business-houston-heights-inner-loop: the Heights, Montrose, Midtown and Downtown.

Research, Tomball/Magnolia post: zipcodes-us.com Census-based ZIP counts (77375 62,970; 77377 38,689; 77354 38,505;
77355 31,164; city of Magnolia 2,207); Community Impact Dec. 17, 2024 on 5-year change (population inside Tomball ISD
77,588 to 96,474, +24.3%; Magnolia ISD 63,847 to 74,769, +17.1%; MISD median age 37.7 to 40.1, 2018 to 2023 ACS);
Community Impact Nov. 11, 2025 on Tomball ISD (23,256 students on the Oct. 31 PEIMS snapshot; 1.8% growth, lowest in
12 years; Tomball West High School opening August 2026; about a quarter of students speak another language at home,
70+ languages, Spanish and Vietnamese most common); Community Impact Jan. 14, 2025 on Magnolia ISD (14,929 students in
2024-25, 18,355 projected for 2029-30; growth areas Audubon/Magnolia Parkway and West Magnolia); Magnolia ISD Money
Matters growth page, updated Sept. 29, 2026 (459 new students first day 2025 to first day 2026; 587, or 3.8%,
projected for 2026-27; nearly 20,000 by 2030-31; about 1,400 homes in inventory, 5,500 lots, 28,740 planned homes);
Click2Houston Nov. 22, 2022 (SH 249 Grimes County section to SH 105 opened late October 2022, about 10 miles,
non-tolled); TxDOT Grand Parkway F-1/F-2/G pages (US 290 to SH 249 to I-45 to US 59); Community Impact Dec. 22, 2025
on FM 1488 (raised medians along about 9 miles, 87% complete in late November; two widening projects west of and
through Magnolia; $480M Montgomery County road bond; Woodtrace Boulevard extension; WMPID); My Neighborhood News on
the Tomball German Heritage Festival (March 27-29, 2026, 201 S. Elm, 150+ vendors, four stages, free, Tomball/Telgte
Sister City Organization, held twice a year) and the German Christmas Market (Dec. 11-13, 2026); CultureMap on the
Texas Renaissance Festival (2026 season Oct. 10 to Nov. 29, eight weekends, 21778 FM 1774, Todd Mission; 492,910
visitors in 2025, five-year average about 486,000).

Research, League City/Galveston post: Port of Galveston Dec. 15, 2025 (2025 a couple hundred thousand short of 2
million passengers; almost 2 million passengers, or 4 million boardings and arrivals, and almost 450 sailings
expected in 2026); Cruise Industry News Jan. 12, 2026 (10 ships based this winter; MSC's $156M terminal opened in
November 2025; Royal Caribbean's $125M terminal November 2022; Carnival's terminal renovated for $53M in 2023; Icon of
the Seas arrives August 2027; Norwegian and Disney year-round in 2027 and 2028); HVS Aug. 28, 2025 (record 1.7 million
cruise passengers in 2024, up 50%+ from 2019; ADR up about 20% 2019-2024; supply growth under 2% a year; city took
over STR registration October 2025); Galveston Park Board FY2025 annual report (visitors spend more than $1.3 billion
a year; HOT is 70% of Park Board funding); Visit Galveston Mardi Gras schedule (Jan. 29 to Feb. 9, 2027, 25+ parades,
downtown and Seawall routes); Galveston Historical Foundation (Dickens on The Strand Dec. 3-5, 2027); City of Webster
visitors page (22 hotels, midway between Houston and Galveston, minutes from Space Center Houston); zipcodes-us.com
counts (77573 95,111; 77598 27,184, Webster city 11,165; 77539 45,901; 77550 22,421; 77551 23,686; 77554 9,001);
NWS Houston/Galveston on Ike (landfall 2:10 a.m. Sept. 13, 2008, near Galveston, Category 2, 110 mph).

Research, Inner Loop post: City of Houston Planning, council district housing tenure (2020-2024 ACS: city 42% owner,
58% renter; District C 55% renter); Community Impact June 16, 2026 on Kinder Institute data (14,000 fewer Houston
homeowners than in 2023); Axios Houston May 29, 2026 (more than 10,000 downtown residents; "park once" approach;
Gensler 2026 survey, 69% rate downtown enjoyable to walk; Main Street Promenade); KHOU on the 2019 vote exempting EaDo
and parts of Midtown from parking minimums (15-1; downtown already exempt); Community Impact Aug. 8, 2025 on HISD
(state takeover since 2023, extended to at least June 2027; projected drop of about 6,800 students before 2025-26);
CultureMap on the Heights dry zone (2016 vote allowed beer and wine at supermarkets; 2017 repeal 61% to 39% ended the
private club requirement); Click2Houston July 31, 2026 on White Linen Night (Aug. 1, 2026, 20th year, W. 19th between
Yale and Ashland, ticketed for a third year, $20); Woodland Heights Civic Association on Lights in the Heights 2025
(Dec. 13, 38th year, since 1987, walk-only, sponsors incl. Memorial Hermann and Eureka Heights); TxDOT NHHIP
construction page (Segment 3B-1 and 3B-2 under construction downtown, closures into 2027); zipcodes-us.com counts
(77007 40,653; 77009 37,654; 77008 37,097; 77004 34,197; 77006 22,678; 77019 22,475; 77002 18,892).

Shared: Google Ads help on location options, radius targeting (1 km minimum) and negative keywords; Google Business
Profile service-area rules; Meta Marketing API basic targeting (radius 0.63 to 50 miles).

Unverified and left out: Tomball and League City city-limit population estimates (Census QuickFacts would not load),
exact SH 249 toll rates, a 2027 date for the Tomball German Heritage Festival, Galveston's total annual visitor count,
a Galveston ISD enrollment figure, exact school district lines inside League City, Census Reporter renter shares by
ZIP (page blocked), and attendance figures for White Linen Night and Lights in the Heights.
"""

A = lambda url, name: f'<a href="{url}" target="_blank" rel="noopener">{name}</a>'  # noqa: E731

SRC = {
    # shared
    "gads_loc": A("https://support.google.com/google-ads/answer/1722038?hl=en", "Google Ads help"),
    "gads_rad": A("https://support.google.com/google-ads/answer/1722043?hl=en", "Google’s location targeting help"),
    "gads_neg": A("https://support.google.com/google-ads/answer/2453972?hl=en", "Google’s negative keyword help"),
    "gbp_sa": A("https://support.google.com/business/answer/9157481?hl=en", "Google’s service-area rules"),
    "meta_rad": A("https://developers.facebook.com/docs/marketing-api/audiences/reference/basic-targeting", "Meta’s targeting documentation"),
    # Tomball / Magnolia
    "zip_tom": A("https://zipcodes-us.com/zip/tx/tomball", "zipcodes-us.com"),
    "zip_mag": A("https://zipcodes-us.com/zip/tx/magnolia", "zipcodes-us.com’s Magnolia page"),
    "ci_pop": A("https://communityimpact.com/tomball-magnolia/government/see-how-the-population-has-changed-in-5-years-in-tomball-magnolia/", "Community Impact"),
    "ci_tisd": A("https://communityimpact.com/tomball-magnolia/education/tomball-isd-enrollment-still-increasing-as-growth-rate-hits-18-the-lowest-in-12-years/", "Community Impact’s report on Tomball ISD"),
    "ci_misd": A("https://communityimpact.com/houston/tomball-magnolia/education/2025/01/14/magnolia-isd-to-see-enrollment-rise-as-development-increases", "Community Impact"),
    "misd_growth": A("https://moneymatters.magnoliaisd.org/growth", "Magnolia ISD’s growth page"),
    "sh249": A("https://www.click2houston.com/traffic/2022/11/22/sh-249-in-grimes-county-open-to-traffic/", "Click2Houston"),
    "gpkwy": A("https://www.txdot.gov/business/road-bridge-maintenance/alternative-delivery/sh99-fg.html", "TxDOT"),
    "fm1488": A("https://communityimpact.com/houston/tomball-magnolia/transportation/2025/12/22/roadway-plans-adapt-to-regional-growth", "Community Impact’s December 2025 roads update"),
    "germanfest": A("https://myneighborhoodnews.com/tomball-german-heritage-festival-2026-returns-to-old-town-march-2729-with-free-admission-live-music-and-150-vendors", "My Neighborhood News"),
    "xmas": A("https://myneighborhoodnews.com/tomball-german-christmas-market-returns-december-11-13-with-free-admission-150-vendors-live-music-and-holiday-traditions", "German Christmas Market"),
    "trf26": A("https://houston.culturemap.com/news/entertainment/texas-renaissance-festival-2026-themes/", "CultureMap"),
    "trf_att": A("https://houston.culturemap.com/news/entertainment/texas-renaissance-festival-attendance-2025/", "492,910 visitors"),
    # League City / Galveston
    "port": A("https://www.portofgalveston.com/?p=9528", "the Port of Galveston"),
    "cin": A("https://cruiseindustrynews.com/cruise-news/2026/01/galveston-banner-years/", "Cruise Industry News"),
    "hvs": A("https://www.hvs.com/article/10242-galvestons-lodging-sector-evolves-with-cruise-growth-supply-changes-and-regulatory-shifts", "HVS"),
    "parkboard": A("https://www.visitgalveston.com/galveston-park-board-of-trustees-fy2025-annual-report/", "the Galveston Park Board’s FY2025 annual report"),
    "mardi": A("https://www.visitgalveston.com/blog/mardi-gras-parade-schedule", "Visit Galveston"),
    "dickens": A("https://www.galvestonhistory.org/news/dickens-on-the-strand", "the Galveston Historical Foundation"),
    "webster": A("https://webstertx.gov/677/Visitors", "the City of Webster"),
    "zip_lc": A("https://zipcodes-us.com/zip/tx/league-city", "zipcodes-us.com"),
    "zip_gal": A("https://zipcodes-us.com/zip/tx/galveston", "Galveston"),
    "zip_web": A("https://zipcodes-us.com/zip/tx/webster", "Webster"),
    "zip_dick": A("https://zipcodes-us.com/zip/tx/dickinson", "Dickinson"),
    "ike": A("https://www.weather.gov/hgx/projects_ike08", "the National Weather Service"),
    # Inner Loop
    "tenure": A("https://311.houstontx.gov/planning/Demographics/2024-council-district-tables/04-housing-tenure.pdf", "the City of Houston’s planning department"),
    "owners": A("https://communityimpact.com/houston/spring-klein/real-estate/2026/06/16/homeownership-rates-dropping-across-houston-and-harris-county-data-shows/", "Community Impact"),
    "axios": A("https://www.axios.com/local/houston/2026/05/29/downtown-houston-walkability-growth", "Axios Houston"),
    "parking": A("https://khou.com/article/news/property-owners-in-eado-parts-of-midtown-no-longer-required-to-build-parking/285-c1930060-0c84-47f5-9fb0-3f11c888363b", "KHOU"),
    "hisd": A("https://communityimpact.com/houston/heights-river-oaks-montrose/education/2025/08/08/a-tale-of-two-districts-houston-isd-state-takeover-still-divisive-despite-student-gains", "Community Impact"),
    "dry": A("https://houston.culturemap.com/news/restaurants-bars/11-08-17-heights-dry-zone-repealed-restaurant-club-licenses-ended-morgan-weber-agricole-hospitality", "CultureMap"),
    "wln": A("https://www.click2houston.com/news/local/2026/07/31/grab-your-white-outfit-white-linen-night-celebrates-20-years-in-houstons-heights/", "Click2Houston"),
    "lith": A("https://www.woodland-heights.org/lith2025", "the Woodland Heights Civic Association"),
    "nhhip": A("https://www.txdot.gov/nhhip/construction-updates.html", "TxDOT’s construction page"),
    "zip_hou": A("https://zipcodes-us.com/zip5/77008", "zipcodes-us.com"),
}

L = lambda href, text: f'<a href="{href}">{text}</a>'  # noqa: E731

FB = "/blog/marketing-your-business-sugar-land-fort-bend/"
KATY = "/blog/marketing-your-business-katy-cypress-tx/"
SPRING = "/blog/marketing-your-business-spring-tx/"
KINGWOOD = "/blog/marketing-your-business-kingwood-humble-atascocita/"
PEARLAND = "/blog/marketing-your-business-pearland-clear-lake/"
CONROE = "/blog/reaching-customers-conroe-montgomery/"
GROWTH = "/blog/houston-growth-corridors-new-customers-2027/"
STORM = "/blog/hurricane-season-marketing-playbook-houston-the-woodlands/"
STR = "/blog/short-term-rental-direct-booking-lake-conroe-galveston/"
CPC = "/blog/google-ads-cost-per-click-houston-benchmarks/"
CALLS = "/blog/call-tracking-which-ads-make-phone-ring/"
MOVERS = "/blog/new-mover-marketing-the-woodlands-houston/"

POSTS = [
    # ------------------------------------------------------------------ post 1: Tomball and Magnolia
    {
        "slug": "marketing-your-business-tomball-magnolia",
        "title": "Marketing Your Business in Tomball and Magnolia, TX",
        "seo_title": "Marketing Your Business in Tomball & Magnolia, TX",
        "desc": "Marketing in Tomball and Magnolia, TX: ZIPs, Tomball and Magnolia ISD, SH 249 and FM 1488, Google Ads settings and negatives, local events and a 90-day plan.",
        "category": "Local marketing",
        "icons": ["Google Ads", "Google Business Profile", "Facebook"],
        "art": "b1",
        "hero": "pins",
        "hero_alt": "Illustration of map pins for marketing a business in Tomball and Magnolia, TX, northwest of Houston near The Woodlands",
        "related": ["marketing-your-business-spring-tx", "reaching-customers-conroe-montgomery", "marketing-your-business-katy-cypress-tx"],
        "sections": [
            (None, f"""<p>Picture a new pediatric dental office on FM 2920 in Tomball. The owner launches a Google Ads campaign targeted to “Houston,” lets it run a month, and finds that a big share of the clicks came from Pasadena and Alief, 40 minutes away in traffic. Meanwhile a subdivision going up a few miles north, full of young families picking a dentist this year, never sees an ad.</p>
<p>That office is made up. The pattern isn’t. It’s one of the most common things we find when we open a northwest Houston account. Tomball and Magnolia are growing fast and still behave like small towns strung along a few big roads, and a plan written for “northwest Houston” misses both halves of that.</p>
<p><b>Short answer:</b> To market a business in Tomball and Magnolia, TX, target Google Ads by ZIP (77375, 77377, 77354, 77355) with the “Presence” setting, plan around SH 249, FM 2920 and FM 1488 drive times, block searches for Magnolia Market, time offers to Tomball ISD and Magnolia ISD calendars, and show up at Old Town Tomball’s festivals.</p>
<p>We’re based in The Woodlands, a straight shot east on FM 1488, so this one is close to home. It follows the same order as our {L(FB, 'Sugar Land and Fort Bend field guide')}: ZIPs and districts first, then people, roads, Google Ads settings, local channels and a 90-day plan. If your trade area runs south toward 290, our {L(KATY, 'Katy and Cypress playbook')} covers that side, and our {L(SPRING, 'Spring field guide')} picks up east of 249.</p>"""),

            ("Where do Tomball and Magnolia start and stop?", f"""<p>Plan by ZIP code, because city limits will mislead you here. The City of Magnolia is a small town of about 2,200 people in the Census figures listed by {SRC['zip_mag']}. The two Magnolia ZIP codes hold roughly 70,000. Nearly every “Magnolia” customer you’ll ever have lives outside the city, in subdivisions and on acreage that use the Magnolia mailing name. Tomball is similar on a smaller scale: the city is the old core, and most of the people with Tomball addresses live outside it.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>ZIP</th><th>Mailing name</th><th>Residents (approx.)</th><th>Main school district</th><th>What it’s like for a marketer</th></tr></thead>
<tbody>
<tr><td>77375</td><td>Tomball</td><td>62,970</td><td>Tomball ISD</td><td>Old Town Tomball, the medical cluster along SH 249, and newer communities to the east, including Creekside Park on the Woodlands side. Busy, mixed and still filling in.</td></tr>
<tr><td>77377</td><td>Tomball</td><td>38,689</td><td>Tomball ISD</td><td>West and north of town along FM 2920 and SH 249. Horse property and older homes next to new subdivisions.</td></tr>
<tr><td>77354</td><td>Magnolia</td><td>38,505</td><td>Magnolia ISD</td><td>Mostly the FM 1488 and Magnolia Parkway side, toward The Woodlands. Master-planned communities and most of the new retail.</td></tr>
<tr><td>77355</td><td>Magnolia</td><td>31,164</td><td>Magnolia ISD</td><td>The town of Magnolia and the more rural country west and north, toward Todd Mission and the Grimes County line.</td></tr>
</tbody></table></div>
<p>Counts are Census-based figures from {SRC['zip_tom']} and its Magnolia page; they trail a fast-growing area by a year or two. Pinehurst (77362) and Stagecoach sit between the two towns and get lumped in with both. School lines don’t follow ZIP lines, so check any address with the district’s school finder before you name a campus in an ad.</p>
<!--fig:zips-->"""),

            ("Who lives in Tomball and Magnolia now?", f"""<p>Two groups of people, often on the same road. One has been here for decades and remembers when FM 1488 was a two-lane country road. The other moved into a new subdivision in the last five years and found you, if they found you at all, on Google.</p>
<p>The growth is real. The population living inside Tomball ISD’s boundaries grew 24.3% in five years, from 77,588 to 96,474, and the population inside Magnolia ISD grew 17.1%, from 63,847 to 74,769, per {SRC['ci_pop']}. Magnolia ISD’s median age also climbed from 37.7 to 40.1 between 2018 and 2023, which tells you plenty of the newcomers aren’t young families. A lot of them are empty nesters buying land.</p>
<!--fig:growth-->
<p>The schools show where it’s heading. Tomball ISD counted 23,256 students on its October 2025 snapshot, still growing but at 1.8%, its slowest rate in 12 years, which the district tied partly to a slower housing market, per {SRC['ci_tisd']}. About a quarter of its students speak a language other than English at home, Spanish and Vietnamese most often. Tomball West High School opened in August 2026.</p>
<p>Magnolia ISD is the faster one now. It added 459 students between the first day of school in 2025 and the first day in 2026, projects another 587 for 2026-27 and expects nearly 20,000 students by 2030-31, per {SRC['misd_growth']}. The same page counts about 5,500 lots ready to build on and roughly 28,740 more homes planned. The district has named the Audubon and Magnolia Parkway area and West Magnolia as the places to watch, per {SRC['ci_misd']}.</p>
<!--fig:sides-->
<p>What it means for your marketing: the long-timers buy on reputation and word of mouth, and they notice who sponsors the livestock show and who shows up at the German festival. The newcomers are choosing a dentist, a vet, a pest control company and a Friday-night restaurant for the first time, usually from a phone. The first decent option with good reviews tends to keep them for years. Our {L(MOVERS, 'new-mover marketing guide')} covers how to reach them early, and the metro-wide picture is in our {L(GROWTH, 'Houston growth corridors report')}.</p>"""),

            ("SH 249, FM 2920, FM 1488 and the Grand Parkway", f"""<p>SH 249 is the spine. It runs northwest out of Houston as the Tomball Tollway, crosses into Montgomery County, and continues as the Aggie Expressway past Pinehurst and Magnolia toward Todd Mission. The last leg, about 10 miles through Grimes County to SH 105 near Navasota, opened in late October 2022, per {SRC['sh249']}. The nickname comes from College Station traffic, which matters if you sell anything to people driving to and from Aggie football weekends.</p>
<p>The east-west roads do the local work. FM 2920 is Tomball’s Main Street and runs east to Spring and I-45. FM 1488 runs from Magnolia east to The Woodlands and I-45. FM 1774 heads north from Magnolia to Todd Mission. The Grand Parkway crosses 249 just south of Tomball, linking US 290 near Cypress to I-45 and on to US 59, per {SRC['gpkwy']}.</p>
<!--fig:map-->
<p>FM 1488 deserves a closer look if your business sits on it. TxDOT has been building raised medians along about 9 miles of the road to cut down left-turn crashes, and the project was 87% complete in late November 2025. Two separate projects are widening 1488 west of and through Magnolia, and part of Montgomery County’s $480 million road bond is going to roads that feed into it, per {SRC['fm1488']}. Medians change how customers reach you. If a driver now has to pass your driveway and make a U-turn, say so on your website and in your Google Business Profile, and check that the map pin drops people on the right side of the road.</p>
<p>For service businesses, draw your trade area by weekday drive time. A tech based in Old Town Tomball can cover Creekside Park and Northpointe easily and lose most of an hour getting to west Magnolia on a Friday afternoon. Crossing 249 at rush hour splits a trade area the way I-45 splits ours in The Woodlands. Our {L(CONROE, 'Conroe and Montgomery County guide')} has more on the county’s road grid.</p>"""),

            ("How should you set up Google Ads for Tomball and Magnolia?", f"""<p>Three settings decide whether your budget stays in Tomball and Magnolia or wanders off to the rest of Houston.</p>
<p><b>Locations.</b> In your campaign, go to Settings, then Locations, and add the ZIPs from your drive-time map. Don’t target “Houston” or “Harris County”; Magnolia is in Montgomery County anyway. Then open Location options. The default, “Presence or interest,” can show your ads to people who have only shown interest in your area, per {SRC['gads_loc']}. For a plumber, a clinic or a salon, switch to “Presence: people in or regularly in your included locations.” A wedding venue or a restaurant that draws people from Cypress might keep the default.</p>
<p><b>Keywords.</b> Searches here look like “tomball dentist,” “magnolia tx plumber,” “pinehurst vet,” “creekside park pediatrician” and a lot of plain “near me.” One thing is specific to this area: “magnolia” on its own is a brand, a tree, a bakery and half a dozen other towns. Keep “magnolia” in phrase match with “tx” or a service word attached, and let location targeting do the geography.</p>
<p><b>Negatives.</b> Put these in a shared list (Tools, then Shared library, then Exclusion lists; older accounts call it Negative keyword lists) so every campaign uses them. {SRC['gads_neg']} explains how match types behave.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Negative keyword</th><th>Why it leaks</th><th>Keep it if…</th></tr></thead>
<tbody>
<tr><td>magnolia market, magnolia table, magnolia network, chip and joanna</td><td>The Waco home brand and TV network</td><td>Never</td></tr>
<tr><td>magnolia bakery, magnolia tree, magnolia flowers</td><td>The New York bakery and plant searches</td><td>You’re a nursery selling trees</td></tr>
<tr><td>magnolia ar, magnolia nj, magnolia de, magnolia ms</td><td>Other towns named Magnolia</td><td>Never</td></tr>
<tr><td>stagecoach festival, stagecoach tickets</td><td>The California music festival, not Stagecoach, Texas</td><td>Never</td></tr>
<tr><td>pinehurst nc, pinehurst golf, pinehurst resort</td><td>The North Carolina golf resort</td><td>Never</td></tr>
<tr><td>renaissance festival tickets, ren fest hours</td><td>Festival traffic headed to Todd Mission</td><td>You sell lodging, food or parking to festivalgoers</td></tr>
<tr><td>jobs, hiring, salary, careers</td><td>Job seekers</td><td>You’re recruiting</td></tr>
</tbody></table></div>
<p>Check the search terms report weekly for the first month. Every area finds a few leaks a starter list misses.</p>
<p>A sample responsive search ad for a home services company:</p>
<ul>
<li>Headlines: “Tomball &amp; Magnolia AC Repair” · “Serving 77375, 77377, 77354” · “Same-Day Visits Most Weekdays” · “Licensed Texas Technicians” · “Read Our Tomball Reviews”</li>
<li>Description: “Local techs based off FM 2920. Upfront pricing before any work starts. Call or book online in two minutes.”</li>
</ul>
<!--fig:ads-->
<p>Click costs vary by trade, so start from our {L(CPC, 'Houston cost-per-click benchmarks')}. In accounts we’ve run, a single-service campaign needs enough budget for 10 to 20 clicks a day to show you anything useful within a month. Count booked jobs and appointments, not clicks; our {L(CALLS, 'call tracking guide')} shows how. Our {L('/services/search-marketing/', 'search marketing team')} builds these campaigns if you’d rather hand it off.</p>"""),

            ("Google Business Profile and local SEO in Tomball and Magnolia", f"""<p>The map pack is mostly about proximity, and you can’t move your building. You can make sure Google understands where it is.</p>
<ul>
<li><b>Use the city USPS gives your address.</b> A shop on FM 1488 outside Magnolia city limits still uses Magnolia if that’s what the post office says. Creekside Park businesses run into a version of this, with a Tomball ZIP inside The Woodlands Township; our post on {L('/blog/the-woodlands-spring-conroe-address-local-seo/', 'address confusion and local SEO')} covers how to handle it. Whatever you choose, use it identically on Google, your site and every directory.</li>
<li><b>Service areas.</b> Service-area businesses can list up to 20 cities or ZIPs, the whole area should stay within about two hours’ drive, and there’s no radius option, per {SRC['gbp_sa']}. List where your techs actually go.</li>
<li><b>Photos people recognize.</b> Your storefront near the Old Town depot, a finished job in Audubon, your crew at the German festival. Stock photos don’t tell anyone you’re local.</li>
<li><b>Local pages with substance.</b> A Magnolia page should name the ZIPs and communities you serve, how fast you get there and reviews from Magnolia customers. Our {L('/blog/power-of-local-landing-pages/', 'local landing pages guide')} shows the difference, and our own {L('/digital-marketing-agency-tomball-tx/', 'Tomball')} and {L('/digital-marketing-agency-magnolia-tx/', 'Magnolia')} pages are examples.</li>
</ul>
<p>For the full routine, read {L('/blog/rank-in-google-map-pack-houston/', 'how to rank in the Google Map Pack in Houston')}.</p>"""),

            ("Local events, media and community channels", f"""<p>Tomball and Magnolia still do a lot of their socializing in person, which makes events and sponsorships worth more here than in most of Houston.</p>
<ul>
<li><b>Tomball German Heritage Festival.</b> In 2026 it ran March 27 to 29 in Old Town Tomball around the depot at 201 S. Elm, with more than 150 vendors, four music stages and free admission, per {SRC['germanfest']}. The Tomball/Telgte Sister City Organization runs it twice a year; the winter edition, the {SRC['xmas']}, runs Dec. 11 to 13, 2026. A vendor booth puts you in front of both the long-timers and the newcomers in one weekend.</li>
<li><b>Texas Renaissance Festival.</b> The 2026 season ran eight weekends from Oct. 10 to Nov. 29 at 21778 FM 1774 in Todd Mission, per {SRC['trf26']}, and drew {SRC['trf_att']} in 2025. For Magnolia restaurants, gas stations and hotels, that’s a fall of Saturday traffic. For service businesses, it’s a reason to avoid scheduling jobs up FM 1774 on festival Saturdays.</li>
<li><b>Community Impact.</b> The Tomball–Magnolia edition covers the area road by road, and its ad team can tell you which routes reach which ZIPs.</li>
<li><b>Schools, livestock shows and youth sports.</b> Booster clubs, FFA shows and Little League sponsorships carry weight with families who’ve been here a while. Our {L('/blog/local-sponsorships-youth-sports-the-woodlands-houston/', 'sponsorship guide')} covers what to ask for in return.</li>
<li><b>Direct mail and Nextdoor.</b> Carrier-route mail works well in new subdivisions; our {L('/blog/eddm-direct-mail-cost-the-woodlands-houston/', 'EDDM cost guide')} has the postage math. Subdivision Facebook groups and Nextdoor carry a lot of “who do you use?” threads, so answer when you’re mentioned.</li>
</ul>"""),

            ("Your first 90 days marketing in Tomball and Magnolia", f"""<p>If you’re new to the area or starting over, this is the order we’d work in.</p>
<!--fig:plan-->
<p>Mistakes we see most in Tomball and Magnolia accounts: a “Houston” location target that spends in Pasadena, “magnolia” in broad match picking up Joanna Gaines fans, service areas that promise Katy when the crew lives in Magnolia, and Google Business Profile directions that ignore the new FM 1488 medians. Each one is cheap to fix.</p>
<p>The same order works for businesses in The Woodlands, Spring and {L(KINGWOOD, 'Kingwood')}; only the ZIPs and the calendars change. If you’d like a senior strategist to build a plan around your ZIPs, your customers and your goals, <a href="/contact/">get in touch</a>.</p>"""),
        ],
        "faq": [
            ("What ZIP codes are in Tomball and Magnolia, TX?",
             "Tomball’s residential ZIP codes are 77375 and 77377, with 77375 the larger at roughly 63,000 people. Magnolia’s are 77354 and 77355, together holding about 70,000 people, even though the City of Magnolia itself has only a couple of thousand residents. Pinehurst uses 77362. P.O. box ZIPs are separate. Confirm any address with the USPS ZIP Code lookup before you print it or build an ad around it."),
            ("Is Magnolia, Texas growing fast?",
             "Yes. The population inside Magnolia ISD grew about 17% in five years, and the district added 459 students between the first days of school in 2025 and 2026. It projects nearly 20,000 students by 2030-31, with about 5,500 lots ready to build on and roughly 28,740 more homes planned. Much of the growth is along FM 1488, Magnolia Parkway and the west side of the district."),
            ("When is the Tomball German Heritage Festival?",
             "The festival is held in Old Town Tomball near the historic train depot, typically in late March. In 2026 it ran March 27 to 29 with more than 150 vendors, four stages and free admission. A winter edition, the German Christmas Market, runs December 11 to 13, 2026. The 2027 spring dates had not been announced when we wrote this, so check with organizers before booking a booth."),
            ("How much does it cost to advertise a small business in Tomball?",
             "It depends on your trade and how far you travel. Legal, medical and home services pay far more per click than restaurants or retail. In accounts we’ve run, a single-service Google Ads campaign needs enough budget for 10 to 20 clicks a day to show useful results within a month. Google Business Profile work, reviews and community sponsorships cost mostly time and modest fees."),
            ("Should a Creekside Park business list Tomball or The Woodlands as its city?",
             "Use the city the U.S. Postal Service lists for your exact street address, then keep it identical on Google Business Profile, your website and every directory. Creekside Park sits inside The Woodlands Township but carries a Tomball ZIP code, so customers may know it either way. Mention both names naturally on your website so people searching either one can find you."),
        ],
        "figures": {
            "zips": {
                "type": "bars",
                "title": "Tomball and Magnolia residents by ZIP",
                "sub": "Approximate population of the four main residential ZIP codes",
                "items": [["77375 (Tomball)", 62970, "62,970"], ["77377 (Tomball, west)", 38689, "38,689"], ["77354 (Magnolia, east)", 38505, "38,505"], ["77355 (Magnolia, west)", 31164, "31,164"]],
                "highlight": [0],
                "note": "Census-based counts via zipcodes-us.com; they lag current growth.",
                "alt": "Bar chart of population by ZIP code in Tomball and Magnolia, TX, for local marketing northwest of Houston near The Woodlands",
                "caption": "The two Magnolia ZIPs hold about 70,000 people. The city itself holds a few thousand.",
            },
            "growth": {
                "type": "stats",
                "title": "Tomball and Magnolia in four numbers",
                "stats": [["+24%", "population growth inside Tomball ISD in 5 years"], ["+17%", "population growth inside Magnolia ISD"], ["23,256", "Tomball ISD students, Oct. 2025"], ["28,740", "more homes planned in Magnolia ISD"]],
                "note": "Sources: Community Impact, Magnolia ISD",
                "alt": "Stats on population and school growth in Tomball and Magnolia for marketing a business northwest of Houston and The Woodlands",
                "caption": f"From {SRC['ci_pop']}, {SRC['ci_tisd']} and {SRC['misd_growth']}.",
            },
            "sides": {
                "type": "compare",
                "title": "Long-timers vs. newcomers",
                "left": {"title": "Small-town long-timers", "items": ["Have used the same provider for years", "Hear about you from neighbors and church", "Notice who sponsors the livestock show", "Read Community Impact and local groups", "Win them with reputation and patience"]},
                "right": {"title": "New subdivision households", "items": ["Choosing providers for the first time", "Search Google and ask in Facebook groups", "Compare reviews before they call", "Respond to offers in their first months", "Win them by being found first"]},
                "alt": "Comparison of established and new customers for marketing a business in Tomball and Magnolia near Houston and The Woodlands",
                "caption": "Most businesses here need a message for each group, sometimes on the same street.",
            },
            "map": {
                "type": "map",
                "title": "Tomball and Magnolia sit northwest of Houston",
                "sub": "SH 249 runs through both; FM 1488 connects Magnolia to The Woodlands",
                "highlight": ["Tomball", "Magnolia", "Cypress", "Spring", "Montgomery", "Conroe"],
                "alt": "Map of Greater Houston showing Tomball and Magnolia along SH 249 relative to The Woodlands, Spring and Cypress",
                "caption": "The rings measure from The Woodlands. For your own trade area, measure weekday drive time from your shop.",
            },
            "ads": {
                "type": "checklist",
                "title": "Google Ads setup for a Tomball or Magnolia business",
                "items": ["ZIP targets from your drive-time map, not Houston", "Location option set to Presence for local services", "“magnolia” only in phrase match with tx or a service word", "Shared negative list: Magnolia Market, Pinehurst NC", "Ad copy names the ZIPs or communities you serve", "Call and form tracking working before launch", "Search terms report checked weekly for a month", "Ad schedule matches when someone answers the phone"],
                "alt": "Checklist for setting up Google Ads for a business in Tomball and Magnolia, TX, near Houston and The Woodlands",
                "caption": "The broad-match “magnolia” problem alone can eat a month of budget.",
            },
            "plan": {
                "type": "steps",
                "title": "First 90 days marketing in Tomball and Magnolia",
                "steps": [["Days 1-10", "Pull a year of customers by ZIP. Draw your drive-time area around 249 and 1488."], ["Days 11-25", "Fix your Google Business Profile: address city, service areas, photos, directions."], ["Days 26-45", "Build real Tomball and Magnolia pages. Start a weekly review routine."], ["Days 46-70", "Launch ZIP-targeted Google Ads with the negative list."], ["Days 71-90", "Test one local channel: a festival booth, mail or a sponsorship. Compare cost per job."]],
                "alt": "Five-step 90-day plan for marketing a business in Tomball and Magnolia, TX, northwest of Houston near The Woodlands",
                "caption": "Keep the order. Ads pointed at a weak profile and a thin page just buy bounces.",
            },
        },
    },

    # ------------------------------------------------------------------ post 2: League City, Webster and Galveston
    {
        "slug": "marketing-your-business-league-city-galveston",
        "title": "Marketing Your Business in League City, Webster and Galveston",
        "seo_title": "Marketing Your Business in League City & Galveston",
        "desc": "Marketing in League City, Webster and Galveston: ZIPs, I-45 south, cruise traffic, tourism seasons, hurricane planning, Google Ads settings and a 60-day plan.",
        "category": "Local marketing",
        "icons": ["Google Ads", "Google Business Profile", "Meta"],
        "art": "b2",
        "hero": "pins",
        "hero_alt": "Illustration of map pins for marketing a business in League City, Webster and Galveston along I-45 south of Houston",
        "related": ["marketing-your-business-pearland-clear-lake", "short-term-rental-direct-booking-lake-conroe-galveston", "hurricane-season-marketing-playbook-houston-the-woodlands"],
        "sections": [
            (None, f"""<p>Almost 2 million. That’s how many cruise passengers the Port of Galveston expected in 2026, on nearly 450 sailings, which works out to about 4 million passenger movements once you count each boarding and each return, per {SRC['port']}. Most of those people drive down I-45 through League City and Webster to get there, and a lot of them spend a night, a meal or a parking fee on the way.</p>
<p>That traffic sits on top of two other markets: the suburban families of League City and the tourists and locals of Galveston Island. Each needs different targeting, different timing and a different storm plan.</p>
<p><b>Short answer:</b> To market a business in League City, Webster and Galveston, split your plan into mainland residents and island visitors, target residents by ZIP with Google’s “Presence” setting, reach cruise and beach travelers wherever they’re searching from, plan around Mardi Gras, summer and cruise schedules, and build hurricane assets before June.</p>
<p>We’ve already covered the Clear Lake, Pearland and Friendswood side in our {L(PEARLAND, 'Pearland and Clear Lake field guide')}, including the Bay Area’s NASA economy and its Google Ads negatives, and Galveston’s short-term rental rules in our {L(STR, 'direct booking guide for Lake Conroe and Galveston hosts')}. This guide picks up where those stop, written the way we’d brief our team in The Woodlands before taking on an account an hour or more down I-45.</p>"""),

            ("Where League City, Webster and Galveston start and stop", f"""<p>Plan by ZIP. League City spans Galveston and Harris counties, Webster is a small city with a ZIP code far bigger than its limits, and Galveston Island has three residential ZIPs that behave very differently.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>ZIP</th><th>Mailing name</th><th>Residents (approx.)</th><th>What it’s like for a marketer</th></tr></thead>
<tbody>
<tr><td>77573</td><td>League City</td><td>95,111</td><td>Subdivisions along I-45, FM 646 and FM 518. Family households, commuters to Clear Lake and Houston, still building on the south and west sides.</td></tr>
<tr><td>77539</td><td>Dickinson</td><td>45,901</td><td>South of League City along I-45 and FM 517. Older neighborhoods plus newer homes, more price-sensitive.</td></tr>
<tr><td>77598</td><td>Webster</td><td>27,184</td><td>Hotels, medical offices and retail around NASA Parkway and Bay Area Boulevard. The city itself has about 11,000 residents.</td></tr>
<tr><td>77551</td><td>Galveston</td><td>23,686</td><td>Mid-island neighborhoods behind the Seawall. Year-round residents, local errands.</td></tr>
<tr><td>77550</td><td>Galveston</td><td>22,421</td><td>Downtown, The Strand, the port and the east end. Tourists, cruise passengers and historic homes on the same blocks.</td></tr>
<tr><td>77554</td><td>Galveston</td><td>9,001</td><td>The West End: beach houses, many of them second homes and rentals. Busy in summer, quiet in January.</td></tr>
</tbody></table></div>
<p>Counts are Census-based figures from {SRC['zip_lc']} and its pages for {SRC['zip_dick']}, {SRC['zip_web']} and {SRC['zip_gal']}. A ZIP count on the West End undercounts how many people are there on a July weekend, which is the first sign that resident numbers only tell half the story on the island.</p>
<p>School districts matter mostly on the mainland. Clear Creek ISD serves most of League City and Webster, and its enrollment outlook is covered in our {L(PEARLAND, 'Pearland and Clear Lake guide')}. Dickinson ISD, Friendswood ISD and Galveston ISD take other pieces of the area, and the lines are messy, so check any address before you name a school in an ad.</p>
<!--fig:split-->"""),

            ("Three markets on one freeway", f"""<p><b>League City</b> is the suburban market. People here search like they do in Spring or Katy: “league city dentist,” “ac repair league city,” “pediatrician near me.” They want reviews, convenience and a reason to switch from whoever they use now. Nothing about the island changes that, except that a hurricane affects them too.</p>
<p><b>Webster</b> is the corridor. It calls itself midway between downtown Houston and Galveston and minutes from Space Center Houston, and it has 22 hotels, per {SRC['webster']}. That makes it a lodging and dining stop for NASA visitors, business travelers and cruise passengers who want a cheaper night before sailing. Restaurants and retailers along I-45 here sell to locals at lunch and to travelers at night.</p>
<p><b>Galveston</b> is the island, and it runs on visitors. Visitors spend more than $1.3 billion a year in Galveston, and hotel occupancy tax makes up 70% of the Park Board’s funding, per {SRC['parkboard']}. Cruise passengers alone hit a record 1.7 million in 2024, up more than 50% from 2019, per {SRC['hvs']}, and the port reported 2025 at a couple of hundred thousand short of 2 million, per {SRC['port']}.</p>
<!--fig:port-->
<p>The port keeps adding capacity. MSC’s $156 million terminal opened in November 2025, Royal Caribbean’s $125 million terminal opened in 2022, and the port now has four modern terminals with 10 ships based there this winter, per {SRC['cin']}. Royal Caribbean’s Icon of the Seas is due in August 2027, and Norwegian and Disney move to year-round sailing in 2027 and 2028. More ships means more travelers needing parking, hotels, meals and last-minute supplies.</p>"""),

            ("How seasonal is Galveston, and what does it mean for your calendar?", f"""<p>Less seasonal than it used to be, thanks to cruises, but still very seasonal for anything tied to the beach.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>When</th><th>What’s happening</th><th>Who should plan for it</th></tr></thead>
<tbody>
<tr><td>Jan. 29 to Feb. 9, 2027</td><td>Mardi Gras! Galveston: more than 25 parades on downtown and Seawall routes</td><td>Restaurants, bars, hotels and shops downtown and along the Seawall; anyone who needs parking on parade nights</td></tr>
<tr><td>March</td><td>Spring break across Houston-area districts</td><td>Beach rentals, attractions, food near the Seawall</td></tr>
<tr><td>Memorial Day to Labor Day</td><td>Beach season, the island’s busiest stretch</td><td>Everything tourist-facing; local service businesses get squeezed by traffic</td></tr>
<tr><td>June 1 to Nov. 30</td><td>Hurricane season, peaking from mid-September</td><td>Everyone, especially anyone booking ahead</td></tr>
<tr><td>Year-round, weekends heaviest</td><td>Cruise departures and returns</td><td>Parking, pre-cruise hotels, breakfast spots, pharmacies and convenience stores</td></tr>
<tr><td>Dec. 3 to 5, 2027</td><td>Dickens on The Strand, the first weekend of December</td><td>Downtown retail, restaurants and hotels</td></tr>
</tbody></table></div>
<p>Mardi Gras dates come from {SRC['mardi']}; Dickens dates from {SRC['dickens']}. If you’re on the mainland, the island’s calendar still reaches you. Summer weekends and cruise mornings can back up I-45 southbound, and Webster hotels pick up travelers the night before a sailing.</p>
<!--fig:season-->
<p>For an island business, the practical move is to plan budget by season instead of spreading it evenly. Spend more in the shoulder weeks before demand peaks, when travelers are planning, and less in the middle of July, when you’re full anyway. Our {L('/blog/houston-marketing-calendar-2027/', '2027 Houston marketing calendar')} has the school breaks and holidays that drive most Houston-area beach trips.</p>"""),

            ("Selling to cruise passengers without wasting money", f"""<p>Cruise passengers are a strange audience. Most aren’t from Galveston, and many aren’t from Houston. They plan weeks ahead, they’re on the island for a few hours at each end of the trip, and they search for a handful of specific things.</p>
<!--fig:cruise-->
<p>What they search: “galveston cruise parking,” “hotels near galveston cruise port,” “breakfast near galveston cruise terminal,” “things to do in galveston before cruise.” Those searches often come from Dallas, Austin, Oklahoma or Louisiana, which is why ZIP targeting around the port would miss most of them.</p>
<p>For this audience, the usual advice flips. Keep the location option on “Presence or interest,” or target a wide area with keywords that only a cruise traveler would search, per {SRC['gads_loc']}. Name your terminal in the ad if you’re close to one; travelers know whether they’re sailing Carnival, Royal Caribbean or MSC. And answer the questions they actually have on your landing page: walking distance, shuttle times, luggage, early check-in, how late you’re open on return mornings.</p>
<p>For hotels, direct booking is where the margin is, and our {L('/blog/hotel-marketing-houston-direct-bookings/', 'hotel direct bookings guide')} covers it. If you’re a League City or Webster business, the cruise crowd is a side dish. A restaurant off I-45 can run a small campaign on “restaurants near I-45 League City” on Friday evenings and catch the night-before crowd, but don’t build your year around it.</p>"""),

            ("I-45 south and the one road onto the island", f"""<p>I-45, the Gulf Freeway, ties all three markets together. It runs from downtown Houston past Clear Lake and Webster, through League City and Dickinson, and over the causeway onto Galveston Island. FM 646, FM 518 and FM 517 cross it on the mainland. On the island, Seawall Boulevard, Broadway and Harborside Drive do the work, with the Bolivar ferry at the east end and the San Luis Pass bridge at the west.</p>
<!--fig:map-->
<p>The causeway is the choke point, and it shapes service areas. A plumber in League City can reach Dickinson and Webster easily and lose a lot of time getting onto the island when summer or cruise traffic stacks up. Island businesses face the reverse, with mainland suppliers and staff who commute in. If you serve both, say so plainly on your website and price island calls accordingly. If you don’t, say that too; it saves you calls you can’t take.</p>
<p>The same logic applies on Meta. Drop separate pins for the island and the mainland instead of one big circle around Dickinson, which covers both plus a lot of open water. Write separate creative too. Our {L('/blog/facebook-instagram-ads-local-businesses/', 'Facebook and Instagram ads guide')} has the setup.</p>"""),

            ("How does hurricane exposure change marketing here?", f"""<p>More than almost anywhere in Greater Houston. Hurricane Ike made landfall near Galveston at 2:10 a.m. on Sept. 13, 2008, as a Category 2 storm with 110 mph winds, per {SRC['ike']}.</p>
<p>The storm basics are in our {L(STORM, 'hurricane season playbook')}, and our Pearland guide covers surge and creek flooding on the Bay Area side. A few things are specific to League City, Webster and Galveston:</p>
<ul>
<li><b>Bookings are the first casualty.</b> When a storm enters the Gulf, island hotel and rental cancellations start before any evacuation order. Pause prospecting ads aimed at visitors and switch to messages for guests who already booked: your cancellation policy, how to reach you, when you’ll update them.</li>
<li><b>Cruise schedules shift.</b> Ships can delay or reroute around a storm, which strands passengers and their cars in town for an extra night. Hotels, restaurants and parking lots near the port should have a short “cruise delayed?” page ready to publish.</li>
<li><b>Mainland demand comes after.</b> Roofers, restoration companies, tree services and generator dealers in League City and Dickinson see their busiest weeks after a storm passes. Build those ad groups in May and leave them paused.</li>
<li><b>Tone matters.</b> People here have rebuilt before. Talk about speed, licensing and honest pricing.</li>
</ul>
<!--fig:storm-->"""),

            ("How should you set up Google Ads for League City, Webster and Galveston?", f"""<p><b>Separate campaigns for residents and visitors.</b> A League City dentist and a Galveston beach rental share almost nothing but a freeway. Even a business that serves both, like a restaurant on the island, should split “locals” from “visitors” so each gets its own budget, keywords and location setting.</p>
<p><b>Residents.</b> Target ZIPs (77573, 77539, 77598, 77550, 77551, 77554) and set Location options to “Presence: people in or regularly in your included locations.”</p>
<p><b>Visitors.</b> Use keywords only a visitor would search and a broader location target, as in the cruise section above. Expect higher click costs in summer and on weekends. Our {L(CPC, 'Houston cost-per-click benchmarks')} give a starting point by industry.</p>
<p><b>Negatives.</b> Our Pearland guide’s list already blocks Merriam-Webster, Clear Lake, Iowa, and League of Legends. Add these for the island, saved in your shared Exclusion lists. {SRC['gads_neg']} explains match types.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Negative keyword</th><th>Why it leaks</th><th>Keep it if…</th></tr></thead>
<tbody>
<tr><td>galveston lyrics, glen campbell, galveston song</td><td>The Glen Campbell song</td><td>Never</td></tr>
<tr><td>galveston indiana, galveston in</td><td>The small town in Indiana</td><td>Never</td></tr>
<tr><td>carnival customer service, royal caribbean phone number, msc cruises login</td><td>Cruise line support searches</td><td>Never</td></tr>
<tr><td>cheap cruises, cruise deals, last minute cruise</td><td>Cruise shoppers who haven’t booked</td><td>You’re a travel agency</td></tr>
<tr><td>dickinson nd, emily dickinson, dickinson college</td><td>Other Dickinsons</td><td>Never</td></tr>
<tr><td>galveston weather, galveston webcam, ferry wait time</td><td>Information searches</td><td>You’re a business at the ferry landing</td></tr>
<tr><td>jobs, hiring, salary, careers</td><td>Job seekers</td><td>You’re recruiting</td></tr>
</tbody></table></div>
<p>A sample responsive search ad for a restaurant near the port:</p>
<ul>
<li>Headlines: “Breakfast Near the Cruise Port” · “Open 6 a.m. on Sail Days” · “Steps From [your terminal]” · “Fast Service, Real Food” · “Galveston Locals Eat Here Too”</li>
<li>Description: “A short walk from the cruise terminals. Big breakfasts, quick checks and luggage-friendly tables. See today’s hours.”</li>
</ul>
<p>Swap in your real terminal distances and hours before it runs. Track calls and forms with our {L(CALLS, 'call tracking guide')}, and if you’d rather hand it off, our {L('/services/search-marketing/', 'search marketing team')} builds these campaigns.</p>"""),

            ("Google Business Profile and local channels", f"""<p>On Google Business Profile, list up to 20 service areas by city or ZIP, keep the area within about two hours’ drive, and skip the radius, which isn’t an option, per {SRC['gbp_sa']}. Island businesses should keep holiday and seasonal hours current, since visitors check them on the drive down. Add photos that show where you are relative to something people know: the Seawall, The Strand, the Pleasure Pier, a terminal.</p>
<p>Local channels worth testing:</p>
<ul>
<li><b>Visit Galveston.</b> The island’s tourism office sells partner advertising to businesses that want in front of visitors already planning a trip.</li>
<li><b>Community Impact’s Bay Area edition.</b> Good for League City and Webster residents; less useful for visitors.</li>
<li><b>Events.</b> Mardi Gras, Dickens on The Strand and League City’s own community events are sponsorship and foot-traffic opportunities. Our {L('/blog/local-sponsorships-youth-sports-the-woodlands-houston/', 'sponsorship guide')} covers what to ask for.</li>
<li><b>Short-term rental guests.</b> If you sell to visitors, hosts are a referral channel. A local restaurant or charter that hosts recommend in their house guides gets steady traffic. Our {L(STR, 'Galveston direct booking guide')} explains how hosts think.</li>
<li><b>Chambers.</b> League City, Webster and Galveston each have business groups worth a look if you sell to other businesses; see our {L('/blog/chambers-networking-groups-the-woodlands-houston/', 'chambers comparison')}.</li>
</ul>"""),

            ("Your first 60 days marketing in League City, Webster and Galveston", f"""<p>If you’re starting fresh, this is the order we’d work in. Sixty days is enough here because the seasons force decisions quickly.</p>
<!--fig:plan-->
<p>Mistakes we see most: one campaign for residents and visitors, a “Houston” location target that spends in Katy and Kingwood, cruise-traveler budgets aimed only at island ZIPs, and storm pages written the day a storm enters the Gulf. Each one is cheap to fix. It’s the same disciplined order we use for businesses in The Woodlands; the island just adds a calendar and a causeway.</p>
<p>If you’d like a senior strategist to build a plan around your side of I-45, your customers and your goals, <a href="/contact/">get in touch</a>.</p>"""),
        ],
        "faq": [
            ("How many cruise passengers sail from Galveston each year?",
             "The Port of Galveston reported 2025 at a couple of hundred thousand passengers short of 2 million and expected almost 2 million passengers on nearly 450 sailings in 2026, or about 4 million passenger movements counting boardings and returns separately. Cruise passengers hit a record 1.7 million in 2024. New terminals for MSC and Royal Caribbean, plus more ships arriving in 2027 and 2028, point to further growth."),
            ("What is the best time of year to advertise a Galveston business?",
             "It depends on what you sell. Beach businesses should spend in the weeks before Memorial Day and spring break, when people plan trips, rather than in mid-July when they are already full. Mardi Gras in late January and early February and Dickens on The Strand in early December drive downtown traffic. Cruise-related businesses see steady weekly demand, heaviest around weekend sailings."),
            ("What ZIP codes are in League City and Galveston?",
             "League City’s residential ZIP code is 77573, home to roughly 95,000 people, with 77574 used for P.O. boxes. Galveston Island’s residential ZIPs are 77550 for downtown and the east end, 77551 for the mid-island neighborhoods and 77554 for the West End. Webster uses 77598 and Dickinson 77539. Confirm any address with the USPS lookup before building ads around it."),
            ("Should League City businesses target Galveston in their ads?",
             "Usually not in the same campaign. League City customers are suburban residents who behave like customers in Pearland or Spring, while Galveston demand swings with tourism, cruises and the seasons. If you serve both, run separate campaigns so each gets its own budget and settings, and price island calls to reflect causeway traffic. Many mainland businesses do better staying on their side of the bridge."),
            ("How do I reach cruise passengers before they sail from Galveston?",
             "Target the searches only cruise travelers make, like cruise parking, hotels near the port and breakfast near the terminal, and let those ads show to people searching from other cities, since most passengers live outside Galveston. Name your terminal and walking distance in the ad, answer luggage and timing questions on your landing page, and keep Google Business Profile hours current for early sail-day mornings."),
        ],
        "figures": {
            "split": {
                "type": "compare",
                "title": "Mainland residents vs. island visitors",
                "left": {"title": "Island visitors", "items": ["Search from Dallas, Austin, Louisiana", "Plan weeks ahead, decide on the drive", "Want location, hours, parking", "Peak in summer and around sailings", "Cancel first when a storm forms"]},
                "right": {"title": "Mainland residents", "items": ["Search from home, near you", "Compare reviews and convenience", "Want a provider they can keep", "Steady year-round demand", "Need help after a storm passes"]},
                "alt": "Comparison of visitor and resident customers for marketing a business in League City, Webster and Galveston south of Houston",
                "caption": "Two audiences, two campaigns. Most of the waste we find comes from mixing them.",
            },
            "port": {
                "type": "stats",
                "title": "Galveston’s visitor economy in four numbers",
                "stats": [["1.7M", "cruise passengers in 2024, a record"], ["~2M", "passengers expected in 2026"], ["~450", "sailings expected in 2026"], ["$1.3B", "visitor spending in Galveston a year"]],
                "note": "Sources: HVS, Port of Galveston, Galveston Park Board",
                "alt": "Stats on cruise passengers and visitor spending for marketing a business in Galveston and League City near Houston",
                "caption": f"From {SRC['hvs']}, {SRC['port']} and {SRC['parkboard']}.",
            },
            "season": {
                "type": "columns",
                "title": "How demand moves for a beach-area business",
                "sub": "Relative monthly demand for a hypothetical Galveston Seawall restaurant",
                "labels": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
                "values": [35, 55, 70, 60, 75, 95, 100, 85, 55, 50, 40, 45],
                "highlight": [6],
                "y_label": "Relative demand",
                "note": "Illustrative example",
                "alt": "Column chart of seasonal demand for a beach-area business in Galveston, south of Houston and The Woodlands",
                "caption": "Your own year will differ. Pull 24 months of sales by week before you set budgets.",
            },
            "cruise": {
                "type": "funnel",
                "title": "A cruise passenger’s trip through Galveston",
                "stages": [["Books the cruise", "Months out"], ["Plans parking and hotel", "2 to 8 weeks out"], ["Drives down I-45", "Day before or sail day"], ["Hours on the island", "Before boarding"], ["Comes back to port", "Return morning"]],
                "alt": "Funnel of a cruise passenger’s journey through Galveston and League City for businesses marketing to travelers from Houston",
                "caption": "The planning stage is where search ads earn their money. By sail day, people want directions.",
            },
            "map": {
                "type": "map",
                "title": "League City sits on I-45 south of Houston",
                "sub": "Galveston Island is further down I-45, past the map’s edge",
                "highlight": ["League City", "Clear Lake", "Pearland", "Baytown"],
                "alt": "Map of Greater Houston showing League City and Clear Lake on I-45 south, relative to The Woodlands and Pearland",
                "caption": "The causeway is the choke point. Draw service areas by drive time, not distance.",
            },
            "storm": {
                "type": "checklist",
                "title": "Storm prep for a League City or Galveston business",
                "sub": "Build these in May, before June 1",
                "items": ["Paused ad group for after-storm services", "Message for guests who already booked", "“Cruise delayed?” page for port-area businesses", "Business Profile special hours ready to set", "Pre-written posts: closed, reopened, how to reach us", "List of visitor campaigns to pause first", "Backup phone answering if power goes out", "Account logins stored off the island"],
                "alt": "Checklist of hurricane season marketing prep for businesses in League City, Webster and Galveston near Houston",
                "caption": "Island and mainland businesses need different halves of this list.",
            },
            "plan": {
                "type": "steps",
                "title": "First 60 days on the I-45 south corridor",
                "steps": [["Days 1-7", "Split customers into residents and visitors. Pull 24 months of sales by week."], ["Days 8-20", "Fix Google Business Profile hours, photos, service areas and directions."], ["Days 21-35", "Build a residents page and a visitors page with different offers."], ["Days 36-50", "Launch two campaigns: ZIP-targeted for residents, keyword-led for visitors."], ["Days 51-60", "Build storm assets. Compare cost per booking for each audience."]],
                "alt": "Five-step 60-day plan for marketing a business in League City, Webster and Galveston south of Houston",
                "caption": "If you only sell to one audience, skip its twin steps and spend the time on reviews.",
            },
        },
    },

    # ------------------------------------------------------------------ post 3: Inside the Loop
    {
        "slug": "marketing-your-business-houston-heights-inner-loop",
        "title": "Marketing Your Business Inside the Loop: The Heights, Montrose, Midtown and Downtown",
        "seo_title": "Marketing a Business in the Heights & Inner Loop",
        "desc": "A field guide to marketing inside Houston’s Loop: Heights, Montrose, Midtown and Downtown ZIPs, renters, parking, small-radius ads, HISD and local events.",
        "category": "Local marketing",
        "icons": ["Google Ads", "Google Business Profile", "Instagram"],
        "art": "b3",
        "hero": "pins",
        "hero_alt": "Illustration of map pins for marketing a business inside Houston’s Loop in the Heights, Montrose, Midtown and Downtown",
        "related": ["marketing-your-business-sugar-land-fort-bend", "new-mover-marketing-the-woodlands-houston", "geo-fencing-ads-target-customers-nearby"],
        "sections": [
            (None, f"""<p>The myth: inside the Loop, customers just walk in. Density does the marketing for you, so a nice sign on 19th Street or Westheimer is enough.</p>
<p>It isn’t. Houston’s inner neighborhoods are denser than the suburbs, but most people still drive, parking decides where they go, and the majority of households rent, so your customer list turns over every year or two. A sign gets you the people who already pass by. Everyone else is choosing on a phone, often from a mile away, and often between you and three places on the same block.</p>
<p><b>Short answer:</b> To market a business inside the Loop, target Google and Meta ads to a tight radius or a handful of ZIPs, tell people exactly where to park, plan for renters who move often, write for each neighborhood instead of “Houston,” and show up at Heights and Montrose events and through civic associations.</p>
<p>We’re based in The Woodlands, 30 miles north, and most of our suburban advice assumes long drives and big trade areas. Inside the Loop, those numbers shrink. This guide follows the same order as our {L(FB, 'Sugar Land and Fort Bend field guide')}: ZIPs, people, roads, ad settings, local channels and a 90-day plan.</p>"""),

            ("What counts as inside the Loop?", f"""<p>Technically, everything inside Interstate 610. For marketing, the neighborhoods matter more than the ring. This guide covers the Heights, Montrose, Midtown and Downtown, plus the areas between them along Washington Avenue and the Fourth Ward.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>ZIP</th><th>Main neighborhoods</th><th>Residents (approx.)</th><th>What it’s like for a marketer</th></tr></thead>
<tbody>
<tr><td>77007</td><td>Washington Avenue, Rice Military, the West End</td><td>40,653</td><td>Townhomes and apartments, younger professionals, bars and restaurants along Washington.</td></tr>
<tr><td>77009</td><td>Woodland Heights, Near Northside</td><td>37,654</td><td>Bungalows and long-time families next to new builds. Strong civic associations.</td></tr>
<tr><td>77008</td><td>Houston Heights</td><td>37,097</td><td>The historic Heights: 19th Street, Heights Boulevard, the hike-and-bike trail. More owners than most of the Loop.</td></tr>
<tr><td>77004</td><td>Midtown (part), Museum District, Third Ward</td><td>34,197</td><td>Apartments, universities, museums and old neighborhoods. Very mixed.</td></tr>
<tr><td>77006</td><td>Montrose, Midtown (part)</td><td>22,678</td><td>Walkable, dense, lots of renters. Westheimer’s restaurants, shops and salons.</td></tr>
<tr><td>77019</td><td>River Oaks (part), Fourth Ward, west Montrose</td><td>22,475</td><td>High-income households next to apartments along Allen Parkway.</td></tr>
<tr><td>77002</td><td>Downtown</td><td>18,892</td><td>Offices, venues and a growing residential base. Weekday crowds, weekend events.</td></tr>
</tbody></table></div>
<p>Counts are Census-based figures from {SRC['zip_hou']}. Downtown’s ZIP doesn’t match the district’s boundary, which is why Downtown Houston+ reports a different resident figure. Midtown sprawls across 77002, 77004 and 77006, so target it by radius or by all three ZIPs.</p>
<!--fig:zips-->"""),

            ("Who lives inside the Loop: renters, owners and newcomers", f"""<p>Houston is a renter city, and the Loop is where that shows most. Citywide, 58% of occupied homes are rented and 42% are owned, per 2020-2024 Census estimates compiled by {SRC['tenure']}. Council District C, which takes in much of the Heights and Montrose, is 55% renter. Apartment-heavy pockets like Midtown run well above that.</p>
<p>Homeownership is also slipping. The city had 14,000 fewer homeowners than in 2023, a drop bigger than the worst years of the Great Recession, per {SRC['owners']}. Downtown, meanwhile, has passed 10,000 residents as new apartments filled in, per {SRC['axios']}.</p>
<!--fig:renters-->
<p>What that means for a business:</p>
<ul>
<li><b>Your audience turns over.</b> A renter in Montrose may move to the Heights next year and to Cypress after that. Your reviews and your search presence matter more than any one-time mailer, because the next resident needs to find you too. Our {L(MOVERS, 'new-mover marketing guide')} covers reaching people in their first months.</li>
<li><b>Home services change shape.</b> Renters call their landlord for a broken AC. Townhome and bungalow owners call you. Apartment managers and HOA boards are buyers in their own right, so a property-management pitch can be worth more than consumer ads.</li>
<li><b>Owners act like long-timers.</b> The Heights and Woodland Heights have many owners who’ve been there for decades, read civic association newsletters and care who sponsors the holiday lights.</li>
</ul>"""),

            ("Why a small radius works better inside the Loop", f"""<p>In The Woodlands, a 10-mile service area is normal. Inside the Loop, 10 miles is the Galleria, Bellaire, the Medical Center and half of north Houston. For a walk-in business, people rarely cross the city for a haircut, a coffee or a yoga class when there are three options closer.</p>
<p>Both big ad platforms let you go small. Google Ads radius targeting goes down to 1 kilometer around a location, per {SRC['gads_rad']}. Meta allows a radius from 0.63 miles up to 50 miles, per {SRC['meta_rad']}. ZIP targets work too, and are easier to read in reports.</p>
<!--fig:radius-->
<p>Two cautions. First, small areas mean small audiences, and Meta in particular can struggle to deliver if your radius is too tight and your budget too big; widen to a mile or two before you raise spend. Second, a radius around your shop isn’t always the right shape. A Heights restaurant may get more customers from the Washington Avenue side than from across I-10, because of how the roads and parking work. Look at where your customers actually come from, by ZIP, before you draw the circle. Our {L('/blog/geo-fencing-ads-target-customers-nearby/', 'geofencing guide')} goes deeper on tight-area targeting.</p>"""),

            ("Parking, walkability and how people actually get to you", f"""<p>Downtown Houston+ talks about a “park once” approach, where people leave the car and walk once they arrive, and 69% of residents in a 2026 Gensler survey rated downtown enjoyable to walk, per {SRC['axios']}. That’s progress. It doesn’t change the fact that most of your customers will arrive by car and decide whether to come based on whether they think they can park.</p>
<p>Parking rules vary by area. In 2019, Houston City Council voted 15-1 to exempt East Downtown and parts of Midtown from citywide minimum parking requirements, a freedom Downtown already had, per {SRC['parking']}. That’s helped smaller businesses open in older buildings. It also means some of your neighbors have no lot at all, and customers know it.</p>
<p>So treat parking as part of your marketing:</p>
<!--fig:parking-->
<p>In Inner Loop accounts we’ve worked on, “Is there parking?” is one of the questions that shows up most in reviews and Google Business Profile Q&amp;A. Answer it before anyone asks.</p>"""),

            ("The roads: 610, I-10, I-45, 59 and a lot of construction", f"""<p>The Loop is bounded by 610 and cut by I-10, I-45 and US 59/I-69. Inside it, the streets people actually use are Washington Avenue, Memorial Drive and Allen Parkway running east-west, Westheimer through Montrose, Heights Boulevard and Yale running north-south, and Main Street through Midtown and Downtown.</p>
<!--fig:map-->
<p>Downtown’s freeways are mid-rebuild. TxDOT’s North Houston Highway Improvement Project is reconstructing the downtown loop, rerouting I-45 to run alongside I-69 and I-10, and its Segment 3B work on the east side of Downtown has street closures and detours running into 2027, per {SRC['nhhip']}. If you’re on the east side of Downtown, in EaDo or near the I-69 and SH 288 interchange, check the closures before you print directions, and update Google Business Profile when your access changes.</p>
<p>Traffic also defines trade areas here, just on a smaller scale. Crossing I-10 between the Heights and Washington Avenue at 5 p.m. takes longer than the map suggests, and so does getting from Montrose to Downtown on an event night.</p>"""),

            ("What HISD’s takeover means for Inner Loop businesses", f"""<p>Most Inner Loop families are zoned to Houston ISD, and HISD has been under state control since 2023, when the Texas Education Agency appointed Superintendent Mike Miles and a board of managers. The takeover has been extended to at least June 2027, and the district projected a drop of about 6,800 students before the 2025-26 school year, per {SRC['hisd']}.</p>
<p>For marketers, two things follow. Families are shopping for schools more than they used to, which helps private schools, charters, tutoring centers and enrichment programs; our {L('/blog/private-school-enrollment-marketing-the-woodlands-houston/', 'private school enrollment guide')} covers that side. And the subject is charged. Keep school politics out of your ads unless your business is directly involved, and don’t name an HISD campus in an ad without checking current zoning, which has shifted.</p>"""),

            ("How should you set up Google Ads inside the Loop?", f"""<p><b>Locations.</b> Use a radius around your location (1 to 3 miles for most walk-in businesses) or the handful of ZIPs your customers actually come from. Set Location options to “Presence: people in or regularly in your included locations,” per {SRC['gads_loc']}. Inner Loop venues that draw from across the metro, like music venues and destination restaurants, are the exception.</p>
<p><b>Keywords.</b> People search by neighborhood: “heights brunch,” “montrose hair salon,” “midtown dentist,” “downtown houston lunch,” “washington ave bars.” Build an ad group for neighborhood names so those searches land on a page that names the neighborhood.</p>
<p><b>Ad schedule.</b> Inner Loop demand clusters by hour. Downtown lunch spots peak on weekdays, Montrose bars at night, Heights brunch on weekends. Run budget when you’re open and staffed.</p>
<p><b>Negatives.</b> Houston’s neighborhood names are shared with half the country. Start with this list in a shared Exclusion list; {SRC['gads_neg']} explains match types.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Negative keyword</th><th>Why it leaks</th><th>Keep it if…</th></tr></thead>
<tbody>
<tr><td>fear of heights, acrophobia</td><td>Phobia searches</td><td>You’re a therapist who treats phobias</td></tr>
<tr><td>washington heights, crown heights, brooklyn heights, cleveland heights</td><td>Other Heights neighborhoods</td><td>Never</td></tr>
<tr><td>montrose co, montrose colorado, montrose scotland, montrose beach</td><td>Other Montroses</td><td>Never</td></tr>
<tr><td>midtown manhattan, midtown atlanta, midtown nyc</td><td>Other Midtowns</td><td>Never</td></tr>
<tr><td>apartments for rent, lease, floor plans</td><td>Renters looking for housing</td><td>You’re a leasing office</td></tr>
<tr><td>jobs, hiring, salary, careers</td><td>Job seekers</td><td>You’re recruiting</td></tr>
</tbody></table></div>
<p>A sample responsive search ad for a Heights salon:</p>
<ul>
<li>Headlines: “Heights Hair Salon on [your street]” · “Free Parking Behind the Building” · “Book Online in 2 Minutes” · “Evening and Saturday Openings” · “Read Our Heights Reviews”</li>
<li>Description: “Two blocks from the 19th Street shops. Parking lot entrance on [side street]. New clients welcome this week.”</li>
</ul>
<!--fig:events-->
<p>Click costs inside the Loop can run high for competitive services, so start from our {L(CPC, 'Houston cost-per-click benchmarks')}. Track calls and bookings with our {L(CALLS, 'call tracking guide')}, and our {L('/services/paid-social-advertising/', 'paid social')} and {L('/services/search-marketing/', 'search')} teams build these campaigns if you’d rather hand them off.</p>"""),

            ("Neighborhood associations, events and local channels", f"""<p>The Inner Loop is organized. Civic associations, management districts and merchant groups run events, newsletters and sponsorship programs, and they reach the residents who stay.</p>
<ul>
<li><b>Lights in the Heights.</b> The Woodland Heights Civic Association has run it since 1987; the 38th edition was Dec. 13, 2025, as a walk-only route with porch bands and sponsors from Memorial Hermann to Eureka Heights Brewery, per {SRC['lith']}. Sponsorship here buys goodwill with exactly the long-time owners most businesses struggle to reach.</li>
<li><b>White Linen Night.</b> The 20th edition filled West 19th Street between Yale and Ashland on Aug. 1, 2026, ticketed for a third year at $20 a head, with proceeds going to security and street improvements, per {SRC['wln']}. Merchants on 19th Street should plan a month out.</li>
<li><b>The Heights’ alcohol history.</b> For restaurants and bars, it still shapes the area. Voters allowed beer and wine sales at Heights supermarkets in 2016 and repealed the old dry zone in 2017 by 61% to 39%, ending the private-club workaround restaurants used to serve drinks, per {SRC['dry']}. If you’re opening near the old boundary, confirm your permit situation before you advertise happy hour.</li>
<li><b>Community Impact’s Heights–River Oaks–Montrose edition.</b> Good street-level coverage, with ad routes you can buy by area.</li>
<li><b>Nextdoor and neighborhood Facebook groups.</b> Very active in the Heights and Montrose; our post on {L('/blog/is-nextdoor-advertising-worth-it/', 'whether Nextdoor ads are worth it')} covers the paid side.</li>
</ul>
<p>Restaurants should also read our {L('/blog/restaurant-marketing-the-woodlands-houston/', 'restaurant marketing guide')}; most of it applies inside the Loop, minus the parking lots.</p>"""),

            ("Your first 90 days marketing inside the Loop", f"""<p>This is the order we’d work in for a new or relaunching Inner Loop business.</p>
<!--fig:plan-->
<p>Mistakes we see most: a “Houston” location target that spends in Katy and Kingwood, a 10-mile radius borrowed from a suburban playbook, no parking information anywhere, and one generic page for five neighborhoods. Each one is cheap to fix.</p>
<p>The Inner Loop rewards businesses that act like a neighbor: specific about where they are, honest about parking and present at the events people already go to. If you’d like a senior strategist to build a plan around your block, your customers and your goals, <a href="/contact/">get in touch</a>.</p>"""),
        ],
        "faq": [
            ("What ZIP codes are in the Houston Heights?",
             "The historic Houston Heights is mostly ZIP code 77008, with about 37,000 residents. Woodland Heights and the Near Northside are in 77009, and the Washington Avenue and Rice Military area just south of I-10 is 77007. USPS treats Heights as an alternate name for Houston, so addresses still read Houston, TX. Confirm specific addresses with the USPS lookup before you target or print anything."),
            ("What is the smallest radius I can target with Google Ads or Facebook ads?",
             "Google Ads radius targeting requires at least 1 kilometer, a little over half a mile, around a location. Meta allows radius targeting from 0.63 miles up to 50 miles. Very small areas mean small audiences, so Meta campaigns can struggle to spend if the radius is too tight for the budget. For most Inner Loop walk-in businesses, a 1 to 3 mile radius or a few ZIP codes works better."),
            ("Do most people rent or own inside the Houston Loop?",
             "Most Houston households rent. Census estimates for 2020 to 2024 show 58 percent of occupied homes in the city are rented and 42 percent owned, and the council district covering much of the Heights and Montrose is 55 percent renter. Apartment-heavy areas like Midtown and Downtown run higher, while the historic Heights and Woodland Heights have more long-time owners."),
            ("Is the Houston Heights still a dry area?",
             "Mostly no. Heights voters allowed beer and wine sales at supermarkets in 2016 and repealed the old dry zone in 2017 by about 61 to 39 percent, so restaurants and bars no longer need to run as private clubs to serve alcohol. Supermarkets still cannot sell liquor. If you are opening a bar or restaurant near the old boundary, confirm your permit status with the city and the state before advertising."),
            ("When is White Linen Night in the Heights?",
             "White Linen Night is held on a Saturday in early August along West 19th Street in the Heights. The 2026 edition, its 20th, ran August 1 from 6 to 10 p.m. between Yale and Ashland, ticketed at $20 for general admission. The 2027 date had not been announced when we wrote this. Nearby merchants should plan promotions, staffing and parking information about a month ahead."),
        ],
        "figures": {
            "zips": {
                "type": "bars",
                "title": "Inner Loop residents by ZIP code",
                "sub": "Approximate population of the main Heights, Montrose, Midtown and Downtown ZIPs",
                "items": [["77007 (Washington Ave)", 40653, "40,653"], ["77009 (Woodland Heights)", 37654, "37,654"], ["77008 (Houston Heights)", 37097, "37,097"], ["77004 (Midtown, Museum Dist.)", 34197, "34,197"], ["77006 (Montrose)", 22678, "22,678"], ["77019 (Fourth Ward, River Oaks)", 22475, "22,475"], ["77002 (Downtown)", 18892, "18,892"]],
                "highlight": [2, 4],
                "note": "Census-based counts via zipcodes-us.com; neighborhood labels are approximate.",
                "alt": "Bar chart of population by ZIP code in the Houston Heights, Montrose, Midtown and Downtown for local marketing inside the Loop",
                "caption": "Seven ZIPs, about 213,000 people, most within a short drive of each other.",
            },
            "renters": {
                "type": "stats",
                "title": "The Inner Loop audience in four numbers",
                "stats": [["58%", "of Houston households rent"], ["55%", "renter share in District C (Heights, Montrose)"], ["10K+", "people now live downtown"], ["-14K", "Houston homeowners since 2023"]],
                "note": "Sources: City of Houston Planning, Axios Houston, Community Impact",
                "alt": "Stats on renters, homeowners and downtown residents for marketing a business inside the Loop in Houston",
                "caption": f"From {SRC['tenure']}, {SRC['axios']} and {SRC['owners']}.",
            },
            "radius": {
                "type": "compare",
                "title": "Suburban habits vs. Inner Loop targeting",
                "left": {"title": "Suburban playbook", "items": ["10 to 20 mile radius", "Target the whole city or county", "One page for the whole area", "Parking assumed", "Same ads all week"]},
                "right": {"title": "Inner Loop playbook", "items": ["1 to 3 mile radius or a few ZIPs", "Target where customers come from", "A page per neighborhood you serve", "Parking spelled out everywhere", "Budget by hour and day of week"]},
                "alt": "Comparison of suburban and Inner Loop ad targeting for businesses in the Houston Heights, Montrose and Midtown",
                "caption": "What works in The Woodlands usually needs to shrink by a factor of five here.",
            },
            "parking": {
                "type": "checklist",
                "title": "Tell customers how to reach you",
                "sub": "Parking and access details for an Inner Loop business",
                "items": ["Where to park, in one sentence, on every page", "Lot entrance or garage name with a map link", "Street parking rules and meter hours", "Validation or free time, if you offer it", "Rideshare drop-off spot", "Nearest METRO stop or bike rack", "Event-night and construction changes", "Same details in Google Business Profile"],
                "alt": "Checklist of parking and access details for marketing a business inside the Loop in Houston, including the Heights and Montrose",
                "caption": "If a customer has to ask about parking, some never do. They just go elsewhere.",
            },
            "map": {
                "type": "map",
                "title": "The Heights and the Inner Loop",
                "sub": "Inside 610, with I-10, I-45 and US 59 cutting through",
                "highlight": ["Heights", "Galleria", "Memorial", "Bellaire"],
                "alt": "Map of Greater Houston showing the Heights and Inner Loop relative to the Galleria, Memorial, Bellaire and The Woodlands",
                "caption": "The rings measure from The Woodlands. Inside the Loop, measure in blocks and minutes.",
            },
            "events": {
                "type": "funnel",
                "title": "From neighborhood event to regular customer",
                "stages": [["Sees you at the event", "Booth or sponsor sign"], ["Follows or joins your list", "QR code, same day"], ["Gets a neighbor offer", "Within a week"], ["First visit", "Tracked with a code"], ["Leaves a review", "Ask within 48 hours"]],
                "note": "Illustrative example",
                "alt": "Funnel showing how a Heights or Montrose event sponsorship turns into regular customers for an Inner Loop Houston business",
                "caption": "Without the middle three steps, a sponsorship is just a sign.",
            },
            "plan": {
                "type": "steps",
                "title": "First 90 days marketing inside the Loop",
                "steps": [["Days 1-10", "Map customers by ZIP. Write one sentence on where to park."], ["Days 11-25", "Fix Google Business Profile: hours, parking, photos, Q&A."], ["Days 26-45", "Build neighborhood pages. Start a review routine."], ["Days 46-70", "Launch small-radius Google and Meta ads, scheduled by hour."], ["Days 71-90", "Sponsor or join one neighborhood event. Track it with a code."]],
                "alt": "Five-step 90-day plan for marketing a business in the Houston Heights, Montrose, Midtown and Downtown",
                "caption": "Small area, fast feedback. You’ll know within weeks which neighborhoods pay off.",
            },
        },
    },
]
