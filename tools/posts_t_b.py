"""Refresh batch, module b: three existing local SEO posts rewritten in depth, each with its own search intent.

1. local-seo-contractors-houston: trade-by-trade playbook for service-area contractors (HVAC, plumbing, roofing,
   electrical). Intent: "local seo for contractors houston", "contractor seo".
2. local-seo-checklist-the-woodlands: tiered, time-boxed checklist for storefront and office businesses in The
   Woodlands. Intent: "local seo checklist".
3. get-found-near-me-google: explainer of how "near me" results work and how to show up. Intent: "how to show up in
   near me searches".

Research: Whitespark 2026 Local Search Ranking Factors (47 experts; primary category #1, proximity #2, keywords in
GBP title #3, address in city of search #4, open at time of search #5, address showing #7; dedicated service page #1
organic; citations 3 of top 5 AI visibility factors); BrightLocal Local Consumer Review Survey 2026 (1,002 US adults;
74% last three months, 31% 4.5+ only, 68% 4+ only, 80% reply-to-all, 50% generic replies, 45% use AI tools for local
recommendations, 82% read AI review summaries, 71% use Google for reviews); Google Business Profile help on service
areas (20 areas, about 2 hours driving, no radius), guidelines (no location/service info in names, SABs hide address,
virtual offices and P.O. boxes ineligible, one profile per business), local ranking (relevance, distance, prominence;
no paid ranking), special hours; Google Search help on how location is estimated; Google Local Services Ads screening
page (licenses, background checks, urgent categories, 3-4 weeks); 16 TAC 75.71 (TDLR ACR license number on vehicles,
ads, proposals and invoices); 22 TAC 367.10 (TSBPE RMP license number on vehicles, documents and ads); TSBPE news on
the 89th Legislature (agency continues); House committee analysis of HB 3344 (Texas does not currently license
reroofing contractors); CoStar on Houston metro growth (126,720, 2024-2025); Texas Tribune on Hurricane Beryl (2.26
million CenterPoint outages); PPC Land on Google's April 2026 staff-quota review rule; Search Engine Roundtable on
Maps Q&A removal and the Ask button (Dec 2025); Search Engine Land on GBP chat ending July 31, 2024; The Woodlands
Township area demographics (124,800 in 2025, 36 million sq ft non-residential).
Left out (unverified): final status of HB 3344, exact TDLR electrician advertising rule, any national "near me"
search-growth statistics (the widely quoted ones are from 2015-2017).
"""

A = lambda url, name: f'<a href="{url}" target="_blank" rel="noopener">{name}</a>'  # noqa: E731

SRC = {
    "ws": A("https://whitespark.ca/local-search-ranking-factors/", "Whitespark’s 2026 Local Search Ranking Factors"),
    "bl": A("https://www.brightlocal.com/research/local-consumer-review-survey/", "BrightLocal’s 2026 Local Consumer Review Survey"),
    "costar": A("https://www.costar.com/article/216091039/houston-leads-the-nation-in-population-growth-for-2025", "Census Bureau estimates reported by CoStar"),
    "g_sab": A("https://support.google.com/business/answer/9157481?hl=en", "Google’s service area help page"),
    "g_guide": A("https://support.google.com/business/answer/3038177?hl=en", "Google’s guidelines for representing your business"),
    "g_rank": A("https://support.google.com/business/answer/7091", "Google’s own explanation of local ranking"),
    "g_loc": A("https://support.google.com/websearch/answer/179386?hl=en", "Google’s help page on search location"),
    "g_hours": A("https://support.google.com/business/answer/6303076?hl=en", "special hours"),
    "lsa": A("https://support.google.com/localservices/answer/12174778?hl=en", "Google’s Local Services Ads screening page"),
    "tac75": A("https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-75-71", "16 TAC §75.71"),
    "tac367": A("https://www.law.cornell.edu/regulations/texas/22-Tex-Admin-Code-SS-367-10", "22 TAC §367.10"),
    "tsbpe": A("https://tsbpe.texas.gov/?p=8729", "the board’s own summary of the 2025 session"),
    "hb3344": A("https://capitol.texas.gov/tlodocs/89R/analysis/html/HB03344H.htm", "the House committee analysis of HB 3344"),
    "tdlr": A("https://www.tdlr.texas.gov/LicenseSearch/", "TDLR’s license search"),
    "beryl": A("https://www.texastribune.org/2024/07/08/hurricane-beryl-texas-damage-updates-rain/", "the Texas Tribune"),
    "ppcl": A("https://ppc.land/google-tightens-maps-review-policy-staff-names-and-quotas-now-banned/", "PPC Land"),
    "redress": A("https://support.google.com/business/contact/business_redressal_form", "Business Redressal Complaint Form"),
    "township": A("https://www.thewoodlandstownship-tx.gov/Community/Business-Resources/Area-Demographics", "The Woodlands Township’s area demographics"),
    "qa": A("https://www.seroundtable.com/google-maps-qa-feature-ask-40594.html", "Search Engine Roundtable"),
    "chat": A("https://searchengineland.com/google-business-profile-chat-and-call-history-going-away-442666", "Search Engine Land"),
    "apple": A("https://businessconnect.apple.com/", "Apple Business Connect"),
    "bing": A("https://www.bingplaces.com/", "Bing Places"),
}

L = lambda href, text: f'<a href="{href}">{text}</a>'  # noqa: E731
CONTR = "/blog/local-seo-contractors-houston/"
CHECK = "/blog/local-seo-checklist-the-woodlands/"
NEAR = "/blog/get-found-near-me-google/"

