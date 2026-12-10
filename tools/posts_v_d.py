"""Batch 22 (module v_d): three niche guides for Houston and The Woodlands businesses: swim schools, florists, and
liquor and wine stores (TABC rules).

Research, swim school post: Texas DFPS child drowning pages for 2024 (103 children; Harris County 20) and 2025 (88
children, statistics updated Dec. 31, 2025; Harris County 14, Montgomery County 2; our tally of the county table:
49 pool, 20 open water, 17 bathtub, 2 bucket; ages 1-3 account for 49) and the 2026 page (68 as of Sept. 17, 2026);
CDC drowning facts (more children ages 1-4 die from drowning than any other cause; about 4,000 fatal unintentional
drownings a year in the U.S.) and CDC prevention page (formal swim lessons can reduce risk; children who have had
lessons still need close and constant supervision; four-sided fence at least four feet high); Meta's January 2023
announcement (advertisers can reach teens using only age and location; gender removed); Community Impact on Big Blue
Swim School opening its second Houston-area location in Katy (opened Sept. 29, 2025; lessons from 3 months to 12
years); My Neighborhood News on FINS Swim School's $6.6 million Cochran's Crossing project (TDLR filing Nov. 24,
2026; construction scheduled May 31 to Dec. 31, 2027); Google Business Profile guidelines; Google Ads location
options help page. Seasonality curves and budgets are labeled illustrative or our experience.

Research, florist post: Society of American Florists on its Deceptive Order Gatherer Resource Center (July 22, 2026)
and its 2019 policy on deceptive trade practices (falsely presenting as local, undisclosed service fees,
misrepresenting identity, transmitting orders below stated retail price); BBB scam alert on phony florists (warning
signs and consumer tips); NRF 2026 Valentine's Day survey ($29.1 billion; 41% plan to buy flowers; $3.1 billion on
flowers; 38% shop online, 21% specialty stores) and 2026 Mother's Day survey ($38 billion; 75% plan to buy flowers;
$3.2 billion on flowers); Google Business Profile guidelines (one profile per business; name must match real-world
name; lead generation agents ineligible) and service area help page (up to 20 service areas, about 2 hours of driving
time; Edit profile > Location > Service area); Google Ads location options ("Presence or interest" vs "Presence").
Wire-service fee splits could not be verified from a primary source, so no percentages are given.

Research, liquor store post: TABC alcohol marketing practices FAQs (retailers may advertise brands and prices if no
supplier benefit, Code 102.15, 108.05, 108.06; coupons and rebates for alcohol not allowed; no price flyers on public
streets; social offers allowed if the consumer doesn't have to present them, Code 108.02 and Rule 45.101(b), (d);
co-op advertising, Rule 45.110(c)(3), Rule 45.113(d)(3), Code 108.09); TABC Marketing Practices Advisory MPA012
(off-premise examples "case of beer for $25" and "save 10% when you buy 6 or more bottles of wine"); 16 TAC 45.105
(no prices readable from outside on signs, (a)(3); internet advertising not funded by upper tier and must conform to
45.103, 45.101 and 45.106, (d)); 16 TAC 45.101 (inducements, coupons, non-alcohol discounts) and 45.102 (loyalty
programs may discount alcohol and redeem points on direct sales; no upper-tier reimbursement); TABC package store
permit course (hours 10 a.m. to 9 p.m. Monday-Saturday, Code 105.01-105.02; closed Thanksgiving, Christmas, New Year's;
tastings under Code 22.18: 48-hour posted notice, max 20 products, 1/2 oz spirits, 1 oz wine or malt, two open
containers per product, no charge, tasting advertising limited to on-site, direct mail, email and website; under-21
entry only with parent, guardian or spouse); TABC bulletin MPB002 on distiller tastings at package stores; Houston
Permitting Center (package store tasting permit local fee $12.50); WFAA on Sunday and holiday closures; Google Ads
alcohol sale policy (U.S. approved; no targeting minors; only predefined Google audiences for personalized ads) and
the August 2026 update notice (revised policy effective Sept. 30, 2026); Meta's alcohol ad standard (U.S. 21+).
statutes.capitol.texas.gov and Meta's Business Help Center were not reachable from here, so code sections are cited
as TABC itself cites them.
"""

A = lambda url, name: f'<a href="{url}" target="_blank" rel="noopener">{name}</a>'  # noqa: E731

SRC = {
    # swim school post
    "dfps25": A("https://dfps.texas.gov/About_DFPS/Child_Drownings/2025.asp", "Texas DFPS’s 2025 drowning data"),
    "dfps24": A("https://dfps.texas.gov/About_DFPS/Child_Drownings/2024.asp", "DFPS’s 2024 page"),
    "dfps26": A("https://www.dfps.texas.gov/About_DFPS/Child_Drownings/", "DFPS’s 2026 count"),
    "cdcfacts": A("https://www.cdc.gov/drowning/data-research/facts/index.html", "the CDC"),
    "cdcprev": A("https://www.cdc.gov/drowning/prevention/index.html", "the CDC’s prevention guidance"),
    "metateen": A("https://about.fb.com/news/2023/01/age-appropriate-ads-for-teens/", "Meta’s 2023 announcement"),
    "bigblue": A("https://beta2.communityimpact.com/houston/katy-fulshear/business/2025/10/22/big-blue-swim-school-opens-2nd-houston-area-location-in-katy", "Community Impact"),
    "fins": A("https://myneighborhoodnews.com/fins-swim-school-plans-66-million-expansion-at-cochrans-crossing-in-the-woodlands", "My Neighborhood News"),
    "gbpguide": A("https://support.google.com/business/answer/3038177", "Google’s Business Profile guidelines"),
    "gadsloc": A("https://support.google.com/google-ads/answer/1722038", "Google Ads’ location options"),
    # florist post
    "safrc": A("https://safnow.org/2026/07/22/new-resource-center-helps-florists-combat-deceptive-order-gathering/", "the Society of American Florists"),
    "saf19": A("https://safnow.org/2019/12/11/saf-takes-stand-on-deceptive-trade-practices/", "SAF’s 2019 policy"),
    "bbb": A("https://www.bbb.org/article/scams/21490-scam-alert-dont-let-phony-florists-ruin-mothers-day", "the Better Business Bureau"),
    "nrfvday": A("https://nrf.com/media-center/press-releases/valentine-s-day-spending-expected-to-reach-new-records", "the National Retail Federation’s 2026 Valentine’s survey"),
    "nrfmday": A("https://nrf.com/media-center/press-releases/mother-s-day-spending-expected-to-hit-record-38-billion", "NRF’s 2026 Mother’s Day survey"),
    "gbparea": A("https://support.google.com/business/answer/9157481", "Google’s service area help page"),
    # liquor store post
    "tabcfaq": A("https://www.tabc.texas.gov/faqs/alcohol-marketing-practices-faqs/", "TABC’s marketing practices FAQ"),
    "mpa012": A("https://www.tabc.texas.gov/static/sites/default/files/2021-04/mpa-012.pdf", "TABC advisory MPA012"),
    "r45105": A("https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-45-105", "16 TAC §45.105"),
    "r45101": A("https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-45-101", "16 TAC §45.101"),
    "r45102": A("https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-45-102", "16 TAC §45.102"),
    "pscourse": A("https://www.tabc.texas.gov/static/sites/default/files/2021-08/package-store-p-and-local-distributor-lp-off-premise-retailers-lc_0.pdf", "TABC’s package store permit course"),
    "mpb002": A("https://www.tabc.texas.gov/marketing_practices/advisories/MPB002.pdf", "TABC bulletin MPB002"),
    "hpc": A("https://www.houstonpermittingcenter.org/aracpe1028", "the Houston Permitting Center"),
    "wfaa": A("https://www.wfaa.com/article/life/food/can-you-buy-alcohol-on-sunday-in-texas/287-3ce8f72e-1684-417f-ad5b-10bd45ff62f2", "WFAA"),
    "galc": A("https://support.google.com/adspolicy/answer/16428720", "Google’s alcohol sale policy"),
    "galcupd": A("https://support.google.com/adspolicy/answer/17452318", "Google’s August 2026 policy notice"),
    "metaalc": A("https://transparency.meta.com/policies/ad-standards/restricted-goods-services/alcohol", "Meta’s alcohol ad standard"),
}

L = lambda href, text: f'<a href="{href}">{text}</a>'  # noqa: E731

POSTS = [
    # ------------------------------------------------------------------ post 1: swim schools
    {
        "slug": "swim-school-marketing-houston",
        "title": "Swim School Marketing in Houston and The Woodlands",
        "seo_title": "Swim School Marketing in Houston & The Woodlands",
        "desc": "How Houston and The Woodlands swim schools fill classes year-round: search, Meta ads for parents, waitlists, partnerships and drowning data used responsibly.",
        "category": "Local marketing",
        "icons": ["Google Business Profile", "Meta", "Google Ads"],
        "art": "b4",
        "hero": "pool",
        "hero_alt": "Illustration of a swimming pool for swim school marketing in Houston and The Woodlands",
        "related": ["dance-studio-marketing-the-woodlands-houston", "martial-arts-studio-marketing-the-woodlands-houston", "daycare-marketing-houston-the-woodlands"],
        "sections": [
            (None, f"""<p>Most swim schools around Houston market as if they run a summer business. They don’t. The schools that keep their pools full in January are the ones that treat swim lessons as a year-round enrollment business with a spring rush on top, and plan their marketing around that.</p>
<p><b>The short answer:</b> swim school marketing in Houston and The Woodlands works best as a year-round enrollment system. A complete Google Business Profile and search ads catch parents typing “swim lessons near me.” Meta ads reach parents within a short drive. A trial or assessment offer, fast follow-up and a spring waitlist do the rest.</p>
<p>This guide covers the seasons, the competition, how to talk about water safety without frightening anyone, the funnel from search to enrolled family, the ad platforms’ rules about children, waitlists and the partnerships that bring in families you can’t buy with ads.</p>"""),

            ("Are swim lessons a year-round business in Houston?", f"""<p>For an indoor, heated pool, yes. For a backyard or HOA-pool operation, mostly no. That one difference shapes everything else.</p>
<p>Houston’s swim season is long. Neighborhood pools in The Woodlands, Spring and Cypress are busy from May into September, and a hot October is normal. But the decision to sign up happens earlier than the heat. Parents start thinking about lessons when spring break plans come up, when the first 85-degree weekend hits in March, and when they book summer camps. By Memorial Day, the families who planned are already enrolled, and the ones who didn’t are calling around for whatever’s left.</p>
<!--fig:season-->
<p>The chart is illustrative, but the shape matches what indoor schools tell us and what we see in local search accounts we’ve run for seasonal businesses: a climb from February, a peak from April through June, a dip after school starts in August, and a long, quieter winter. The winter dip is where indoor schools win or lose the year. A family that stops in September often doesn’t come back until the following May, and the child loses months of progress in between.</p>
<p>So the message changes by season. Spring is “reserve your summer spot.” Summer is “get water-confident before vacation.” Fall and winter are “keep the skills” and “smaller classes, easier scheduling.” Your budget should follow the same curve, rising in February and March, not in June when every spot is already taken.</p>"""),

            ("Houston’s swim school market got crowded", f"""<p>If it feels like a new swim school opens every few months, it’s not your imagination. National franchises and regional chains have been building indoor pools across the suburbs. Big Blue Swim School opened its second Houston-area location in Katy on Sept. 29, 2025, with lessons for children from 3 months to 12 years, per {SRC['bigblue']}. In The Woodlands, FINS Swim School filed plans for a $6.6 million, 9,432-square-foot project at Cochran’s Crossing, with construction scheduled from May through December 2027, per {SRC['fins']}.</p>
<p>That’s good news for families and a real problem for an independent school with one pool and no national ad budget. The franchises bring polished websites, online booking and brand recognition. What they can’t easily bring is a real local story, a founder who knows the neighborhood, and flexibility on scheduling and class size. Your marketing should lean on those.</p>
<!--fig:map-->
<p>Drive time matters more than almost anything. A parent in Kingwood isn’t taking a toddler to Katy twice a week, no matter how good the instructors are. Most families pick a school within about 15 to 20 minutes of home or school, in our experience, which means your real market is a few ZIP codes, not “Houston.” Build your ads, your Business Profile and your partnerships around that radius. Our post on {L('/blog/rank-in-google-map-pack-houston/', 'ranking in the Google map pack')} explains why distance weighs so heavily in local results.</p>"""),

            ("How to use drowning data without scaring parents", f"""<p>This is the part most swim school marketing gets wrong, in one of two directions. Some schools avoid the subject entirely. Others put a grim statistic in a headline next to a stock photo of a child underwater. Neither works well, and the second can feel like a scare tactic to the parents you’re trying to reach.</p>
<p>The facts are serious and worth getting right. Eighty-eight children drowned in Texas in 2025, per {SRC['dfps25']}, down from 103 in 2024, per {SRC['dfps24']}. Harris County had 14 of the 2025 deaths and Montgomery County had two. As of Sept. 17, 2026, the 2026 count stood at 68, per {SRC['dfps26']}. Nationally, more children ages 1 to 4 die from drowning than from any other cause, per {SRC['cdcfacts']}.</p>
<!--fig:where-->
<p>Look at where those 2025 drownings happened, from our tally of the county-by-county table DFPS publishes. Pools account for more than half. But bathtubs and open water (ponds, lakes, creeks, rivers) make up most of the rest, and 49 of the 88 children were ages 1 to 3. Lessons alone don’t address a bathtub drowning. A responsible school says so.</p>
<p>Here’s how we’d use the data:</p>
<ul>
<li><b>Cite the source every time.</b> Link to DFPS or the CDC. Don’t round up or borrow a national number and call it Texas.</li>
<li><b>Pair lessons with supervision.</b> The CDC says formal swimming lessons can reduce the risk of drowning, and also that children who’ve had lessons still need close and constant supervision, per {SRC['cdcprev']}. Say both. Never say a child will be “drown-proof.”</li>
<li><b>Keep it out of the headline.</b> Statistics belong on a water safety page, in a blog post or in a parent newsletter. Ads should lead with the outcome parents want: a confident, happy kid in the water.</li>
<li><b>Give something useful.</b> A one-page home water safety checklist (fences, pool alarms, bathtub rules, what to do at a pool party) earns trust and email addresses better than any discount.</li>
<li><b>No distressed-child imagery.</b> Use your own photos of real lessons, with written permission from parents.</li>
</ul>
<p>DFPS notes that summer is when children are most likely to drown, so a short safety series in April and May fits naturally. Make it genuinely helpful and let the enrollment offer sit quietly at the end.</p>"""),

            ("The swim school enrollment funnel, stage by stage", f"""<p>Every enrollment follows roughly the same path: a parent searches or sees an ad, lands on your site or profile, books a trial or skills assessment, shows up, and either enrolls or doesn’t. Most schools spend all their energy on the first step and lose families at the third and fourth.</p>
<!--fig:funnel-->
<div class="tbl bp-tbl"><table>
<thead><tr><th>Stage</th><th>What to measure</th><th>Where it usually leaks</th></tr></thead>
<tbody>
<tr><td>Search or ad</td><td>Calls, profile clicks, ad clicks</td><td>Ads running in July after classes filled; radius too wide</td></tr>
<tr><td>Website or profile</td><td>Booking starts, form fills</td><td>No class schedule or prices online; booking takes six screens on a phone</td></tr>
<tr><td>Trial or assessment booked</td><td>Bookings per week</td><td>Slow callback; parent books elsewhere the same afternoon</td></tr>
<tr><td>First lesson</td><td>Show rate</td><td>No reminder text; no “what to bring” email</td></tr>
<tr><td>Enrolled three months</td><td>Retention by level</td><td>Nobody tells the parent what progress looks like</td></tr>
</tbody></table></div>
<p>Speed matters most at the booking stage. A parent who fills out a form at 8:45 p.m. after bath time is often filling out two or three. The first school to answer, by text, usually gets the trial. Our post on {L('/blog/speed-to-lead-response-time-follow-up-crm/', 'speed to lead')} covers how to set up instant replies without hiring a night receptionist.</p>
<p>Retention is the quiet revenue engine. Send parents a short progress note or skills card at the end of each session or month. It costs almost nothing and it answers the question every parent eventually asks: “Is this working?”</p>"""),

            ("Google: Business Profile, keywords and ads for swim lessons", f"""<p>Start with your Google Business Profile. Choose the most accurate primary category, add your class types as services, post your real hours (including holiday closures), and upload photos of the actual pool, the changing rooms and the viewing area. Parents want to know whether the water is warm, whether they can watch, and where to park. Follow {SRC['gbpguide']}: use your real business name with no keywords added, and keep one profile per location. Then ask every happy family for a review; our {L('/blog/complete-guide-google-reviews/', 'guide to Google reviews')} has the scripts.</p>
<p>For search ads, keep campaigns tight to your drive-time radius and split them by who the lesson is for. Parents search very differently for a 9-month-old than for a 10-year-old.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Ad group</th><th>Example keywords</th><th>Negatives to add</th></tr></thead>
<tbody>
<tr><td>Infant and toddler</td><td>baby swim lessons the woodlands, toddler swim classes spring tx, parent and child swim lessons</td><td>swim diapers, baby float, infant swimsuit</td></tr>
<tr><td>Kids</td><td>kids swim lessons near me, swim lessons katy tx, learn to swim cypress</td><td>swim team tryouts (unless you run one), pool party</td></tr>
<tr><td>Adults</td><td>adult swim lessons houston, adult learn to swim</td><td>lap swim, gym membership</td></tr>
<tr><td>All campaigns</td><td>Brand name and “swim school near me”</td><td>jobs, hiring, instructor certification, lifeguard class, pool cleaning, pool builder, swimsuits</td></tr>
</tbody></table></div>
<p>A sample responsive search ad for the toddler group might use headlines like “Toddler Swim Lessons in Spring,” “Warm Indoor Pool, Small Classes,” “Book a Free Skills Assessment” and “Parents Watch From the Deck.” Only promise what’s true: if the assessment isn’t free, don’t say it is.</p>
<p>In Google Ads, set location targeting under Campaign settings, then Locations. {SRC['gadsloc']} explain the difference between “Presence or interest” (the default) and “Presence.” For a swim school, choose Presence. You want families who live or regularly spend time near your pool, not people in Dallas reading about Houston.</p>"""),

            ("Meta ads for swim lessons: the rules about children", f"""<p>Facebook and Instagram are where you reach parents who aren’t searching yet. The ads should always be aimed at adults. That’s the right audience anyway, since parents decide and pay, and it keeps you clear of most of the platform rules about minors.</p>
<p>The rules worth knowing. Meta only lets advertisers reach teens using age and location; gender targeting and teens’ activity on Meta’s apps were removed as inputs in 2023, per {SRC['metateen']}. So if you offer teen lessons or swim team prep, market them to parents rather than trying to target 15-year-olds. Meta has also trimmed detailed targeting options over the years, and “parents of toddlers” style audiences aren’t what they used to be. In accounts we run, broad adult audiences inside a tight radius, with creative that obviously speaks to parents, usually beat narrow interest stacks.</p>
<p>Then the photo question. Real lesson footage is your best creative by a mile, and it shows children. Get written permission from parents before any child appears in an ad, and keep a signed release on file. Never name a child or tag the parent without asking. Skip bathing-suit close-ups; wide shots of a lesson, an instructor’s hands guiding a float, or a kid grinning on the steps say everything you need.</p>
<p>A sample ad for spring:</p>
<blockquote><p><b>Primary text:</b> Summer spots for our Saturday toddler classes in The Woodlands are filling. Warm indoor pool, four kids per instructor, and you can watch every minute from the deck.<br><b>Headline:</b> Reserve a summer swim spot<br><b>Button:</b> Book now</p></blockquote>
<p>Lead ads can work, but they bring more tire-kickers than a booking page does. If you use them, add a question about the child’s age and preferred days so your staff can call back with a specific class, not a generic pitch. Our post on {L('/blog/facebook-lead-ads-bad-leads-fix-quality/', 'fixing low-quality Facebook leads')} goes deeper.</p>"""),

            ("How should a swim school run a waitlist?", f"""<p>A waitlist is a marketing asset if you treat it as one. Most schools treat it as a spreadsheet nobody opens.</p>
<!--fig:waitlist-->
<p>When you’re full for summer, keep the ads running at a lower budget with a different message: “Join the waitlist for June and July” or “Fall enrollment opens Aug. 1.” A parent who joins in May is an easy fall enrollment, and a family that can’t get in anywhere often stays loyal to the school that kept them in the loop.</p>
<p>Plan for Houston weather too. A hurricane, a freeze or a long power outage can close a pool for days, so have make-up lesson rules written down and a text template ready. Families remember how you handled the week the pool was closed far longer than they remember the closure.</p>"""),

            ("School, daycare and HOA partnerships", f"""<p>Some of the best enrollment channels in Houston don’t involve an ad platform at all. They involve the people parents already trust.</p>
<!--fig:partners-->
<p>A few cautions. Lessons at an HOA or apartment pool need written permission from the association or property manager and proof of insurance, and many HOAs have rules about commercial use of amenities. Don’t assume. School districts and PTOs have their own rules about flyers and vendor promotions, so ask before you send anything home in a backpack. And if you sponsor a youth team or a school fun run, show up; a banner nobody sees does little. Our post on {L('/blog/local-sponsorships-youth-sports-the-woodlands-houston/', 'local sponsorships in The Woodlands and Houston')} has more on getting a return from them.</p>
<p>Daycares and preschools are worth special attention for infant and toddler programs, and our {L('/blog/daycare-marketing-houston-the-woodlands/', 'daycare marketing guide')} explains how those businesses think about parent communication. New movers are another strong audience: families who just bought a house with a pool in Magnolia or Tomball are thinking about water safety in their first week. See {L('/blog/new-mover-marketing-the-woodlands-houston/', 'new mover marketing')} for how to reach them.</p>"""),

            ("A 90-day plan to fill summer and keep fall", f"""<p>If it’s December or January as you read this, you’re on time for summer 2027. Here’s the order we’d work in.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>When</th><th>What to do</th></tr></thead>
<tbody>
<tr><td>Days 1-30</td><td>Fix the Business Profile, publish class schedules and prices on the site, set up call and booking tracking, write the water safety page, collect photo releases</td></tr>
<tr><td>Days 31-60</td><td>Launch search ads split by age group; start Meta ads to parents within your radius; open summer registration to current families first; pitch two daycares and one PTO</td></tr>
<tr><td>Days 61-90</td><td>Shift Meta creative to “summer spots filling”; run the April safety series by email; start the waitlist; plan fall “keep the skills” offer for current families</td></tr>
</tbody></table></div>
<p>Budgets vary a lot with the number of pools and how competitive your ZIP codes are. For a single-location school, $1,500 to $4,000 a month in ad spend across Google and Meta during the spring push is a common range in our experience, dropping in late summer and winter. That’s a starting point, not a benchmark. The number that matters is cost per enrolled family against what a family is worth over a year.</p>
<!--fig:mindset-->"""),

            ("Mistakes we see in swim school marketing", f"""<p>The same few problems come up again and again in kids’ activity businesses, swim included.</p>
<ul>
<li>Starting ads in May, when the parents who plan ahead are already enrolled somewhere else.</li>
<li>No prices or schedule on the website, which forces a phone call many parents won’t make.</li>
<li>Targeting all of Houston instead of a 15-minute drive.</li>
<li>Using scary statistics in ads instead of on a helpful safety page.</li>
<li>Letting the fall drop happen instead of offering a reason to keep swimming.</li>
<li>Photos of children with no signed release on file.</li>
</ul>
<p>If you also run other kids’ programs, our posts on {L('/blog/dance-studio-marketing-the-woodlands-houston/', 'dance studio marketing')} and {L('/blog/martial-arts-studio-marketing-the-woodlands-houston/', 'martial arts studio marketing')} cover the same parent-driven enrollment cycle from different angles. Our {L('/services/paid-social-advertising/', 'paid social')} and {L('/services/search-marketing/', 'search')} teams build these campaigns for businesses around Houston and The Woodlands.</p>
<p>Tell us about your pools, your classes and how full you want to be by June, and a senior strategist will put together a plan for your school. When you’re ready, <a href="/contact/">get in touch</a>.</p>"""),
        ],
        "faq": [
            ("How much do swim schools spend on advertising in Houston?",
             "It depends on the number of pools, class capacity and how many competitors sit within a short drive. For a single-location school, spending between $1,500 and $4,000 a month on Google and Meta ads during the spring enrollment push is common in our experience, with lower spend in late summer and winter. Judge it by cost per enrolled family, not cost per click."),
            ("When should a swim school start advertising for summer lessons?",
             "Start in February. Parents begin planning summer around spring break and camp registration, and many good class times are gone by May. Open summer registration to current families first, then launch search and Meta ads to new families in late February or early March. Keep a smaller budget running after you fill up so new families can join a waitlist for later sessions."),
            ("Can I use photos of kids in swim school ads on Facebook and Instagram?",
             "Yes, as long as you have written permission from a parent or guardian for every child who appears, and you keep the signed release on file. Avoid naming or tagging children, skip close-ups in swimsuits, and use real lesson footage rather than stock images. Aim the ads themselves at adults, since Meta only allows age and location targeting for teens."),
            ("How many children drown in Texas each year?",
             "According to the Texas Department of Family and Protective Services, 88 children drowned in Texas in 2025 and 103 in 2024. Harris County had 14 of the 2025 deaths. Pools account for more than half, with bathtubs and open water making up most of the rest. Young children are at the highest risk, and the CDC says close, constant supervision is needed even after lessons."),
            ("Do swim lessons reduce drowning risk for toddlers?",
             "The CDC says formal swimming lessons can reduce the risk of drowning, and it also says children who have had lessons still need close and constant supervision near water. Lessons are one layer of protection alongside fences, supervision and safe bathtub habits. Responsible swim schools explain that clearly and never promise that a child will be completely safe in the water."),
        ],
        "figures": {
            "season": {
                "type": "columns",
                "title": "When Houston parents look for swim lessons",
                "sub": "Relative inquiry volume by month for an indoor swim school",
                "labels": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
                "values": [35, 48, 72, 90, 100, 88, 62, 50, 40, 36, 28, 22],
                "highlight": [2, 3, 4],
                "y_label": "Relative interest",
                "note": "Illustrative example",
                "alt": "Column chart of seasonal swim lesson demand for swim schools in Houston and The Woodlands, peaking in spring",
                "caption": "Demand builds months before the heat. Budget should rise in February and March.",
            },
            "map": {
                "type": "map",
                "title": "Swim school trade areas around Houston",
                "sub": "Most families pick a pool within a short drive of home or school",
                "highlight": ["The Woodlands", "Spring", "Katy", "Cypress", "Kingwood", "Sugar Land", "Tomball"],
                "alt": "Map of Greater Houston swim school markets from The Woodlands and Spring to Katy, Cypress and Sugar Land",
                "caption": "Think in drive times, not in “Houston.” A 15-minute radius is your real market.",
            },
            "where": {
                "type": "bars",
                "title": "Where Texas children drowned in 2025",
                "sub": "88 child drownings, by location",
                "items": [["Pools (backyard, apartment, community, hotel)", 49, "49"], ["Open water (ponds, lakes, rivers, creeks)", 20, "20"], ["Bathtubs", 17, "17"], ["Buckets", 2, "2"]],
                "highlight": [0],
                "note": "Source: Texas DFPS 2025 child drowning data (our tally of the county table)",
                "alt": "Bar chart of where Texas children drowned in 2025, relevant to swim school marketing in Houston and The Woodlands",
                "caption": f"From {SRC['dfps25']}. Lessons address some of this risk; supervision addresses all of it.",
            },
            "funnel": {
                "type": "funnel",
                "title": "From search to enrolled family",
                "stages": [["Search or ad", "Calls, clicks"], ["Site or profile visit", "Booking starts"], ["Trial booked", "Fast callback"], ["First lesson", "Show rate"], ["Enrolled 3+ months", "Retention"]],
                "note": "Illustrative example",
                "alt": "Funnel of the swim school enrollment process for Houston and The Woodlands families, from search to enrollment",
                "caption": "Most schools lose families at the booking and first-lesson stages, not the ad.",
            },
            "waitlist": {
                "type": "steps",
                "title": "A waitlist that turns into enrollments",
                "sub": "What we would set up for a full swim school",
                "steps": [["Capture", "Short form: child’s age, level, preferred days and times."], ["Confirm", "Instant text and email saying where they are and what happens next."], ["Update", "A note every few weeks, even if nothing has opened."], ["Offer", "Text the next opening to families who match it, with a 24-hour hold."], ["Convert", "Unclaimed spots go to the next family; track fill time."]],
                "alt": "Five-step swim school waitlist process for Houston and The Woodlands swim schools",
                "caption": "Families who wait and hear from you are far more likely to enroll than families who wait in silence.",
            },
            "partners": {
                "type": "checklist",
                "title": "Partnerships worth a phone call",
                "sub": "Low-cost enrollment channels for Houston swim schools",
                "items": ["Daycares and preschools near your pool", "Elementary school PTOs (ask about flyer rules)", "Pediatric and family practices", "HOAs with pools (written permission, insurance)", "Apartment communities with pools", "Youth sports leagues and camps", "Real estate agents selling homes with pools", "Pool builders and pool service companies"],
                "alt": "Checklist of local partnership ideas for swim school marketing in Houston and The Woodlands",
                "caption": "One good daycare partnership can fill a toddler class for a year.",
            },
            "mindset": {
                "type": "compare",
                "title": "Two ways to market a swim school",
                "left": {"title": "Summer-only marketing", "items": ["Ads start in May", "Fear-based headlines", "All of Houston as the target", "No prices online", "Families drop in September"]},
                "right": {"title": "Year-round enrollment", "items": ["Ads build from February", "Helpful safety page, cited", "15-minute drive radius", "Schedule and prices posted", "Fall offer keeps skills going"]},
                "alt": "Comparison of summer-only and year-round swim school marketing for Houston and The Woodlands",
                "caption": "Same pool, same instructors. The second approach fills more of the calendar.",
            },
        },
    },

    # ------------------------------------------------------------------ post 2: florists
    {
        "slug": "florist-marketing-the-woodlands-houston",
        "title": "Florist Marketing in The Woodlands and Houston: Valentine’s, Mother’s Day and Everyday Orders",
        "seo_title": "Florist Marketing in The Woodlands & Houston",
        "desc": "Florist marketing in The Woodlands and Houston: beat order gatherers, fix your Google profile, set delivery zones and plan Valentine’s and Mother’s Day.",
        "category": "Local marketing",
        "icons": ["Google Business Profile", "Google Ads", "Instagram"],
        "art": "b5",
        "hero": "pins",
        "hero_alt": "Illustration of map pins for florist marketing and delivery zones in The Woodlands and Houston",
        "related": ["wedding-venue-marketing-houston-montgomery-county", "funeral-home-marketing-houston", "google-business-profile-number-one-asset"],
        "sections": [
            (None, f"""<p>Picture a man in Denver whose mother lives off Woodlands Parkway. It’s Feb. 12. He searches “florist The Woodlands TX,” clicks the first result that looks local, and pays $95 plus a “service fee.” The site isn’t a shop in The Woodlands at all. It forwards the order to a real local florist for less than he paid, and the arrangement that shows up is smaller than the photo. His mother calls the florist whose name is on the card to complain.</p>
<p>That florist never saw the $95. That’s the problem in one paragraph.</p>
<p><b>The short answer:</b> florist marketing in The Woodlands and Houston comes down to owning your direct orders. That means a complete Google Business Profile, search ads on delivery and occasion keywords (including out-of-town senders), clear delivery zones, a website that takes orders without a middleman, and holiday capacity planned weeks ahead.</p>
<p>Everything below is about getting more of those orders to come straight to you, at your prices, on your terms.</p>"""),

            ("What is an order gatherer, and why does it cost local florists?", f"""<p>An order gatherer is a company that takes flower orders online or by phone and passes them to a local shop to fill. {SRC['safrc']} is careful to say order gathering itself is a legitimate part of the floral business. The trouble is the deceptive version: misleading ads and websites that pose as local shops, spoofed caller ID, and callers who misstate who they are. SAF launched a Deceptive Order Gatherer Resource Center in July 2026 with steps for documenting and reporting it.</p>
<p>{SRC['saf19']} names the practices it opposes, including falsely presenting a business as local, charging service fees without clear disclosure, misrepresenting identity or affiliation, and transmitting orders to the filling florist below the stated retail price and delivery fee. That last one is how a $95 order becomes a $65 arrangement.</p>
<p>Consumers get burned too. {SRC['bbb']} warns about sites with exceptionally low prices, missing or fake addresses and phone numbers, stock photos and last-minute urgency, and tells shoppers to confirm a real address and use a local florist when they can.</p>
<!--fig:direct-->
<p>You can’t stop order gatherers from advertising. You can make your own shop easier to find, easier to verify as real and easier to order from. Tell your customers how to recognize you: your street address, your phone number, your name on the website. Put “We’re a real shop at [your address]” right on the homepage. It sounds obvious. Next to a faceless national site, it works.</p>"""),

            ("Should a florist drop wire services?", f"""<p>Not necessarily, and not all at once. Wire services can bring in orders you wouldn’t otherwise get, particularly sympathy orders sent from out of state. The question is what share of your revenue comes through them, what it costs after every fee, and who owns the customer relationship afterward.</p>
<p>We won’t quote a standard fee split, because it varies by service, plan and order, and we couldn’t verify a current one from a primary source. Pull your last 12 months of statements and work out your real net on an incoming order after membership, transaction, marketing and technology fees. Compare that with what you keep on a direct order from your own site. Most owners who do the math find the gap is wider than they thought.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Order source</th><th>Who owns the customer</th><th>What you keep</th><th>When it makes sense</th></tr></thead>
<tbody>
<tr><td>Walk-in or phone</td><td>You</td><td>Full price</td><td>Always; make the number easy to find</td></tr>
<tr><td>Your own website</td><td>You (email, address, occasion dates)</td><td>Full price, minus card and software fees</td><td>Always; this is where marketing should point</td></tr>
<tr><td>Wire service incoming</td><td>The sender’s florist or network</td><td>Order value minus fees (check statements)</td><td>Filling slow days; out-of-town sympathy orders</td></tr>
<tr><td>Order gatherer</td><td>The gatherer</td><td>Often less than the customer paid</td><td>Rarely, and only with clear terms</td></tr>
</tbody></table></div>
<p>A sensible path is to keep the wire relationship while you build direct demand, then reduce it once your own site and Google traffic carry the busy weeks. The same logic applies to restaurants and delivery apps; our post on {L('/blog/restaurant-direct-online-ordering-vs-delivery-apps/', 'direct online ordering versus delivery apps')} walks through the numbers in that industry.</p>"""),

            ("Google Business Profile for florists", f"""<p>Your profile is the first thing a customer in The Woodlands, Spring or Conroe sees when they search “florist near me.” It’s also your best defense against look-alike listings, because a complete, verified profile with real photos and recent reviews is hard to imitate.</p>
<ul>
<li><b>Name:</b> your real shop name, exactly as it appears on your sign. {SRC['gbpguide']} don’t allow unnecessary information in the name, so “Rosewood Flowers” stays “Rosewood Flowers,” not “Rosewood Flowers Same Day Delivery The Woodlands.”</li>
<li><b>Category:</b> Florist as the primary category; add secondary categories only if they’re true.</li>
<li><b>Hours and holiday hours:</b> set special hours for Valentine’s week, Mother’s Day weekend and the December holidays well ahead.</li>
<li><b>Delivery area:</b> if you have a storefront and deliver, list your delivery areas. Google allows up to 20 service areas and says the total area shouldn’t extend beyond about two hours of driving, per {SRC['gbparea']}. The path is Edit profile, then Location, then Service area.</li>
<li><b>Products and photos:</b> add your best-selling arrangements with prices, and post fresh photos of real work weekly. Stock photos are one of the BBB’s warning signs for fake florists. Don’t look like one.</li>
<li><b>Reviews:</b> ask every happy recipient and sender. A note in the delivery card with a QR code works well.</li>
</ul>
<p>If you spot a listing using your shop name or a fake address near you, report it through Google’s redressal process and keep screenshots. Our post on {L('/blog/google-business-profile-number-one-asset/', 'why your Business Profile is your top asset')} covers the rest of the setup, and {L('/blog/apple-business-connect-bing-places-houston/', 'Apple Business Connect and Bing Places')} matter more than you’d think for iPhone users asking Siri for a florist.</p>"""),

            ("How should a florist set delivery zones in Houston?", f"""<p>Houston is huge, traffic is unpredictable and a delivery driver on I-45 at 5 p.m. is not making money. Zones keep your delivery fees honest and your drivers sane.</p>
<!--fig:zones-->
<p>Build zones around drive time from your shop, not straight-line miles. From a shop in The Woodlands, Shenandoah and Oak Ridge North are close; Conroe and Spring are a reasonable second ring; Magnolia, Tomball and Kingwood are farther than they look on a map once you add the Grand Parkway or FM 1960 at the wrong hour. Downtown Houston or the Texas Medical Center is a different trip entirely.</p>
<!--fig:fees-->
<p>Put the zones and fees on your website in plain text with a ZIP code lookup at checkout. Customers hate surprise delivery fees more than they hate delivery fees. And set a same-day cutoff time for each zone, shown on the product page.</p>
<p>Here’s the part most florists miss in Google Ads. A big share of flower orders come from people who don’t live near the recipient: the son in Denver, the coworker in Dallas, the sister in Chicago. Google Ads’ default location option, “Presence or interest,” reaches people who are in your area <i>or</i> have shown interest in it, per {SRC['gadsloc']}. For most local businesses we switch that to Presence. For a florist, “Presence or interest” is often the right call, as long as your keywords name your delivery area (“flower delivery the woodlands tx”). Test it in a separate campaign so you can see where orders come from.</p>"""),

            ("Google Ads keywords and negatives for florists", f"""<p>Flower searches are highly intent-driven. Someone searching “sympathy flowers delivered to [funeral home]” is ready to buy within minutes. Organize campaigns by occasion so the ad and the landing page match what the person wants.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Campaign</th><th>Example keywords</th><th>Negatives to add</th></tr></thead>
<tbody>
<tr><td>Delivery, general</td><td>flower delivery the woodlands, florist near me, same day flower delivery spring tx</td><td>wholesale, bulk, seeds, artificial, silk</td></tr>
<tr><td>Sympathy</td><td>funeral flowers conroe, sympathy flowers houston, casket spray</td><td>funeral home jobs, obituaries (test this one)</td></tr>
<tr><td>Occasions</td><td>birthday flowers delivered the woodlands, anniversary roses kingwood</td><td>how to, diy, coloring</td></tr>
<tr><td>Weddings and events</td><td>wedding florist the woodlands, event florist houston</td><td>free, cheap diy, jobs, classes</td></tr>
<tr><td>All campaigns</td><td>Your shop name</td><td>jobs, hiring, course, florist school, flower shop for sale</td></tr>
</tbody></table></div>
<p>Sample headlines for the delivery campaign: “Real Florist in The Woodlands,” “Hand-Delivered by Our Team,” “Order by 1 p.m. for Same Day,” “See Our Shop on Research Forest.” Swap in your own street. The point is to sound like the local shop you are.</p>
<p>If your site runs on Shopify or a florist platform with a product feed, Shopping ads can show actual arrangements with prices in search results. Our {L('/blog/google-shopping-ads-shopify-setup-guide/', 'Google Shopping setup guide')} explains the feed and Merchant Center steps.</p>"""),

            ("Valentine’s Day and Mother’s Day: plan capacity first, ads second", f"""<p>The two biggest flower holidays are big for everyone, which is exactly why they need planning. Consumers were expected to spend a record $29.1 billion on Valentine’s Day 2026, with 41% planning to buy flowers and about $3.1 billion going to flowers, per {SRC['nrfvday']}. Mother’s Day spending was forecast at a record $38 billion, with 75% of shoppers planning to buy flowers and $3.2 billion projected for them, per {SRC['nrfmday']}.</p>
<!--fig:holidays-->
<p>For a local shop, the limit isn’t demand. It’s stems, designers, coolers and drivers. Valentine’s Day 2027 falls on a Sunday and Mother’s Day 2027 is May 9, also a Sunday. A Sunday Valentine’s spreads deliveries across Friday and Saturday, and many offices won’t accept deliveries on the weekend, so push early-delivery messaging hard.</p>
<!--fig:timeline-->
<p>The capacity math drives the marketing. Decide how many orders you can fill per day, set a pre-order cutoff, and simplify the menu to designs your team can build quickly. When you hit your cap for a day, pause or redirect the ads. Paying for clicks you can’t fulfill is the most common holiday waste we see in retail accounts. Raise your delivery minimums for the holiday window and say so clearly on the site.</p>
<p>After the holiday, email every new customer within a week with a thank-you and an invitation to save birthdays and anniversaries. A Valentine’s first-timer who gets a reminder before their partner’s birthday is the cheapest repeat order you’ll ever get.</p>
<!--fig:funnel-->
<p>Our {L('/blog/holiday-marketing-checklist/', 'holiday marketing checklist')} has the full pre-season list.</p>"""),

            ("Everyday orders: funerals, weddings and corporate accounts", f"""<p>Holidays make headlines. Everyday orders pay the rent.</p>
<p><b>Sympathy.</b> Funeral work is steady and time-sensitive. Build relationships with funeral homes in your delivery zones: know their delivery windows, service schedules and where arrangements go. Make your site’s sympathy page searchable by funeral home name, with delivery instructions for each. Our {L('/blog/funeral-home-marketing-houston/', 'funeral home marketing post')} shows how those businesses think about vendors and families.</p>
<p><b>Weddings.</b> Wedding clients book months ahead and compare portfolios carefully. Keep a gallery of real weddings by venue, because couples search for their venue name plus “florist.” Spring and fall are peak season around Houston and Montgomery County, and summer heat changes which flowers hold up outdoors; say so in consultations. Venues are referral partners, so our post on {L('/blog/wedding-venue-marketing-houston-montgomery-county/', 'wedding venue marketing')} is worth reading.</p>
<p><b>Corporate accounts.</b> Weekly lobby arrangements, client gifts, employee milestones and event décor. Offices along the Energy Corridor, in The Woodlands’ Town Center and Hughes Landing, and around the Galleria order on a schedule and pay on invoice. One standing weekly order can be worth more over a year than a busy Valentine’s week, and it fills the slow days.</p>
<!--fig:corporate-->
<p>Approach corporate prospects with a specific offer: a recurring lobby arrangement at a set monthly price, a gifting program with an order form their assistant can use, and one point of contact. LinkedIn and a short email to office managers work better than ads here.</p>"""),

            ("A first 60 days, and the mistakes to avoid", f"""<p>Here’s how we’d sequence the work for a single-shop florist in The Woodlands or Houston.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>When</th><th>What to do</th></tr></thead>
<tbody>
<tr><td>Weeks 1-2</td><td>Fix the Business Profile; add zones, fees and cutoffs to the site; set up order and call tracking</td></tr>
<tr><td>Weeks 3-4</td><td>Launch delivery and sympathy search campaigns; test “Presence or interest” in its own campaign</td></tr>
<tr><td>Weeks 5-6</td><td>Start the saved-dates email program; send the corporate offer to 25 local offices</td></tr>
<tr><td>Weeks 7-8</td><td>Plan holiday capacity and menu; build holiday landing pages; schedule ads with daily caps</td></tr>
</tbody></table></div>
<p>Mistakes we see: keyword-stuffed business names that get profiles suspended, holiday ads still running after the shop is sold out, delivery fees that only appear at the last checkout step, stock photos, and no follow-up with holiday first-timers. If you text customers, follow Texas and federal consent rules; our post on {L('/blog/sms-marketing-small-business-texas-rules/', 'SMS marketing rules in Texas')} covers them.</p>
<p>Ad budgets vary with your delivery area and how hard you push the holidays. In our experience, a single shop might spend $800 to $2,500 a month most of the year and several times that in the two weeks before Valentine’s Day and Mother’s Day. Set the holiday budget from your capacity, not the other way around.</p>
<p>Our {L('/services/search-marketing/', 'search marketing')} team builds campaigns like these for local businesses around Houston and The Woodlands. Tell us about your shop, your delivery area and what a good year looks like, and a senior strategist will build a plan around it. Whenever you’re ready, <a href="/contact/">get in touch</a>.</p>"""),
        ],
        "faq": [
            ("How do I know if a florist website is a real local shop?",
             "Look for a street address you can find on a map, a local phone number, and the shop’s name matching its Google Business Profile and storefront sign. Real shops usually show photos of their own work rather than stock images. The Society of American Florists and the Better Business Bureau both suggest confirming the address and contact details before ordering, especially right before a holiday."),
            ("Why did my Google Business Profile get suspended after I added keywords to my florist name?",
             "Google’s guidelines say your business name should reflect your real-world name and that adding unnecessary information is not permitted. Adding words like “same day delivery” or a city name to your listing name can trigger a suspension or a forced edit. Change the name back to exactly what is on your sign and storefront, then request reinstatement if the profile was suspended."),
            ("How far in advance should a florist start Valentine’s Day marketing?",
             "Plan capacity and your menu in early January, open pre-orders about three weeks out, and run ads hardest in the ten days before the holiday. In 2027 Valentine’s Day falls on a Sunday, so push Friday and Saturday delivery, since many offices are closed on weekends. Set a daily order cap and pause or redirect ads once you reach it."),
            ("Should florists target people outside Houston in Google Ads?",
             "Often, yes. Many flower orders are placed by people in other cities sending to someone in Houston or The Woodlands. Google Ads’ Presence or interest setting can reach those senders when your keywords name your delivery area. Run it in a separate campaign from your local-only campaign so you can compare order volume, cost per order and average order value."),
            ("How can a small flower shop get corporate accounts in The Woodlands?",
             "Offer office managers something specific and easy: a weekly lobby arrangement at a fixed monthly price, a client gifting program with a simple order form, and one person to contact. Start with offices near your shop, such as those around Town Center and Hughes Landing, and follow up with a sample arrangement. Standing orders smooth out the slow weeks between holidays."),
        ],
        "figures": {
            "direct": {
                "type": "compare",
                "title": "Order gatherer vs. a direct order",
                "left": {"title": "Through an order gatherer", "items": ["Customer pays a service fee", "Order forwarded at a lower price", "Smaller arrangement than pictured", "Gatherer keeps the customer data", "Complaints land on your shop"]},
                "right": {"title": "Direct from your shop", "items": ["Your price, your delivery fee", "Designed to match the photo", "You keep the email and dates", "Easy reorder next birthday", "Reviews build your profile"]},
                "alt": "Comparison of order gatherer and direct florist orders for flower shops in The Woodlands and Houston",
                "caption": f"Deceptive practices as described by {SRC['saf19']}.",
            },
            "zones": {
                "type": "map",
                "title": "Delivery zones from a shop in The Woodlands",
                "sub": "Zones built on drive time, not miles",
                "highlight": ["The Woodlands", "Shenandoah", "Spring", "Conroe", "Magnolia", "Tomball", "Kingwood"],
                "alt": "Map of florist delivery zones from The Woodlands to Spring, Conroe, Magnolia, Tomball and Kingwood near Houston",
                "caption": "A Kingwood delivery at rush hour takes longer than the map suggests. Price it that way.",
            },
            "fees": {
                "type": "bars",
                "title": "Sample delivery fees by zone",
                "sub": "For a florist based in The Woodlands",
                "items": [["Zone 1: The Woodlands, Shenandoah", 12, "[your fee]"], ["Zone 2: Spring, Conroe", 18, "[your fee]"], ["Zone 3: Magnolia, Tomball, Kingwood", 25, "[your fee]"], ["Zone 4: Inner Houston, Medical Center", 35, "[your fee]"]],
                "highlight": [0],
                "note": "Illustrative example: bar lengths show relative cost, set your own prices",
                "alt": "Bar chart of sample florist delivery fee tiers by zone in The Woodlands and Houston",
                "caption": "Show the fee by ZIP code before checkout, not at the last step.",
            },
            "holidays": {
                "type": "stats",
                "title": "The two big flower holidays, 2026",
                "stats": [["41%", "planned to buy flowers for Valentine’s Day"], ["$3.1B", "projected Valentine’s flower spending"], ["75%", "planned to buy flowers for Mother’s Day"], ["$3.2B", "projected Mother’s Day flower spending"]],
                "note": "Source: National Retail Federation 2026 surveys",
                "alt": "Stats on Valentine’s Day and Mother’s Day flower spending for florists in The Woodlands and Houston",
                "caption": f"From {SRC['nrfvday']} and {SRC['nrfmday']}.",
            },
            "timeline": {
                "type": "steps",
                "title": "Valentine’s 2027 countdown",
                "sub": "Feb. 14, 2027 is a Sunday",
                "steps": [["Early January", "Set daily capacity, order flowers, simplify the menu."], ["Jan. 20-25", "Build holiday pages; open pre-orders to past customers."], ["Feb. 1", "Launch search and social ads with daily order caps."], ["Feb. 8-11", "Push Friday and Saturday delivery; offices close weekends."], ["Feb. 12-13", "Peak delivery; pause ads when days sell out."], ["Feb. 15-20", "Thank-you emails; invite customers to save dates."]],
                "alt": "Timeline for Valentine’s Day 2027 florist marketing in The Woodlands and Houston",
                "caption": "Mother’s Day (May 9, 2027) follows the same pattern, shifted three months.",
            },
            "corporate": {
                "type": "checklist",
                "title": "A corporate flower program offer",
                "sub": "What office managers want to see",
                "items": ["Weekly or biweekly lobby arrangement", "Fixed monthly price, invoiced", "Client gift order form with set tiers", "Employee birthday and milestone options", "One named contact and a direct number", "Delivery windows that fit office hours", "Holiday décor quotes by October"],
                "alt": "Checklist for a corporate florist program aimed at offices in The Woodlands and Houston",
                "caption": "Recurring orders fill the weeks between holidays.",
            },
            "funnel": {
                "type": "funnel",
                "title": "Turning a holiday buyer into a regular",
                "stages": [["Holiday order", "Valentine’s"], ["Thank-you email", "Within a week"], ["Saves a date", "Birthday"], ["Reminder email", "10 days before"], ["Repeat order", "Full price"]],
                "note": "Illustrative example",
                "alt": "Funnel showing how florists in The Woodlands and Houston turn holiday customers into repeat buyers",
                "caption": "The saved-dates program is the cheapest marketing a florist can run.",
            },
        },
    },

    # ------------------------------------------------------------------ post 3: liquor and wine stores
    {
        "slug": "liquor-wine-store-marketing-houston-tabc",
        "title": "Liquor and Wine Store Marketing in Houston: What TABC Allows",
        "seo_title": "Liquor Store Marketing in Houston: What TABC Allows",
        "desc": "What TABC lets Houston liquor and wine stores advertise: prices, social posts, loyalty, email, tastings, and Google and Meta alcohol ad rules, cited.",
        "category": "Local marketing",
        "icons": ["Google", "Meta", "Google Business Profile"],
        "art": "b6",
        "hero": "shield",
        "hero_alt": "Illustration of a shield for TABC-compliant liquor and wine store marketing in Houston",
        "related": ["brewery-winery-taproom-marketing-houston-the-woodlands", "sms-marketing-small-business-texas-rules", "business-sign-rules-the-woodlands-houston"],
        "sections": [
            (None, f"""<p>There’s a persistent belief among Texas liquor store owners that you can’t advertise prices. It’s wrong. Texas package stores can advertise brands and prices on their website, on social media and in email. What they can’t do is narrower, and it’s where stores actually get into trouble: coupons for alcohol, supplier-paid advertising, prices on signs readable from the street, and promoting tastings in the wrong channels.</p>
<p><b>The short answer:</b> TABC allows Houston package stores to advertise brands and prices online, in email and on social media, as long as the store pays the full cost and no supplier benefits it. Coupons or rebates for alcohol, supplier-funded ads, exterior price signs and paid ads for tastings are off-limits. Google and Meta add their own 21+ rules.</p>
<p>This guide walks through the rules with citations to TABC’s own materials, then turns them into a marketing plan. It isn’t legal advice. Rules change, and a call to TABC or an alcohol attorney is cheap insurance before a big campaign.</p>"""),

            ("What can a Texas package store advertise?", f"""<p>Here’s the quick reference. Each line links back to the rule or the TABC guidance it comes from.</p>
<!--fig:rules-->
<div class="tbl bp-tbl"><table>
<thead><tr><th>Marketing activity</th><th>Allowed?</th><th>Where it comes from</th></tr></thead>
<tbody>
<tr><td>Brand names and prices in your own ads</td><td>Yes, if you pay the full cost and no supplier benefits you</td><td>{SRC['tabcfaq']}; Code §§102.15, 108.05, 108.06</td></tr>
<tr><td>Quantity discounts (“save 10% on 6+ bottles of wine”)</td><td>Yes</td><td>{SRC['mpa012']}</td></tr>
<tr><td>Offers posted on your website or social media</td><td>Yes, if the customer doesn’t have to present the offer to get it</td><td>TABC FAQ; Code §108.02; Rule 45.101(b), (d)</td></tr>
<tr><td>Coupons or rebates redeemable for alcohol</td><td>No</td><td>{SRC['r45101']}(b)</td></tr>
<tr><td>Free items or inducements with an alcohol purchase</td><td>No</td><td>Rule 45.101(a)</td></tr>
<tr><td>Loyalty program with points or discounts</td><td>Yes, with limits; no supplier reimbursement</td><td>{SRC['r45102']}</td></tr>
<tr><td>Prices on exterior signs readable from outside</td><td>No</td><td>{SRC['r45105']}(a)(3)</td></tr>
<tr><td>Price flyers handed out on a public street</td><td>No</td><td>TABC FAQ</td></tr>
<tr><td>Ads paid for, in whole or part, by a distributor or brand</td><td>No</td><td>Rule 45.110(c)(3); Rule 45.105(d)(2)</td></tr>
<tr><td>Paid social or search ads promoting an in-store tasting</td><td>No; on-site, direct mail, email and your website only</td><td>{SRC['pscourse']}; Code §22.18</td></tr>
</tbody></table></div>
<p>The pattern is simple once you see it. Texas runs a three-tier system that keeps producers, distributors and retailers financially separate, so most of the advertising rules exist to stop suppliers from paying retailers in disguise and to stop retailers from using freebies to sell alcohol.</p>"""),

            ("Can a Texas liquor store advertise prices?", f"""<p>Yes. TABC’s FAQ says retailers may advertise brands and prices “as long as the retailer does not receive any benefit from the manufacturer or distributor,” and the retailer has to cover the full cost of the ad, per {SRC['tabcfaq']}. {SRC['mpa012']} gives off-premise examples that are allowed, like “case of beer for $25” and “save 10% when you buy 6 or more bottles of wine.”</p>
<p>The limits:</p>
<ul>
<li><b>No exterior price signs.</b> A retailer may not advertise any alcohol price on a sign, billboard, marquee or other display where it can be read from outside the premises, per {SRC['r45105']}(a)(3). Inside the store, price tags and shelf talkers are fine. Our post on {L('/blog/business-sign-rules-the-woodlands-houston/', 'business sign rules in The Woodlands and Houston')} covers the city and township side.</li>
<li><b>No purchase-tied deals.</b> MPA012 says requiring an alcohol purchase to get a discounted alcohol item is an illegal inducement. Off-premise two-for-one pricing “may or may not be legal, depending on how the pricing is structured,” per the TABC FAQ. Price the bundle as its own item and get a second opinion before you run it.</li>
<li><b>No street flyers.</b> TABC says advertising alcohol prices on a flyer distributed on a public street is illegal.</li>
<li><b>Loss leaders.</b> TABC investigates below-cost pricing case by case rather than banning it outright.</li>
</ul>
<p>So a Facebook post that says “Weekend price on [brand] 1.75L: [your price]” is fine. A banner on the front of the building with the same price is not. A post that says “Show this post at the register for $5 off” is a problem, because the customer has to present it and it works like a coupon.</p>"""),

            ("Supplier money and co-op advertising: the rule that catches stores", f"""<p>This is where the friendliest offers cause the biggest headaches. A brand rep offers to “boost” your Instagram post about their bourbon, or a distributor wants to pay for a radio spot that mentions your store. Both are trouble.</p>
<p>TABC’s rules treat providing or purchasing, in whole or in part, any advertising that benefits a specific retailer as an illegal inducement (Rule 45.110(c)(3)), and the agency reads that to include any ad that lists a retailer’s trade name or logo, per {SRC['tabcfaq']}. A retailer can’t put its name on a sign a supplier provided (Rule 45.113(d)(3)). Online, retailers may advertise through their own website or third-party advertising unless it’s funded directly or indirectly by an upper-tier member, per {SRC['r45105']}(d)(2).</p>
<p>Upper-tier members can list retail locations where their products are sold (Code §108.09), but no payment, incentive or compensation for that listing is allowed. So a brand’s “where to buy” page that includes your store is fine. A brand paying for your ads is not.</p>
<p>The practical rule for your marketing team: every dollar of ad spend that mentions your store comes from your store’s bank account, and nobody from the supply side touches the ad account. If you hire an agency, make sure it knows this. TABC holds industry members accountable for ads created by their agents, per {SRC['mpa012']}.</p>"""),

            ("Google Ads alcohol policy for liquor stores", f"""<p>Google allows ads that promote alcohol sales in the United States as long as they don’t target minors and they target approved locations, per {SRC['galc']}. The expected status for a compliant alcohol ad is “Eligible (limited),” so don’t panic when you see it. It means the ad is restricted by age and location, which is the point.</p>
<p>The detail that changes strategy: for personalized ads involving alcohol, only predefined Google audiences may be used. Advertiser-curated, custom and remarketing segments have to be removed. In plain terms, you can’t run a classic remarketing campaign to everyone who visited your wine pages. Google also rolled out a revised alcohol policy on Sept. 30, 2026, and warned that violations of the irresponsible alcohol advertising standards could lead to account suspension, per {SRC['galcupd']}. Read the current policy before launching and after any warning email.</p>
<p>That leaves search as the strongest Google channel for a package store, because it runs on what people type, not who they are.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Ad group</th><th>Example keywords</th><th>Negatives to add</th></tr></thead>
<tbody>
<tr><td>Store, near me</td><td>liquor store near me, liquor store the woodlands, wine shop spring tx</td><td>jobs, hiring, license, permit, for sale</td></tr>
<tr><td>Wine</td><td>wine store katy, natural wine houston, champagne near me</td><td>wine tasting class, winery tour, making wine</td></tr>
<tr><td>Spirits and allocations</td><td>bourbon store houston, [brand] in stock near me, tequila selection sugar land</td><td>recipe, cocktail recipe, history, rehab</td></tr>
<tr><td>Events and gifts</td><td>party liquor delivery (only if you deliver legally), corporate gift baskets wine</td><td>TABC certification, seller server, bartending school</td></tr>
</tbody></table></div>
<p>One more: Texas package stores are closed on Sundays, per {SRC['wfaa']}. Schedule ads to run Monday through Saturday during and just before store hours, or Saturday-evening ads end up sending people to a locked door on Sunday morning.</p>"""),

            ("Meta alcohol ad rules: 21+ and local law", f"""<p>Meta allows alcohol ads in the U.S. with a minimum age of 21, and ads that reference alcohol must comply with all applicable local laws, per {SRC['metaalc']}. In Ads Manager, set the age minimum to 21 in the ad set’s audience controls before you build anything else. If you use Advantage+ audience, confirm the minimum age control is set to 21, since suggestions can widen the audience.</p>
<p>Creative rules of thumb we use for alcohol accounts:</p>
<ul>
<li>Feature adults who clearly look well over 21. Many brand codes set a higher bar for models, and it costs you nothing to follow it.</li>
<li>Show products, people browsing, staff picks and food pairings, not drinking games or intoxication.</li>
<li>No offers that require showing the post at the register.</li>
<li>Never promote a tasting in a paid ad (more on that below).</li>
<li>Keep the store’s permit name and address consistent with your Business Profile.</li>
</ul>
<p>A sample post: “Staff pick this week: a Texas Hill Country red under [your price]. Ask Maria at the wine counter for the full story. Open until 9 tonight.” It promotes a product and a price, it’s paid for by the store, and nobody has to present anything to get the price.</p>
<p>If an alcohol ad account gets restricted, appeal promptly and keep records of your age settings. Our posts on {L('/blog/meta-ad-account-disabled-restricted-fix/', 'fixing a restricted Meta ad account')} and {L('/blog/google-ads-account-suspended-fix/', 'Google Ads suspensions')} walk through the steps.</p>"""),

            ("Google Business Profile, hours and age gating", f"""<p>For a liquor store, “near me” searches are most of the game, and the map pack is where they end. Keep your profile exact.</p>
<!--fig:numbers-->
<p>Texas package stores may sell from 10 a.m. to 9 p.m. Monday through Saturday, and may not open on Thanksgiving, Christmas or New Year’s Day, per {SRC['pscourse']}. If Christmas or New Year’s falls on a Sunday, stores also close the following Monday, per {SRC['wfaa']}. Set those as special hours in your Business Profile weeks ahead. Holiday weeks are the busiest of the year, and a profile that says “open” on Christmas Day earns angry reviews.</p>
<p>On your website, add an age confirmation screen before visitors see products. It’s standard across the alcohol industry, it shows good faith, and it costs almost nothing. It won’t keep a determined 19-year-old out, so don’t rely on it for anything that requires actual age verification, like delivery.</p>
<p>Inside the store, TABC says people under 21 may not enter a package store unless accompanied by a parent, legal guardian or spouse who is 21 or older, per the permit course. Keep that in mind for any family-friendly event idea.</p>
<p>Our post on {L('/blog/google-business-profile-number-one-asset/', 'why your Business Profile is your top asset')} has the full setup.</p>"""),

            ("Loyalty programs, email and SMS that stay inside the rules", f"""<p>Repeat customers are where a package store makes its money, and Texas actually gives you more room here than most owners assume.</p>
<p>{SRC['r45102']} lets a retailer run a loyalty program that offers discounts on alcoholic and non-alcoholic items it sells directly, and lets points be redeemed on alcohol, as long as no manufacturer or wholesaler reimburses the store for it, directly or indirectly. Coupons are excluded from that rule, and coupons for alcohol remain prohibited under Rule 45.101(b). The working difference: a member discount applied at checkout through the program is fine; a printed or digital “$5 off any wine” coupon is not.</p>
<!--fig:loyalty-->
<p>Email is the workhorse. Weekly staff picks, new allocations, holiday hours, party-planning guides (how many bottles for 50 guests at a backyard party in Cypress), and the tasting calendar. Email is one of the channels TABC allows for tasting announcements, so it does double duty. Our guide to {L('/blog/ecommerce-email-sms-flows-klaviyo/', 'email and SMS flows')} has the automation basics.</p>
<p>SMS works for allocated bottles and holiday hours, but it needs prior express written consent under federal rules and Texas has its own requirements. Read our post on {L('/blog/sms-marketing-small-business-texas-rules/', 'SMS marketing rules for Texas small businesses')} before you text a single customer. Keep alcohol texts to 21+ subscribers by collecting date of birth at sign-up.</p>"""),

            ("What are the TABC rules for tastings at a package store?", f"""<p>Tastings are one of the best tools a wine and spirits store has, and one of the most regulated. Under Code §22.18, as summarized in {SRC['pscourse']}:</p>
<!--fig:tasting-->
<p>The advertising limit is the one marketers miss. Advertising for a tasting is restricted to on-site communication, direct mail and email, and TABC’s course also allows the permit holder’s website. That means no boosted Instagram post, no Facebook event ad and no Google ad for the tasting. Put it on your site’s events page, in your email newsletter and on a sign in the store. Your organic social feed can link to the events page, but don’t pay to push the tasting itself; when in doubt, ask TABC.</p>
<p>When a distillery pours, {SRC['mpb002']} says distiller permit holders may conduct spirits tastings at package stores, the spirits must be bought from the package store hosting the event, and the store may not receive money or anything of value from upper-tier members for hosting. Wholesaler and distributor reps may attend and answer questions but can’t open or pour.</p>
<p>In Houston, there’s also a local fee for the package store tasting permit: $12.50, renewed with your TABC permit, per {SRC['hpc']}. Check with your city or county if you’re outside Houston city limits, in places like Spring, Cypress or unincorporated Montgomery County.</p>"""),

            ("Local events and the Houston calendar", f"""<p>The best package store marketing is tied to what people are already planning. Around Houston, that means rodeo season in March, Fourth of July, back-to-school tailgates, Texans and Astros games, Thanksgiving and the December holidays. Our {L('/blog/houston-marketing-calendar-2027/', '2027 Houston marketing calendar')} lists the dates.</p>
<!--fig:map-->
<p>Your trade area is small. A store in Pearland isn’t competing with one in Kingwood, and most customers shop within a few miles of home or on the way home from work along I-45, 290 or 59. Build Google campaigns around the ZIP codes that match your customer list and keep the radius tight. Our post on {L('/blog/geo-fencing-ads-target-customers-nearby/', 'geofencing ads')} explains when tighter targeting helps and when it just shrinks your audience.</p>
<p>Event ideas that stay inside the rules: a staff-led “how to stock a home bar” guide on your site, a food-pairing night with a nearby restaurant (with tasting rules followed), a wine club with a monthly pickup, and holiday party planning help. If you also run a taproom or winery, the rules are different, and our {L('/blog/brewery-winery-taproom-marketing-houston-the-woodlands/', 'brewery and winery marketing guide')} covers them.</p>"""),

            ("A 90-day plan for a Houston liquor or wine store", f"""<div class="tbl bp-tbl"><table>
<thead><tr><th>When</th><th>What to do</th></tr></thead>
<tbody>
<tr><td>Days 1-30</td><td>Audit current ads and signs against the rules above; fix Business Profile hours and holiday closures; add an age gate; launch email capture with date of birth</td></tr>
<tr><td>Days 31-60</td><td>Launch Google search campaigns by category with Sunday excluded; set Meta ad sets to 21+; start weekly staff-pick emails; set up the loyalty program</td></tr>
<tr><td>Days 61-90</td><td>Run the first tasting promoted only on-site, by email and on the website; review which categories drive store visits; plan the holiday season</td></tr>
</tbody></table></div>
<!--fig:funnel-->
<p>For a single store, $1,000 to $3,000 a month in ad spend across Google and Meta is a reasonable starting range in our experience, with more in November and December. Track calls, direction requests and email signups, and ask at the register how people found you.</p>
<!--fig:budget-->
<p>Mistakes we see: offers that require showing a post at checkout, supplier reps “helping” with ad spend, remarketing audiences on alcohol campaigns, Business Profiles showing Sunday hours, and paid ads for tastings. Each one is easy to fix and expensive to ignore.</p>
<p>Our {L('/services/search-marketing/', 'search')} and {L('/services/paid-social-advertising/', 'paid social')} teams build campaigns for Houston and The Woodlands businesses in regulated categories. Tell us about your store and your goals and a senior strategist will build a plan that fits TABC’s rules and the platforms’ policies. When you’re ready, <a href="/contact/">get in touch</a>.</p>"""),
        ],
        "faq": [
            ("Can a liquor store in Texas post prices on Facebook and Instagram?",
             "Yes. TABC says retailers may advertise brands and prices, including on their website and social media, as long as the store pays the full cost and no manufacturer or distributor benefits it. The customer must not have to show the post to get the price, because that works like a coupon. Paid Meta ads also need the audience set to 21 and older."),
            ("Can Texas package stores give out coupons?",
             "Not for alcohol. TABC Rule 45.101(b) prohibits rebates or coupons redeemable by the public for the purchase of alcohol or a discount on it. A store may offer a discount or cents-off coupon on non-alcohol products it sells when no alcohol purchase is required. Loyalty program discounts and points are a separate, allowed category under Rule 45.102."),
            ("Can a liquor store advertise a wine tasting on social media in Texas?",
             "Paid promotion is the problem. Under Alcoholic Beverage Code section 22.18, as TABC explains it, advertising for a package store tasting is limited to on-site communication, direct mail, email and the permit holder’s website. That rules out boosted posts and paid ads for the tasting. Post it on your events page and in your newsletter, and ask TABC if you’re unsure."),
            ("What are liquor store hours in Texas?",
             "Package stores may sell from 10 a.m. to 9 p.m. Monday through Saturday. They are closed on Sundays, Thanksgiving Day, Christmas Day and New Year’s Day, and when Christmas or New Year’s falls on a Sunday they also close the following Monday. Set these as special hours on your Google Business Profile so customers don’t drive to a closed store."),
            ("Does Google allow liquor store ads?",
             "Yes. Google allows ads promoting alcohol sales in the United States as long as they don’t target minors and target approved locations. Compliant ads usually show as Eligible (limited). For personalized alcohol ads, only predefined Google audiences can be used, so custom and remarketing segments must be removed. Google updated its alcohol policy on September 30, 2026."),
        ],
        "figures": {
            "rules": {
                "type": "compare",
                "title": "TABC advertising rules for package stores",
                "left": {"title": "Not allowed", "items": ["Coupons or rebates for alcohol", "Free items with an alcohol purchase", "Prices on exterior signs", "Ads paid for by suppliers", "Paid ads promoting tastings"]},
                "right": {"title": "Allowed", "items": ["Brand and price ads you pay for", "Quantity discounts on wine", "Offers posted on your website", "Loyalty points and discounts", "Tasting news by email and on site"]},
                "alt": "Comparison of what TABC allows and prohibits in liquor and wine store advertising in Houston and The Woodlands",
                "caption": f"Based on {SRC['tabcfaq']}, {SRC['mpa012']} and 16 TAC §§45.101, 45.102 and 45.105.",
            },
            "numbers": {
                "type": "stats",
                "title": "Numbers every Texas package store should know",
                "stats": [["21+", "minimum age for alcohol ads on Meta in the U.S."], ["10-9", "legal selling hours, Monday through Saturday"], ["20", "maximum products open at one tasting"], ["48 hrs", "posted notice required before a tasting"]],
                "note": "Sources: Meta ad standards; TABC package store permit course",
                "alt": "Key compliance numbers for liquor and wine store marketing in Houston: age limits, store hours and tasting rules",
                "caption": "Sundays, Thanksgiving, Christmas and New Year’s Day are closed by law.",
            },
            "loyalty": {
                "type": "steps",
                "title": "Setting up a TABC-friendly loyalty program",
                "sub": "Under 16 TAC §45.102",
                "steps": [["Sign-up", "Collect name, email, phone and date of birth; confirm 21+."], ["Earn", "Points on purchases made directly at your store."], ["Redeem", "Points or member pricing applied at checkout, not printed coupons."], ["Fund", "Your store pays for every reward; no supplier reimbursement."], ["Talk", "Weekly email with staff picks and member prices."]],
                "alt": "Steps to set up a TABC-compliant loyalty program for liquor and wine stores in Houston and The Woodlands",
                "caption": "Have your point-of-sale vendor confirm the setup before launch.",
            },
            "tasting": {
                "type": "checklist",
                "title": "Package store tasting rules",
                "sub": "Code §22.18, as summarized by TABC",
                "items": ["During regular business hours only", "Written notice posted 48 hours ahead", "No more than 20 products at one time", "Max 1/2 oz spirits, 1 oz wine or malt per sample", "No more than two open containers per product", "No charge for samples; none leave the store", "No samples to minors or intoxicated people", "Ads only on site, by mail, email or website"],
                "alt": "Checklist of TABC tasting rules for package stores in Houston and The Woodlands",
                "caption": f"From {SRC['pscourse']}. Confirm details with TABC before your first event.",
            },
            "map": {
                "type": "map",
                "title": "Liquor store trade areas are small",
                "sub": "Most customers shop near home or on the commute",
                "highlight": ["The Woodlands", "Spring", "Katy", "Pearland", "Kingwood", "Sugar Land", "Heights"],
                "alt": "Map of Houston-area liquor and wine store trade areas including The Woodlands, Katy, Pearland and Kingwood",
                "caption": "Target the ZIP codes your loyalty members actually live in.",
            },
            "budget": {
                "type": "bars",
                "title": "Sample monthly budget split for one store",
                "sub": "Starting point for a single Houston package store",
                "items": [["Google search ads", 45, "45%"], ["Meta ads (21+)", 30, "30%"], ["Email and SMS platform", 15, "15%"], ["Photography and creative", 10, "10%"]],
                "highlight": [0],
                "note": "Illustrative example",
                "alt": "Bar chart of a sample marketing budget split for a liquor or wine store in Houston and The Woodlands",
                "caption": "Shift more to search in November and December, when “near me” searches spike.",
            },
            "funnel": {
                "type": "funnel",
                "title": "What to track for a package store",
                "stages": [["Search or ad view", "21+ only"], ["Profile or site visit", "Hours, map"], ["Directions or call", "Intent"], ["Store visit", "Ask at register"], ["Email or loyalty signup", "Repeat"]],
                "note": "Illustrative example",
                "alt": "Funnel of marketing metrics for liquor and wine stores in Houston, from search to loyalty signup",
                "caption": "The loyalty signup is the step that pays for all the others.",
            },
        },
    },
]