POSTS = [
    # ------------------------------------------------------------------ post 1: contractors
    {
        "slug": "local-seo-contractors-houston",
        "date": "2026-10-08",
        "modified": "2026-11-28",
        "title": "Local SEO for Contractors in Houston: HVAC, Plumbing, Roofing and Electrical",
        "seo_title": "Local SEO for Houston Contractors: HVAC, Roofing & More",
        "desc": "Local SEO for Houston contractors: service-area settings, categories and pages by trade, Texas license numbers, storm seasons, reviews and spam listings.",
        "category": "SEO & AI search",
        "icons": ["Google Business Profile", "Google", "Search Console"],
        "art": "b2",
        "hero": "tools",
        "hero_alt": "Illustration of contractor tools for local SEO for HVAC, plumbing, roofing and electrical contractors in Houston and The Woodlands",
        "related": ["rank-in-google-map-pack-houston", "hvac-marketing-houston-the-woodlands", "local-services-ads-vs-google-ads-home-services"],
        "sections": [
            (None, f"""<p>Most Houston contractors lose at local SEO inside their own Google Business Profile, well before a competitor outworks them.</p>
<p>The primary category says “General contractor” when the money is in AC replacement. The service area is one ZIP code. The website has a single “Services” page with eleven bullet points. Nobody has asked for a review since spring, and the TDLR number is painted on the truck but appears nowhere online.</p>
<p><b>The short answer:</b> local SEO for a Houston contractor comes down to the right primary category on a verified Google Business Profile, a service area set by city instead of a radius, a separate page for each service you sell, a steady flow of recent reviews, your Texas license number on every page, and call tracking that shows which of it books jobs.</p>
<p>This is the trade-by-trade version, written for HVAC, plumbing, roofing and electrical companies that drive to the customer anywhere from Katy and Sugar Land up through The Woodlands and Conroe. If you want the general mechanics of the map, our {L('/blog/rank-in-google-map-pack-houston/', 'map pack guide')} covers them. Storefront and office businesses should use the {L(CHECK, 'local SEO checklist for The Woodlands')} instead, and the {L(NEAR, '“near me” explainer')} covers why you appear on one street and vanish on the next.</p>
<p>The market keeps growing under you. Greater Houston added 126,720 residents between 2024 and 2025, more than any other U.S. metro, per {SRC['costar']}. Every one of those households comes with an AC unit, a water heater and a roof that will need somebody eventually.</p>"""),

            ("Why contractors start local SEO with a handicap", f"""<p>Google says local results are decided by relevance, distance and prominence, and that there’s no way to pay for a better local ranking, per {SRC['g_rank']}. That sounds even-handed until you look at what local SEO practitioners think moves the map.</p>
<p>{SRC['ws']} surveyed 47 local search experts. Their top Maps factors: primary category first, proximity of the address to the searcher second, keywords in the business name third, a physical address in the city being searched fourth, and the business being open at the time of search fifth. Seventh was “address is showing,” meaning the profile isn’t a hidden-address service-area business.</p>
<!--fig:factors-->
<p>Look at the fourth and seventh items. Two of the top ten reward having a visible storefront in the searcher’s city. Google’s own guidelines tell service-area businesses to hide their address if customers don’t come to them, per {SRC['g_guide']}. So a plumber who runs the business out of a home office in Spring is, by design, giving up ground that a showroom on FM 1960 gets for free.</p>
<p>You win it back on the factors you fully control: the category, real hours, reviews, and a website that proves what you do and where. Number five deserves a second look. If someone in your shop truly answers at 9 p.m., set those hours. If nobody does, don’t list 24 hours. A 2 a.m. call that rings out turns into a one-star review before breakfast.</p>"""),

            ("How far from the shop can a Houston contractor rank?", f"""<p>Further than you can rank in the map pack, and not as far as you’d like.</p>
<p>The rules first. A service area can include up to 20 cities or ZIP codes, the overall area shouldn’t stretch past about two hours of driving from where the business is based, and you can’t set it as a radius around the shop, per {SRC['g_sab']}. Those settings tell Google where you’ll go. They don’t make you rank everywhere inside them, because distance still runs from the location Google verified, hidden or not. That’s the consensus among local SEO people, and it matches every Houston contractor account we’ve looked at.</p>
<!--fig:rings-->
<p>Picture a plumbing company based near Research Forest in The Woodlands. Here’s how we’d expect its reach to break down:</p>
<div class="bp-tbl"><table>
<thead><tr><th>Ring</th><th>Typical towns</th><th>What wins there</th></tr></thead>
<tbody>
<tr><td>Inside 10 miles</td><td>The Woodlands, Shenandoah, Oak Ridge North, north Spring, south Conroe</td><td>The map pack. Category, reviews, hours and photos do most of the work.</td></tr>
<tr><td>10 to 20 miles</td><td>Tomball, Magnolia, Kingwood, Humble, central Conroe</td><td>Organic results on service and city pages, plus reviews from real jobs in those towns. Map visibility comes and goes.</td></tr>
<tr><td>20 miles and up</td><td>Katy, Cypress, inner-loop Houston, Sugar Land, Pearland</td><td>Mostly paid: Local Services Ads and Google Ads. Organic city pages help if you genuinely work there.</td></tr>
</tbody></table></div>
<p>Two shortcuts get contractors suspended. Virtual offices aren’t eligible unless they’re staffed during business hours, and P.O. boxes or mailboxes don’t count as locations either, per {SRC['g_guide']}. If you actually open a staffed second shop in Katy with signage, it gets its own profile. A UPS Store box on Westheimer doesn’t. Our {L('/blog/google-business-profile-suspended-reinstatement/', 'suspension recovery guide')} shows how painful the cleanup gets.</p>"""),

            ("Trade by trade: categories, pages and the season that pays", f"""<p>Each trade fights a slightly different map. The table below is where we’d start for a single-location contractor. Type into the category box and pick what Google actually offers, because the list changes and close-sounding names aren’t interchangeable.</p>
<div class="bp-tbl"><table>
<thead><tr><th>Trade</th><th>Primary category</th><th>Secondary, only if true</th><th>First pages to build</th><th>When Houston searches peak</th></tr></thead>
<tbody>
<tr><td>HVAC</td><td>HVAC contractor or Air conditioning contractor</td><td>Air conditioning repair service, Heating contractor, Air duct cleaning service</td><td>AC repair, AC replacement, maintenance plans, heat pumps, ductwork</td><td>Late spring through September; the first 95-degree week is the spike</td></tr>
<tr><td>Plumbing</td><td>Plumber</td><td>Drainage service, Septic system service (for Montgomery County acreage)</td><td>Water heaters, slab leaks, drain cleaning, repiping, frozen pipes</td><td>Hard freezes in winter; slab leaks in dry summers when clay soil shifts</td></tr>
<tr><td>Roofing</td><td>Roofing contractor</td><td>Gutter-related categories, if you do the work</td><td>Roof replacement, repair, storm and hail damage, insurance claims, metal roofs</td><td>Spring hail and the June 1 to November 30 hurricane season</td></tr>
<tr><td>Electrical</td><td>Electrician</td><td>Generator-related categories, if you install them</td><td>Panel upgrades, standby generators, EV chargers, surge protection, lighting</td><td>Right after big outages, and every spring before storm season</td></tr>
</tbody></table></div>
<p>Pick the primary category for the work you want more of. An HVAC company that makes its margin on system replacements but lists “Heating contractor” first will spend July wondering why the map ignores it.</p>
<p>Secondary categories widen what you can show for. They don’t replace pages. A roofer with “Roofing contractor” and nothing on the website about hail damage will lose “hail damage roof repair Kingwood” to someone who wrote that page. For keyword ideas by trade, our {L('/blog/plumbing-seo-keywords-houston/', 'plumbing SEO keyword list')} shows the clustering method, and it carries over to the other trades. The trade-specific marketing posts go wider than SEO: {L('/blog/hvac-marketing-houston-the-woodlands/', 'HVAC')}, {L('/blog/how-to-get-more-plumbing-service-calls-houston/', 'plumbing')}, {L('/blog/roofing-marketing-houston-storm-season/', 'roofing')} and {L('/blog/electrician-marketing-houston-the-woodlands/', 'electrical')}.</p>"""),

            ("Do you need your Texas license number on your website?", f"""<p>For HVAC and plumbing, the state rules point that way, and it helps your SEO anyway.</p>
<p><b>HVAC.</b> TDLR’s air conditioning and refrigeration rules require the affiliated licensee’s number on advertising meant to solicit business, on both sides of work vehicles in letters at least two inches high, and on all proposals and invoices, per {SRC['tac75']}. There are narrow exemptions, such as nationally placed TV spots and signs at your permanent location. Websites aren’t named, but a page built to get service calls reads a lot like advertising.</p>
<p><b>Plumbing.</b> The Texas State Board of Plumbing Examiners is still its own agency after the 2025 legislative session, per {SRC['tsbpe']}. Its rule requires the responsible master plumber’s license number on ads “regardless of the type of media used,” plus vehicle lettering and the board’s consumer notice on estimates, invoices and receipts, per {SRC['tac367']}.</p>
<p><b>Electrical.</b> Electrical contractors are licensed through TDLR as well. Check the current electrician rules on TDLR’s site before you print anything new.</p>
<p><b>Roofing.</b> Texas doesn’t require a state license for reroofing contractors, as {SRC['hb3344']} put it in 2025 while proposing one. Don’t claim to be “licensed” in ads unless you mean a specific city registration or manufacturer certification, and name it.</p>
<p>The SEO angle: homeowners here have been burned by storm chasers, and a license number they can check on {SRC['tdlr']} is a trust signal that costs nothing. Put it in the footer of every page, in the profile description, and on the service pages next to the warranty. Local Services Ads also check business and owner state licenses during screening, so having one clean, consistent license record saves you a round of back-and-forth later.</p>"""),

            ("What a contractor service page needs to rank in Houston", f"""<p>A dedicated page for each service came out as the number one local organic factor in {SRC['ws']}, with city and neighborhood relevance of the content right behind it. In plain English: “AC replacement in Spring and The Woodlands” should be its own page, and it should read like you’ve actually replaced units in Spring.</p>
<!--fig:page-->
<p>Most contractor pages we review get the first and last parts right and skip the middle. The H1 and the phone button are fine. What’s missing is proof: job photos with the neighborhood named, a price range or at least what drives the price, the license number, and two or three reviews that mention this specific service.</p>
<p>A price range scares some owners. We’d still publish one. “Most AC replacements we install in Montgomery County land between [your price] and [your price], depending on tonnage, ductwork and efficiency” filters out tire-kickers and makes the page more useful than the five competitors who say “call for a quote.”</p>
<p>City pages are the next layer, and they’re easy to do badly. Build one for a town only when you have jobs, photos and reviews from there. Twelve copies of the same page with the city name swapped won’t help, as our {L('/blog/power-of-local-landing-pages/', 'local landing pages guide')} explains in detail. If your rankings dropped after a redesign, that’s usually a page-structure problem, covered in {L('/blog/website-redesign-without-losing-seo-rankings/', 'redesigning without losing rankings')}.</p>"""),

            ("Freeze, storm and heat: a Houston contractor’s SEO calendar", f"""<p>Houston demand runs on weather, and a page that goes live the morning after the storm is a day late. Google needs time to find and trust it.</p>
<!--fig:season-->
<p>A few dates worth planning around. Hurricane season runs June 1 to November 30. When Hurricane Beryl hit on July 8, 2024, CenterPoint’s outage count reached 2.26 million, per {SRC['beryl']}, and generator and electrical searches followed for weeks. Winter Storm Uri in February 2021 taught every Houston plumber what a frozen-pipe week looks like. Spring hail sends roofers into Cypress, Katy and The Woodlands with door hangers within hours.</p>
<p>What we’d do with that:</p>
<ul>
<li>Publish or refresh the seasonal page six to eight weeks before the season: AC replacement in March, storm damage and generators in April, frozen pipes in October.</li>
<li>Set {SRC['g_hours']} on your profile when a storm changes your schedule, so Google doesn’t send callers to a closed office.</li>
<li>Post job photos from storm work on the profile as they happen. They show the neighborhoods you’re actually working.</li>
<li>Have a short “after the storm” page ready with what you do, how insurance claims work for your trade, and how fast you can come out. Then switch it on.</li>
</ul>
<p>Our {L('/blog/hurricane-season-marketing-playbook-houston-the-woodlands/', 'hurricane season playbook')} covers the ad and messaging side of storm weeks.</p>"""),

            ("Reviews from the truck, without breaking Google’s rules", f"""<p>Reviews are where contractors have the most room to pull ahead of the shop next door, because most of their competitors still ask once a quarter, if that.</p>
<p>The numbers from {SRC['bl']}: 74% of consumers only consider reviews written in the past three months, 68% will only use a business rated 4 stars or higher (31% want 4.5 or better), and 50% are put off by templated, generic replies. A roofer with 300 reviews, the newest from 2024, looks closed to that first group.</p>
<p>The habit that works for crews:</p>
<ol>
<li>The tech finishes, shows the homeowner the work, and says one sentence: “We live on reviews. I’m going to text you the link, and an honest one helps us a lot.”</li>
<li>The office sends the same link to every customer within an hour, by text. Not just the happy ones. Selective asking is against Google’s rules.</li>
<li>The owner or office manager replies to every review within a few days and names the job and the area in the reply, in their own words.</li>
</ol>
<p>One rule change worth knowing. In April 2026 Google added language against telling staff to collect a set number of reviews or reviews with specific content, which may include asking customers to name a particular tech, per {SRC['ppcl']}. So retire the “most reviews mentioning your name wins a gift card” contest. Ask everyone; don’t script what they write. Our {L('/blog/complete-guide-google-reviews/', 'complete guide to Google reviews')} has reply templates, and if reviews are vanishing, read {L('/blog/why-are-my-google-reviews-disappearing/', 'why Google reviews disappear')}.</p>"""),

            ("Fake listings and lead-gen profiles in the Houston map", f"""<p>Search “AC repair” around Spring or Cypress and you’ll often see a profile called something like “Best AC Repair Houston 24/7” with a stock photo and a few dozen five-star reviews. That listing is probably a lead seller that forwards calls to whoever pays, and it’s probably ranking because of the keywords stuffed in its name. Keywords in the business name came third in Whitespark’s survey. That’s exactly why spammers do it.</p>
<!--fig:spam-->
<p>Google’s guidelines say a business name can’t include location or service information, there should be one profile per business, and lead generation agents aren’t eligible as individual practitioners, per {SRC['g_guide']}. Enforcement is uneven, but it exists.</p>
<p>What to do about it: start with “Suggest an edit” on the listing (for an obviously stuffed name, suggest the real name). If that doesn’t stick, file Google’s {SRC['redress']} with screenshots and evidence like state license lookups or a street-view photo of the empty address. Keep your own name clean while you do it. A contractor who adds “Houston AC Repair” to their name to fight spam is one suggested edit away from a suspension of their own.</p>"""),

            ("Do contractors need Local Services Ads if SEO is working?", f"""<p>Usually yes, for the outer ring. SEO wins the map near your shop and the organic results on your service and city pages. Local Services Ads sit above both and reach the 20-mile-plus towns where your map visibility fades.</p>
<p>Screening takes real paperwork. Per {SRC['lsa']}, Google checks business and owner state licenses, runs background checks, and treats HVAC, plumbing and electrical as urgent categories with extra screening of service professionals. Plan on about three to four weeks after you submit documents.</p>
<p>The two channels feed each other. Your LSA ranking leans on the same reviews your profile collects, and a strong profile makes the LSA lead more likely to book. We compare them head to head in {L('/blog/local-services-ads-vs-google-ads-home-services/', 'Local Services Ads vs. Google Ads')}, explain the badges in {L('/blog/google-guaranteed-vs-google-verified/', 'Google Guaranteed vs. Google Verified')}, and look at lead marketplaces in {L('/blog/angi-vs-thumbtack-leads-worth-it-contractors/', 'Angi vs. Thumbtack')}.</p>"""),

            ("How long does local SEO take for a Houston contractor?", f"""<p>Profile fixes like the category, hours and photos can move map visibility within a few weeks. New service pages usually take two to four months to settle into rankings, longer in crowded categories like roofing and HVAC inside the Beltway. Reviews compound slowly; a crew that asks every customer will see the difference in a quarter. Our {L('/blog/how-long-does-seo-take-houston-the-woodlands/', 'timeline post')} breaks this down further, and {L('/blog/seo-cost-houston-the-woodlands/', 'what SEO costs in Houston')} covers budgets.</p>
<!--fig:plan-->
<p>None of it counts unless you can see which calls came from where. Most contractor leads are phone calls, so put a tracking number on the profile (as the primary number, with your main line kept as an additional number), another on the website, and separate ones on ads. Then match calls to booked jobs in your field software every month. Our {L('/blog/call-tracking-which-ads-make-phone-ring/', 'call tracking guide')} walks through the setup.</p>
<p>If you’d rather have a team run this for your trade and service area, <a href="/contact/">get in touch</a>. Tell us where your trucks go and which jobs you want more of, and a senior strategist will build the plan around that.</p>"""),
        ],
        "faq": [
            ("Should a plumber in Houston show their address on Google?",
             "Only if customers come to that address and it has permanent signage and staff during business hours. Google's guidelines tell service-area businesses to hide the address and list the cities or ZIP codes they serve instead, up to 20 of them. Home offices, virtual offices and P.O. boxes shouldn't be shown. Hiding the address doesn't remove you from the map, but your rankings will still be strongest near the location Google verified."),
            ("Can I rank in Katy if my HVAC company is in The Woodlands?",
             "In the map pack, rarely, because distance from your verified location is one of the strongest local factors and Katy is roughly 40 miles away. You can still reach Katy homeowners through organic rankings on a genuine Katy service page backed by real jobs and reviews there, and through Local Services Ads and Google Ads targeted to that area. If Katy becomes a big market, a staffed second location is the honest fix."),
            ("Do I need to put my TDLR license number on my website?",
             "For air conditioning and refrigeration contractors, TDLR rules require the license number on advertising that solicits business, on work vehicles and on proposals and invoices. Websites aren't named specifically, but a page meant to get service calls is hard to call anything other than advertising. Putting the number in your site footer and on service pages is the safe choice, and homeowners can verify it on TDLR's license search."),
            ("How many Google reviews does a roofing company need to rank in Houston?",
             "There's no fixed number. Look at the three roofers who show in the map near your shop and aim to match their count while beating their recency. BrightLocal's 2026 survey found 74% of consumers only consider reviews from the last three months, so twenty fresh reviews often do more than two hundred old ones. Ask every customer after the job, reply to every review, and never offer anything in exchange."),
            ("Is local SEO worth it for a small HVAC or plumbing company?",
             "Usually, because map and organic clicks don't cost per click and emergency searchers call one of the first few businesses they see. The return depends on fixing the basics first: the right primary category, honest hours, one page per service, a steady review habit and call tracking. If your phones aren't answered after hours, fix that before spending on SEO or ads, since missed calls waste both."),
        ],
        "figures": {
            "factors": {
                "type": "stats",
                "title": "Where contractors win and lose in the map",
                "stats": [["#1", "primary category, fully in your control"], ["#2", "distance from the searcher"], ["#5", "open at the time of the search"], ["#7", "address showing, which hidden-address contractors give up"]],
                "note": "Source: Whitespark 2026 Local Search Ranking Factors (expert survey)",
                "alt": "Local search ranking factors that matter for Houston and The Woodlands contractors, from the Whitespark 2026 survey",
                "caption": f"Rankings from {SRC['ws']}. Contractors make up the address factors with category, hours and reviews.",
            },
            "rings": {
                "type": "map",
                "title": "A Woodlands-based plumber’s realistic reach",
                "sub": "Map pack close in, service pages in the middle ring, paid ads further out",
                "highlight": ["Shenandoah", "Spring", "Conroe", "Tomball", "Magnolia", "Kingwood", "Humble", "Katy", "Sugar Land", "Pearland"],
                "note": "Illustrative example",
                "alt": "Map of Houston and The Woodlands showing how far a contractor can rank in Google Maps from a Woodlands location",
                "caption": "Your mileage will vary by trade and by how crowded the category is near you.",
            },
            "page": {
                "type": "steps",
                "title": "Anatomy of a contractor service page that ranks",
                "sub": "Top to bottom, for one service in one area",
                "steps": [["Specific H1", "“AC replacement in Spring and The Woodlands,” not “Our services.”"], ["Price guidance", "A range, or the three things that move the price."], ["Local proof", "Job photos with the neighborhood named, recent reviews for this service."], ["License and warranty", "TDLR or TSBPE number, warranty terms, insurance."], ["Real FAQs", "Repair vs. replace, timing, financing, what to do tonight."], ["One clear action", "Tap-to-call and a short booking form on every screen."]],
                "alt": "Steps showing what a Houston contractor service page needs to rank in local search for HVAC, plumbing or roofing",
                "caption": "Most pages we review have the first and last steps and skip the proof in the middle.",
            },
            "season": {
                "type": "columns",
                "title": "When Houston HVAC repair searches tend to rise",
                "sub": "Relative demand by month for a typical north Houston HVAC company",
                "labels": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
                "values": [30, 32, 38, 52, 74, 92, 100, 98, 78, 48, 34, 36],
                "highlight": [5, 6, 7],
                "y_label": "Relative demand",
                "note": "Illustrative example, not Google Trends data. Check your own call log and Search Console.",
                "alt": "Column chart of seasonal HVAC repair search demand in Houston and The Woodlands by month, peaking in summer",
                "caption": "Publish the summer pages in March. Google needs weeks to find and trust them.",
            },
            "spam": {
                "type": "compare",
                "title": "Spam listings vs. a clean contractor profile",
                "left": {"title": "What lead-gen listings do", "items": ["Stuff “Houston AC Repair 24/7” into the name", "Use a virtual office or P.O. box", "Run several profiles for one phone line", "Post stock photos and no license", "Forward calls to whoever pays"]},
                "right": {"title": "What you do instead", "items": ["Keep your real, registered business name", "Hide the address and set real service areas", "One profile per actual location", "Post job photos and your license number", "Report spam with evidence, then keep working"]},
                "alt": "Comparison of spam lead generation listings and a clean contractor Google Business Profile in Houston",
                "caption": f"Report persistent spam through Google’s {SRC['redress']}.",
            },
            "plan": {
                "type": "checklist",
                "title": "First 90 days for a Houston contractor",
                "sub": "Roughly in order",
                "items": ["Set the primary category to the work you want most", "Replace any radius with real cities or ZIP codes", "Set hours you actually answer, plus special hours", "Add the license number to profile and site footer", "Build one page per core service with local proof", "Start the review text after every job", "Reply to every review in your own words", "Add call tracking and match calls to booked jobs", "Publish next season’s page six weeks early", "Report stuffed-name spam near your shop"],
                "alt": "Checklist of the first 90 days of local SEO for an HVAC, plumbing or roofing contractor in Houston and The Woodlands",
                "caption": "The first four items take an afternoon. The rest is habit.",
            },
        },
    },

    # ------------------------------------------------------------------ post 2: checklist
    {
        "slug": "local-seo-checklist-the-woodlands",
        "date": "2025-05-29",
        "modified": "2026-11-28",
        "title": "The Local SEO Checklist for The Woodlands Businesses (Updated for 2027)",
        "seo_title": "Local SEO Checklist for The Woodlands Businesses",
        "desc": "A prioritized local SEO checklist for The Woodlands and Houston businesses: what to fix today, this week, this month, every week and every quarter.",
        "category": "SEO & AI search",
        "icons": ["Google Business Profile", "Search Console", "Google Analytics"],
        "art": "b4",
        "hero": "search",
        "hero_alt": "Illustration of a search bar for a local SEO checklist for businesses in The Woodlands and Houston",
        "related": ["google-business-profile-number-one-asset", "the-woodlands-spring-conroe-address-local-seo", "local-seo-contractors-houston"],
        "sections": [
            (None, f"""<p>124,800 people, by The Woodlands Township’s 2025 estimate, plus 36 million square feet of offices, shops and medical space, per {SRC['township']}. A lot of the businesses in that space are fighting over the same few searches: “dentist The Woodlands,” “med spa near Market Street,” “CPA near me.”</p>
<p><b>The short answer:</b> a local SEO checklist for a Woodlands business, in priority order, is to verify and fully complete your Google Business Profile, pick one address format and use it everywhere, build a page for each service you sell, ask every customer for a review and reply to all of them, clean up your main listings, and check the numbers once a month.</p>
<p>This page is the working list. Every item has a rough time and a “done when” line, so you know when to stop fiddling and move on. It’s written for storefront and office businesses, like a med spa in Hughes Landing, an insurance agency off Research Forest or a dentist in Alden Bridge. If your trucks go to the customer, use our {L(CONTR, 'local SEO guide for Houston contractors')} instead. If you want to understand why you rank at your front door and disappear in Creekside Park, read the {L(NEAR, '“near me” explainer')}.</p>
<p>We’ve also pulled out the items that older checklists (including the first version of this one) still recommend and that Google has since retired.</p>"""),

            ("What should be on a local SEO checklist in 2026?", f"""<p>Five tiers, each with a different rhythm. Do the first one today. Do the last one four times a year.</p>
<!--fig:tiers-->
<div class="bp-tbl"><table>
<thead><tr><th>Tier</th><th>Item</th><th>Rough time</th><th>Done when</th></tr></thead>
<tbody>
<tr><td>Today</td><td>Verify the profile and fix category, hours, phone and website link</td><td>45 to 60 min</td><td>Every field on the profile is filled in and true</td></tr>
<tr><td>Today</td><td>Decide your one address format</td><td>10 min</td><td>It’s written down and shared with whoever updates listings</td></tr>
<tr><td>This week</td><td>Match name, address and phone on the website, Apple, Bing, Yelp and Facebook</td><td>2 to 3 hours</td><td>The main listings agree character for character</td></tr>
<tr><td>This week</td><td>Set up the review request and reply habit</td><td>1 hour</td><td>Every customer gets the link the same day</td></tr>
<tr><td>This week</td><td>Verify Google Search Console</td><td>20 min</td><td>You can see the searches your site shows for</td></tr>
<tr><td>This month</td><td>One page per core service, with The Woodlands in the title and content</td><td>2 to 4 hours per page</td><td>Each service you want more of has its own URL</td></tr>
<tr><td>This month</td><td>Real photos and two or three local links</td><td>Half a day</td><td>Profile has current interior, exterior and team photos</td></tr>
<tr><td>Every week</td><td>Reviews, one photo or post, profile check</td><td>20 min</td><td>No review older than a week without a reply</td></tr>
<tr><td>Every quarter</td><td>Competitor, duplicate, citation and page review</td><td>2 hours</td><td>The quarterly list at the bottom is ticked</td></tr>
</tbody></table></div>"""),

            ("Today: the one-hour Google Business Profile pass", f"""<p>Search your exact business name on Google while signed in to the account that manages the profile. The editing controls appear right on the results page. Click “Edit profile” and go field by field.</p>
<!--fig:today-->
<p>A few that matter more than they look.</p>
<p><b>Primary category.</b> It came first among Maps factors in {SRC['ws']}. Choose the most specific one that describes your main business: “Cosmetic dentist” rather than “Dentist” only if that’s truly most of your revenue, “Medical spa” rather than “Day spa” if you do injectables. You can add secondary categories for the rest.</p>
<p><b>Hours.</b> Being open at the time of the search ranked fifth in the same survey. Accurate regular hours plus {SRC['g_hours']} for holidays matter here, and so does the separate “temporarily closed” setting for a week or more, like a renovation. Woodlands businesses lose a surprising amount of traffic on the Fourth of July week and around hurricane closures because their profile still says “Open.”</p>
<p><b>Description and services.</b> These used to be filler. Now they’re raw material. Google removed the public Q&A section from Maps and replaced it with an AI-powered Ask button that answers questions from your business information and reviews, per {SRC['qa']}. If your services list says nothing about Saturday appointments or the parking garage, the AI has nothing to work with.</p>
<p>Two old-checklist items you can skip. Profile chat ended completely on July 31, 2024, per {SRC['chat']}, so if a template tells you to “turn on messaging,” put a text-enabled number or booking link on the profile instead. And don’t add “The Woodlands” to your business name unless it’s on your sign and your paperwork. Google’s rules prohibit location and service information in the name, per {SRC['g_guide']}.</p>"""),

            ("Which address should a Woodlands business use on Google?", f"""<p>The Woodlands isn’t a city. It’s a township, and depending on your ZIP code, the Postal Service may list Spring, Conroe or Magnolia as the default city name for your address. That’s why the same dental office can show up as three different towns across Google, Yelp and its own footer.</p>
<!--fig:zips-->
<p>The fix is boring and it works: pick one format that USPS accepts for your ZIP, use it on the profile, the website footer and every listing, and stop changing it. Our {L('/blog/the-woodlands-spring-conroe-address-local-seo/', 'address guide for The Woodlands, Spring and Conroe')} has the ZIP-by-ZIP table and the reasoning, so we won’t repeat it here.</p>
<p>If you’re moving suites or buildings, read {L('/blog/change-business-address-google-without-suspension/', 'how to change your address without a suspension')} before you touch the profile. Address edits are one of the most common triggers for re-verification.</p>"""),

            ("This week: listings, the website basics and the review habit", f"""<p>Three jobs for the week. None needs a developer.</p>
<p><b>Listings.</b> You don’t need 300 directories. You need the handful that people and machines actually read to agree with each other: your website, Google, {SRC['apple']} (Apple Maps is the default on every iPhone), {SRC['bing']}, Yelp, Facebook, your BBB page if you have one, and your chamber listing. Citations matter more than they did a couple of years ago, because AI tools lean on them. Whitespark’s 2026 report found three of the top five factors for visibility in AI search were citation factors.</p>
<!--fig:retired-->
<p><b>Website basics.</b> Your name, address and phone in the footer, matching the profile exactly. A title tag on the home page that says what you do and “The Woodlands.” Google Search Console verified, so you can see which searches you appear for. A site that loads fast on a phone in a parking lot; our {L('/blog/how-fast-should-your-website-load/', 'page speed post')} has the targets. If the site isn’t showing up at all, start with {L('/blog/why-isnt-my-website-showing-up-on-google/', 'why your website isn’t showing up on Google')}.</p>
<p><b>The review habit.</b> Recency now matters as much as volume. Per {SRC['bl']}:</p>
<!--fig:reviews-->
<p>So set it up once and let it run. Text the review link to every customer the same day, from your scheduling or point-of-sale system if it can, and reply to every review within a few days in your own words. Don’t offer anything in exchange, and don’t ask only the happy ones. Our {L('/blog/complete-guide-google-reviews/', 'complete guide to Google reviews')} has the scripts and reply templates.</p>"""),

            ("This month: service pages, photos and a few local links", f"""<p><b>Service pages.</b> A dedicated page for each service was the top local organic factor in {SRC['ws']}. If you’re a med spa and Botox, fillers and laser hair removal all live on one “Treatments” page, you’re asking one URL to rank for three different searches. Give each its own page with The Woodlands in the title and H1, real photos, prices or price guidance, and a few reviews that mention that service.</p>
<p>Pages for nearby towns come after that, and only where you have real customers. A Woodlands practice with a steady stream of patients from Spring, Conroe and Magnolia can justify a page for each, as long as each one says something specific about that town. Our {L('/blog/power-of-local-landing-pages/', 'local landing pages guide')} covers when to build them and how to keep them from looking copied.</p>
<p><b>Photos.</b> Upload current exterior shots (what a first-time visitor will see pulling in), the entrance, the interior, the team and the work itself. Retire the stock photos and the 2019 storefront.</p>
<p><b>Local links.</b> A few real ones beat dozens of directory links. A chamber membership listing, a sponsor page from a youth league, a mention in Community Impact or a local podcast. Start with our posts on {L('/blog/chambers-networking-groups-the-woodlands-houston/', 'chambers and networking groups')}, {L('/blog/local-sponsorships-youth-sports-the-woodlands-houston/', 'youth sports sponsorships')} and {L('/blog/get-press-coverage-houston-the-woodlands/', 'getting local press')}.</p>"""),

            ("How often should you update your Google Business Profile?", f"""<p>Weekly, for about 20 minutes. Daily posting is a myth that refuses to die (we take it apart in {L('/blog/local-seo-myths-houston-the-woodlands/', 'local SEO myths')}). What matters is that nothing goes stale.</p>
<!--fig:weekly-->
<p>Put it on a calendar for the same time every week. Monday morning works for most offices. Reply to anything new, confirm the review texts actually went out, add one photo or a short post if you have something real (a new service, a holiday schedule, a team member), and scan the profile for changes. Anyone can suggest edits to a public listing, and Google sometimes applies them without asking you. A wrong phone number from a “helpful” stranger can sit there for weeks if nobody looks.</p>
<p>The {L('/blog/google-business-profile-number-one-asset/', 'Google Business Profile guide')} has the full field-by-field setup and a longer weekly routine if you want to go deeper.</p>"""),

            ("How do you know the checklist is working?", f"""<p>Check three places on the first business day of each month and write the numbers down in the same spreadsheet.</p>
<ul>
<li><b>Profile performance.</b> In the profile’s Performance view: calls, website clicks, direction requests and the searches that found you. Watch the trend over three months, not the bounce from one month to the next.</li>
<li><b>Search Console.</b> Filter queries for “woodlands,” “spring” and your service words. You want impressions and clicks rising on the pages you built this month.</li>
<li><b>Calls and bookings.</b> A tracking number on the profile (as the primary number, with your main line kept as an additional number) shows calls the profile drove. Then count how many became appointments. Our guides to {L('/blog/call-tracking-which-ads-make-phone-ring/', 'call tracking')} and {L('/blog/track-form-submissions-phone-calls-ga4-google-ads/', 'tracking forms and calls in GA4')} cover setup.</li>
</ul>
<p>Don’t judge rankings by searching from your own desk. Google uses your location and history, so you’ll always look better from your parking lot than you do from Panther Creek or Sterling Ridge. A geo-grid rank tracker that checks a grid of points around your office is the honest view.</p>"""),

            ("Every quarter: the deeper checks", f"""<p>Four times a year, block two hours for the list below. It catches the slow problems the weekly routine misses.</p>
<!--fig:quarterly-->
<p>Duplicate profiles deserve a careful look. A business that moved from Panther Creek to Hughes Landing, changed its name after a partner left, or had a previous marketing company create a “new” listing often has two or three profiles splitting its reviews and confusing Google. Search your phone number and your old names on Google Maps. If you find a duplicate you can access, ask Google to merge or remove it through the profile support options rather than deleting it yourself, since a deleted profile takes its reviews with it.</p>
<p>The competitor check is the one people skip. Search your main service from three spots around The Woodlands and note who’s in the map, their primary category, review count and newest review date. If a competitor with half your reviews keeps outranking you, the difference is usually the category, the distance or the website page behind their listing.</p>"""),

            ("How long does the checklist take to show results in The Woodlands?", f"""<p>Category and hours fixes can change your map visibility within a few weeks. New service pages usually take two to four months to rank. Reviews take a quarter to add up. Our {L('/blog/how-long-does-seo-take-houston-the-woodlands/', 'SEO timeline post')} explains why, and {L('/blog/seo-cost-houston-the-woodlands/', 'what SEO costs in Houston and The Woodlands')} covers what to budget if you hand the work off.</p>
<p>Most of this list costs time, not money. If you don’t have the time, or you’ve done it all and still sit fourth in the map, <a href="/contact/">get in touch</a>. Tell us about your business and what you want more of, and a senior strategist will build a plan for it.</p>"""),
        ],
        "faq": [
            ("How do I do local SEO for my business in The Woodlands myself?",
             "Start with your Google Business Profile: verify it, choose the most specific primary category, set accurate hours and fill in the services and description. Use one address format everywhere, build a website page for each main service with The Woodlands in the title, and text a review link to every customer the same day. Then spend about 20 minutes a week replying to reviews and checking the profile, and review the numbers monthly."),
            ("Should my Google listing say Spring or The Woodlands?",
             "Use whichever city name the Postal Service accepts for your ZIP code, and then use exactly that format everywhere: the profile, your website footer and every directory listing. Many Woodlands ZIP codes accept The Woodlands as well as Spring or Conroe. Consistency matters more than which accepted name you choose, and Google will still show you for searches about The Woodlands if your content and location fit."),
            ("How often should I post on Google Business Profile?",
             "Once a week is plenty for most local businesses, and only when you have something real to share, such as a new service, holiday hours, an event or fresh photos of your work. Daily posting doesn't move rankings in our experience. Spend more of that time replying to reviews and checking that nobody has changed your hours, phone number or category through a suggested edit."),
            ("Do directory listings still matter for local SEO in 2026?",
             "A small set still matters, and arguably more than a few years ago, because AI tools and voice assistants read them. Make sure your website, Google, Apple Business Connect, Bing Places, Yelp, Facebook and your chamber or BBB listing all show the same name, address and phone. Paying to blast your business into hundreds of minor directories isn't worth it."),
            ("What is the most important local SEO factor for a small business in The Woodlands?",
             "Your Google Business Profile's primary category, followed by your distance from the searcher, which you can't change. Local SEO experts ranked the primary category first in Whitespark's 2026 survey. After that come accurate hours, review quantity and quality, and a dedicated website page for each service. Most Woodlands businesses we look at can improve their visibility just by fixing the category and the hours."),
        ],
        "figures": {
            "tiers": {
                "type": "steps",
                "title": "The checklist in five tiers",
                "sub": "Different rhythms for different jobs",
                "steps": [["Today", "One-hour profile pass and your address decision."], ["This week", "Matching listings, website basics, the review habit."], ["This month", "Service pages, current photos, a few local links."], ["Every week", "Twenty minutes: reviews, one update, a profile check."], ["Every quarter", "Competitors, duplicates, listings and pages."]],
                "alt": "Five tiers of a local SEO checklist for businesses in The Woodlands and Houston, from today to every quarter",
                "caption": "Front-load the setup. After the first month it’s mostly a weekly habit.",
            },
            "today": {
                "type": "checklist",
                "title": "The one-hour profile pass",
                "sub": "Google Business Profile, field by field",
                "items": ["Profile verified and you’re an owner, not just a manager", "Most specific primary category", "Secondary categories for real services only", "Regular hours plus holiday special hours", "Main phone answered by a person", "Website link to the right page", "Services filled in with short descriptions", "Description that names what you do and where", "Opening date, attributes and accessibility set", "Business name exactly as on your sign"],
                "alt": "Checklist for a one-hour Google Business Profile setup for a business in The Woodlands, Texas",
                "caption": "If someone else set up your profile years ago, make sure the owner login is yours.",
            },
            "zips": {
                "type": "map",
                "title": "One community, several mailing city names",
                "sub": "Woodlands addresses can carry Spring, Conroe or Magnolia as the USPS city",
                "highlight": ["Shenandoah", "Spring", "Conroe", "Magnolia"],
                "alt": "Map of The Woodlands with Spring, Conroe, Magnolia and Shenandoah, the city names used in Woodlands business addresses",
                "caption": f"Details by ZIP code are in {L('/blog/the-woodlands-spring-conroe-address-local-seo/', 'our address guide')}.",
            },
            "retired": {
                "type": "compare",
                "title": "Old checklist items vs. what to do now",
                "left": {"title": "Retired or not worth it", "items": ["Answer Q&A on your profile", "Turn on profile chat", "Post on your profile every day", "Buy hundreds of directory listings", "Add the city to your business name"]},
                "right": {"title": "Do this instead", "items": ["Fill services and description for the Ask button", "List a text-enabled number or booking link", "Post weekly when there’s real news", "Match the eight or so listings people use", "Use your real name; put the city in your content"]},
                "alt": "Comparison of outdated and current local SEO checklist items for businesses in The Woodlands and Houston",
                "caption": f"Q&A left Maps in late 2025, per {SRC['qa']}; profile chat ended in July 2024.",
            },
            "reviews": {
                "type": "stats",
                "title": "What local shoppers expect from reviews",
                "stats": [["74%", "only consider reviews from the last three months"], ["68%", "only use businesses rated 4 stars or higher"], ["80%", "more likely to pick a business that replies to all reviews"], ["45%", "use ChatGPT or other AI tools for local recommendations"]],
                "note": "Source: BrightLocal Local Consumer Review Survey 2026, 1,002 US adults",
                "alt": "Review statistics for local businesses in The Woodlands and Houston from BrightLocal’s 2026 consumer survey",
                "caption": f"From {SRC['bl']}.",
            },
            "weekly": {
                "type": "bars",
                "title": "The 20-minute weekly routine",
                "sub": "Minutes per task for a typical single-location office",
                "items": [["Reply to new reviews", 6, "6 min"], ["Confirm review texts went out", 3, "3 min"], ["One photo or short post", 5, "5 min"], ["Scan profile for suggested edits", 3, "3 min"], ["Glance at calls and clicks", 3, "3 min"]],
                "highlight": [0],
                "note": "Illustrative example",
                "alt": "Bar chart of a 20-minute weekly Google Business Profile routine for a business in The Woodlands",
                "caption": "Replies take the longest, and they’re the part customers actually read.",
            },
            "quarterly": {
                "type": "checklist",
                "title": "The quarterly deep check",
                "sub": "Two hours, four times a year",
                "items": ["Search your main service from three spots in The Woodlands", "Compare competitors’ categories and review dates", "Look for duplicate or old profiles of your business", "Check the main listings still match", "Refresh photos and the services list", "Update prices and offers on service pages", "Test the site on a phone, including the call button", "Read Search Console for pages losing clicks"],
                "alt": "Quarterly local SEO checklist for businesses in The Woodlands and Houston, Texas",
                "caption": "Old duplicate listings from a previous owner or address are more common than you’d think.",
            },
        },
    },

    # ------------------------------------------------------------------ post 3: near me
    {
        "slug": "get-found-near-me-google",
        "date": "2025-12-25",
        "modified": "2026-11-28",
        "title": "How to Get Found in “Near Me” Searches on Google in Houston and The Woodlands",
        "seo_title": "How to Show Up in \"Near Me\" Searches on Google",
        "desc": "How Google’s “near me” results work, why you show up on one Houston street and not the next, and what actually gets a local business found nearby.",
        "category": "SEO & AI search",
        "icons": ["Google", "Google Business Profile", "Google Ads"],
        "art": "b6",
        "hero": "pins",
        "hero_alt": "Illustration of map pins for showing up in near me searches on Google in Houston and The Woodlands",
        "related": ["rank-in-google-map-pack-houston", "local-seo-myths-houston-the-woodlands", "local-seo-checklist-the-woodlands"],
        "sections": [
            (None, f"""<p>You don’t need the words “near me” anywhere on your website. Google adds the location itself, from the phone in the searcher’s hand.</p>
<p>That one fact clears up most of the bad advice on this topic, and it explains the thing that drives owners crazy: you show up for “coffee near me” at your own counter on Market Street, and your friend in Spring swears you don’t exist.</p>
<p><b>The short answer:</b> to show up in “near me” searches on Google, you need a verified Google Business Profile with the right primary category and accurate hours, a real location close to where people are searching, more recent reviews than the competitors around you, and a website that confirms what you do and where. Google reads the searcher’s location. It doesn’t need the phrase.</p>
<p>This post explains how those results get picked, why they change every few miles in Houston, and what you can and can’t do about it. For the full map ranking playbook, see our {L('/blog/rank-in-google-map-pack-houston/', 'map pack guide')}. For a to-do list, use the {L(CHECK, 'local SEO checklist for The Woodlands')}, and if you’re a contractor who drives to customers, read {L(CONTR, 'local SEO for Houston contractors')}.</p>"""),

            ("What does Google do when someone searches “near me”?", f"""<p>In the second or so after someone types “urgent care near me,” Google does roughly this:</p>
<!--fig:how-->
<p>The location part surprises people. Per {SRC['g_loc']}, Google estimates where you are from your device’s precise location (if you’ve allowed it), from home and work addresses saved in your account when you’re likely at one of them, from areas you’ve searched before, and from your IP address, which is only roughly tied to geography. On a phone with location on, it’s usually accurate to the block.</p>
<p>Then the ranking. Google says local results come from relevance, distance and prominence, and “there’s no way to request or pay for a better local ranking,” per {SRC['g_rank']}. Ads sit above the map, but they’re labeled and they don’t change the free results underneath.</p>
<p>So a “near me” search is a normal local search with a very precise location attached. Everything that helps you in the map pack helps you here. Distance just counts for more.</p>
<p>One aside for iPhone-heavy areas like The Woodlands: plenty of “near me” questions never touch Google. Ask Siri for a coffee shop nearby and the answer usually comes from Apple Maps, which runs on its own listings. Claiming your business on {SRC['apple']} takes about fifteen minutes and covers that half of the parking lot.</p>"""),

            ("Why do I show up near me at my office but not across town?", f"""<p>Because distance is measured from the person searching, and in most categories it’s one of the heaviest weights. Proximity to the searcher ranked second among Maps factors in {SRC['ws']}, behind only the primary category.</p>
<!--fig:spots-->
<p>Picture a pediatric dentist near Hughes Landing. Searched from the office, it’s first. From Panther Creek, maybe second. From Spring near the Grand Parkway, there are four other pediatric dentists closer, so it drops to sixth. From Conroe, it’s gone. Nothing about the practice changed. Only the phone moved.</p>
<!--fig:grid-->
<p>How fast you fade depends on the category. In a crowded one (dentists, nail salons, coffee) the radius shrinks to a mile or two in dense parts of Houston. In a thin category, say a piano tuner, a business can show “near me” 15 miles out because there’s nobody closer. The I-45 corridor is a good example of both: dense around The Woodlands Mall and Shenandoah, sparse once you head north of Conroe.</p>
<p>That’s also why checking your ranking from your own desk lies to you, which gets its own section below.</p>"""),

            ("How do I check where I show up in near me searches?", f"""<p>Not by searching from your phone at work. Google knows where you are and often what you’ve searched before, and it knows you’ve visited your own website two hundred times. You’ll look great. Your customers in Sterling Ridge may see something else entirely.</p>
<p>Three checks that don’t fool you:</p>
<ol>
<li><b>A geo-grid rank tracker.</b> These tools run the same search from a grid of points around your location and color each point by where you rank. For a storefront in a dense part of Houston, a 7 by 7 grid with half-mile spacing shows the real radius. For a service-area business, widen the spacing to one or two miles. Run it for your two or three most valuable searches, not twenty.</li>
<li><b>Your profile’s Performance view.</b> It lists the search terms people used to find your profile each month. You’ll rarely see “near me” there in volume, which is the point: most of those searches are logged as the category words (“dentist,” “urgent care”).</li>
<li><b>Ask a customer.</b> Literally. Have a regular in Spring or Kingwood search your category on their phone and send you a screenshot. It’s unscientific and it’s often the most convincing data an owner sees.</li>
</ol>
<p>Run the grid every quarter and save the images. The shape of the colored area tells you more than any single ranking number. A circle that’s growing means the reviews and pages are working. A circle that stays tight while a competitor a mile away covers the whole map usually points to a category or review gap you can close.</p>"""),

            ("“Near me,” “open now,” “best”: how the words change the results", f"""<p>People rarely type just “near me.” The extra words shift what Google weighs. This is how it plays out in the accounts we watch, along with the part you control.</p>
<div class="bp-tbl"><table>
<thead><tr><th>Search</th><th>What tends to matter most</th><th>What you control</th></tr></thead>
<tbody>
<tr><td>“dentist near me”</td><td>Distance, then category and reviews</td><td>Primary category, review count and recency</td></tr>
<tr><td>“pharmacy open now”</td><td>Being open this minute</td><td>Accurate hours and holiday special hours. Open at the time of search ranked fifth in Whitespark’s survey.</td></tr>
<tr><td>“best tacos near me”</td><td>Ratings and what reviews say</td><td>A steady flow of reviews; replies that sound human</td></tr>
<tr><td>“emergency vet near me”, “24 hour plumber”</td><td>Hours, category and the review text</td><td>Only claim 24 hours if someone answers</td></tr>
<tr><td>“cheap oil change near me”</td><td>Price signals in reviews and on your site</td><td>Published prices or ranges on your services and site</td></tr>
<tr><td>“kids haircut The Woodlands”</td><td>A physical address in the named place, plus relevant content</td><td>A real address there and a page about that service</td></tr>
</tbody></table></div>
<p>The last row matters more than it looks. When someone names a place instead of saying “near me,” Google gives weight to businesses actually in that place. A physical address in the city of the search ranked fourth in the same survey. A Woodlands business with a Spring mailing address may want to read our {L('/blog/the-woodlands-spring-conroe-address-local-seo/', 'address guide')}.</p>
<p>The star-rating row is the one owners underrate. Per {SRC['bl']}, 68% of consumers will only use a business rated 4 stars or higher, and 31% want at least 4.5. On a “best” search, a 4.2 can be invisible in practice even when it ranks.</p>"""),

            ("How do I show up in near me searches without a storefront?", f"""<p>Service-area businesses play the same game with one hand tied. Google tells them to hide their address if customers don’t visit, and to list up to 20 cities or ZIP codes they serve within about two hours of driving, with no radius allowed, per {SRC['g_sab']}.</p>
<p>Hiding the address doesn’t move you. Distance still runs from the location you verified, which is why a mobile groomer based in Tomball shows “near me” in Tomball and Cypress and rarely in Pearland. The service area list tells Google where you’re willing to go. It doesn’t stretch your map visibility.</p>
<p>What fills the gap:</p>
<ul>
<li>Organic rankings on genuine town pages for places you actually serve, with photos and reviews from jobs there.</li>
<li>Local Services Ads, where your category is eligible, which show above the map for searches in your service area.</li>
<li>Google Ads with location set to “Presence: people in or regularly in your included locations,” so “near me” searchers in your service towns see you and tourists don’t.</li>
</ul>
<p>Our {L(CONTR, 'contractor local SEO guide')} lays out the 10, 20 and 30-mile rings in more detail.</p>"""),

            ("What doesn’t work for near me searches", f"""<p>Because “near me” is such a valuable search, it attracts a lot of tactics that range from useless to suspension-worthy.</p>
<!--fig:myths-->
<p>The business-name trick deserves a specific warning. Some Houston listings have names like “Plumber Near Me Houston.” Keywords in the business name do help rankings, which is why people try it. They’re also against Google’s rules, which say a name can’t include location or service information, per {SRC['g_guide']}. Anyone can suggest an edit back to your real name, and a pattern of it can get the profile suspended. The same page rules out virtual offices that aren’t staffed and P.O. boxes, the two usual ways people fake being “near” a richer ZIP code.</p>
<p>“Near me” landing pages are the website version. A page titled “Best Dentist Near Me” doesn’t help, because Google already knows where the searcher is. A page titled “Pediatric dentist in The Woodlands” with real content does. We go through more of these in {L('/blog/local-seo-myths-houston-the-woodlands/', 'local SEO myths')}, and fake reviews get their own post on {L('/blog/fake-reviews-rule-local-businesses/', 'the FTC’s fake reviews rule')}.</p>"""),

            ("Make the near me click count", f"""<p>Ranking is half of it. Someone searching “near me” is usually on a phone, often in a car, and they’ll pick whoever makes the next step easiest.</p>
<!--fig:path-->
<p>Where we see near-me traffic leak:</p>
<ul>
<li>The phone isn’t answered. Calls from the profile ring through to voicemail at lunch, which is exactly when a lot of “near me” searches happen. Our post on {L('/blog/speed-to-lead-response-time-follow-up-crm/', 'speed to lead')} is about this problem.</li>
<li>The map pin is in the wrong spot. In shopping centers and medical buildings around Research Forest and Woodforest, the pin sometimes lands on the wrong side of the building or the wrong driveway. Proper pin placement made the top ten in Whitespark’s survey, and customers notice it before Google does.</li>
<li>The website link goes to a slow home page. Point it at the page for your main service or location, and keep it fast on mobile; our {L('/blog/mobile-first-design-houston-service-businesses/', 'mobile-first design post')} has the checklist.</li>
<li>Hours are wrong on a holiday. The searcher drives over, finds a locked door, and leaves a review about it.</li>
</ul>"""),

            ("Near me in ChatGPT, Gemini and AI Overviews", f"""<p>“Near me” is moving into AI tools too. Per {SRC['bl']}, 45% of consumers now use ChatGPT or other generative AI tools for local recommendations, up from 6% a year earlier, and 82% read AI-generated review summaries.</p>
<!--fig:ai-->
<p>These tools work from the same raw material: your profile, your reviews, your website, and the listings that describe you elsewhere. Whitespark’s 2026 report found three of the top five factors for AI search visibility were citation factors, meaning consistent listings on sites like Apple, Bing, Yelp and industry directories. On Google’s own side, the old Q&A section has been replaced by an AI Ask button on Maps that answers from your business information and reviews, per {SRC['qa']}.</p>
<p>So the work is the same work, done thoroughly. Fill in every service, keep listings consistent, and earn reviews that mention what you do. Our guides to {L('/blog/show-up-in-chatgpt-ai-search-aeo/', 'showing up in ChatGPT and AI search')} and {L('/blog/ai-overviews-local-search-houston/', 'AI Overviews for local businesses')} go further.</p>"""),

            ("A 30-day near me plan for a Houston or Woodlands business", f"""<p>If you only have a month, do this in order:</p>
<!--fig:plan-->
<p>Then measure honestly. Look at calls, direction requests and website clicks in your profile’s Performance view each month, and run a geo-grid check every quarter so you can see your radius growing (or not). If it isn’t, the usual culprit is a category mismatch or a review gap with the businesses just a mile closer to the customer.</p>
<p>If you’d like help working out why you vanish two exits up I-45, <a href="/contact/">get in touch</a>. Tell us about your business and the areas you want to win, and a senior strategist will put together a plan.</p>"""),
        ],
        "faq": [
            ("Why doesn't my business show up when I search near me?",
             "Usually because another business with a better-matched category, more recent reviews or a shorter distance to you is ranking instead. Check that your Google Business Profile is verified, the primary category matches your main service, and your hours are accurate for right now. If you searched from a spot more than a few miles away, distance alone may push you down. A geo-grid rank check shows the full picture."),
            ("Should I put near me on my website or in my business name?",
             "No. Google adds the searcher's location automatically, so the phrase itself doesn't help. Putting it in your business name breaks Google's guidelines, which prohibit location and service information in names, and can get your profile suspended. On your website, name the actual places you serve, such as The Woodlands, Spring or Conroe, and write pages about specific services in those places instead."),
            ("How far does a near me search reach in Houston?",
             "It depends on how crowded your category is. For dentists, salons or coffee shops in dense parts of Houston, the map pack often covers only a mile or two around the searcher. For specialized businesses with few competitors, results can come from 15 miles or more away. Distance is measured from the searcher's phone, so the same search returns different businesses every few miles along I-45 or the Grand Parkway."),
            ("Does Google Ads help me show up in near me searches?",
             "Ads can appear above the map for near me searches, but they don't change your free map ranking, which Google says can't be bought. Search ads with location set to people in or regularly in your service area are a good way to reach near me searchers outside your natural map radius. Local Services Ads can also show for eligible categories. Most businesses do best running ads while building their profile."),
            ("How do I show up in near me searches in The Woodlands if my address says Spring?",
             "For near me searches the mailing city name barely matters, because Google measures distance from the searcher to your actual location. It matters more for searches that name The Woodlands. Use one USPS-accepted address format everywhere, mention The Woodlands and the specific village or landmark near you on your website, and collect reviews from local customers. Never change your address to a Woodlands location you don't occupy."),
        ],
        "figures": {
            "how": {
                "type": "steps",
                "title": "What happens after someone searches “near me”",
                "sub": "Simplified, in about a second",
                "steps": [["Find the searcher", "Device location, saved home or work, past searches or IP address."], ["Read the intent", "Match “urgent care” to the categories and services that fit."], ["Gather candidates", "Profiles relevant to the search within a reasonable distance."], ["Rank them", "Relevance, distance and prominence, including reviews."], ["Apply filters", "Open now, ratings or price if the searcher asked."], ["Show the page", "Ads, then the map pack, then websites."]],
                "alt": "Steps showing how Google picks results for a near me search in Houston and The Woodlands",
                "caption": f"Location sources are from {SRC['g_loc']}; ranking factors from {SRC['g_rank']}.",
            },
            "spots": {
                "type": "map",
                "title": "Same search, four phones, four results",
                "sub": "A pediatric dentist near Hughes Landing searched from different spots",
                "highlight": ["Shenandoah", "Spring", "Conroe", "Tomball"],
                "note": "Illustrative example",
                "alt": "Map of The Woodlands, Spring, Conroe and Tomball showing how near me results change with the searcher’s location",
                "caption": "First from the office, sixth from Spring, gone by Conroe. Nothing changed except where the phone was.",
            },
            "grid": {
                "type": "columns",
                "title": "How map visibility fades with distance",
                "sub": "Share of grid points where one business ranks in the top 3",
                "labels": ["0-1 mi", "1-3 mi", "3-5 mi", "5-10 mi", "10-15 mi", "15+ mi"],
                "values": [92, 71, 44, 19, 7, 2],
                "highlight": [0, 1],
                "y_label": "% of points in top 3",
                "note": "Illustrative example for a crowded category. Your curve depends on competition.",
                "alt": "Column chart of how a local business’s near me ranking in Houston drops with distance from the searcher",
                "caption": "Better reviews and a closer-matched category push the curve out, but distance still bends it down.",
            },
            "myths": {
                "type": "compare",
                "title": "Near me tactics: what fails vs. what works",
                "left": {"title": "Fails or gets you suspended", "items": ["“Near me” in the business name", "Pages titled “Best X Near Me”", "A virtual office in a better ZIP", "A radius service area", "Bought or gated reviews"]},
                "right": {"title": "Actually works", "items": ["Your real name and the right category", "Pages for real services in real places", "Your actual location, pinned correctly", "Up to 20 named cities or ZIP codes", "Asking every customer, replying to all"]},
                "alt": "Comparison of near me SEO tactics that fail and tactics that work for Houston and The Woodlands businesses",
                "caption": f"The rules on names, addresses and service areas are in {SRC['g_guide']}.",
            },
            "path": {
                "type": "funnel",
                "title": "Where near me traffic leaks",
                "stages": [["Shows in the map pack", "Ranking"], ["Profile tapped", "Rating, photos, hours"], ["Call or directions", "Tap targets, pin"], ["Answered or arrived", "Phone, correct hours"], ["Customer", "The visit itself"]],
                "note": "Illustrative example",
                "alt": "Funnel showing where near me search traffic is lost for local businesses in Houston and The Woodlands",
                "caption": "Most of the losses we see come after the ranking, at the phone and the front door.",
            },
            "ai": {
                "type": "stats",
                "title": "Near me is moving into AI tools",
                "stats": [["45%", "use ChatGPT or other AI tools for local recommendations"], ["6%", "did the same a year earlier"], ["82%", "read AI-generated review summaries"], ["71%", "still use Google for reviews"]],
                "note": "Source: BrightLocal Local Consumer Review Survey 2026",
                "alt": "Statistics on AI tools and near me local search for businesses in Houston and The Woodlands",
                "caption": f"From {SRC['bl']}.",
            },
            "plan": {
                "type": "checklist",
                "title": "30-day near me plan",
                "sub": "Do these in order",
                "items": ["Verify the profile and claim owner access", "Set the most specific primary category", "Fix hours, holiday hours and the map pin", "Fill every service and the description", "Point the website link at the right page", "Start texting the review link to every customer", "Reply to every review from the last year", "Match Apple, Bing, Yelp and Facebook listings", "Run a geo-grid check to set a baseline"],
                "alt": "Thirty-day checklist for showing up in near me Google searches in Houston and The Woodlands",
                "caption": "Repeat the geo-grid check in 90 days and compare.",
            },
        },
    },
]
