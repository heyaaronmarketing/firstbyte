"""Batch 22 (module v_b): three home-services niche posts for Houston and The Woodlands. A playbook for standby
generator installers, a numbers-led guide for septic companies in Montgomery County and north Houston, and a
myth-led guide for water softener and water treatment companies.

Research, generator post: Marketplace (Sept. 2024) on Generac's Texas in-home consultations running five times the
prior six-month average in July 2024, about 2.3 million customers losing power in Beryl, Generac's median customer
home value of about $450,000, and seven of 20 Beryl-related Harris County deaths tied to heat exposure; Texas Tribune
on Beryl (about 2.26 million CenterPoint outages at peak) and on the February 2021 storm (around 4 million homes and
businesses without power); ABC13 (Sept. 10, 2024) on CenterPoint's automatic transfer switch approval backlog
(about eight weeks average vs. up to one month stated); CenterPoint's "Installing a natural gas generator" page (dealer
pulls permits, plumber connects gas, paperwork goes to CenterPoint, meter upgrade carries a fee); Houston Permitting
Center notice on SB 1202 and SB 1252, effective Sept. 1, 2025 (third-party review; cities limited to inspecting
service connections for residential backup systems 50 kW or less); Texas Property Code 202.019 (HOAs cannot prohibit
standby generators of 7 kW or more; location rules cannot raise cost more than 10%; approval cannot be withheld when
standards are met); The Woodlands Township permitting process page (prior written RDRC approval for any improvement);
Community Impact (May 2025) on generator applications ranking in the DSC's top three; TDLR electricians compliance
guide (name and TECL license number on both sides of vehicles and on proposals; Master Electrician of record); Jon
Loomer's summary of Meta special ad categories (Financial Products and Services; 15-mile radius, no ZIP, age or gender
targeting); Google's Local Services Ads category list (Electricians listed, generators not).

Research, septic post: 30 TAC 285.7 via Cornell LII (initial two-year service policy, renewal 30 days before
expiration, homeowner maintenance after the initial period for single-family homes); TCEQ OSSF maintenance page
(reports every four months, six with electronic monitoring; pumping every three to five years for conventional
systems; local authorities may ban homeowner maintenance); TCEQ OSSF licensing page (Installer I/II, Maintenance
Provider, Maintenance Technician, Site Evaluator); Montgomery County Environmental Health "How to obtain a septic"
PDF ($285 plus $10 TCEQ fee for a new residential system; 0.75 acre without well, 1.5 acres with; no permits in the
regulatory floodway); HAR.com agent article on Montgomery County septic rules (SJRA within 2,075 feet of Lake Conroe,
transfer on sale, separate septic inspection); Harris County Office of the County Engineer wastewater FAQ
(unincorporated permits, pumping every two to three years); 22 TAC 535.233 (TREC optional systems, private sewage
disposal); Google's Local Services Ads category list ("Sewage system").

Research, water post: City of Houston 2025 Drinking Water Quality Report (Main System hardness 43.5 to 229 ppm,
average 135.5; Kingwood 124; 90.3% surface water; San Jacinto and Trinity rivers; 104 wells in the Evangeline and
Chicot aquifers); SJRA "Where does our water come from" (The Woodlands blends Lake Conroe surface water treated at a
30 MGD plant with groundwater from Evangeline and Jasper aquifer wells); TCEQ water treatment specialist licensing
page (Class I-III; plumbers exempt); FTC Aqua Finance case (May 2024, $43.6 million in relief over door-to-door
water treatment financing); FTC Cooling-Off Rule consumer page ($25 at home, third business day, two cancellation
forms); Tex. Bus. & Com. Code 17.46 (DTPA laundry list); NSF/ANSI 44 technical requirements. We could not verify a
single published hardness number for The Woodlands' MUDs, so the post tells installers to pull each MUD's own
report instead of quoting one.
"""

A = lambda url, name: f'<a href="{url}" target="_blank" rel="noopener">{name}</a>'  # noqa: E731

SRC = {
    # generator post
    "mkt": A("https://www.marketplace.org/story/2024/09/09/demand-for-generators-grows-amid-texas-outages-but-who-can-afford-them", "Marketplace"),
    "beryl": A("https://www.texastribune.org/2024/07/08/hurricane-beryl-texas-damage-updates-rain/", "the Texas Tribune"),
    "uri": A("https://www.texastribune.org/2021/02/16/texas-winter-storm-power-outage-ercot/", "the Texas Tribune’s February 2021 coverage"),
    "ats": A("https://abc13.com/post/centerpoint-blamed-after-several-houstonian-households-have-generator-install-delays-ahead-francine/15283375/", "ABC13"),
    "cnpgen": A("https://www.centerpointenergy.com/en-us/residential/services/natural-gas/natural-gas-appliances/natural-gas-generators/generator-101/installing-a-generator", "CenterPoint’s generator installation page"),
    "hpc": A("https://www.houstonpermittingcenter.org/news-events/notice-process-updates-residential-backup-power-systems", "the Houston Permitting Center"),
    "hoa": A("https://texas.public.law/statutes/tex._prop._code_section_202.019", "Texas Property Code Section 202.019"),
    "wdl": A("https://www.thewoodlandstownship-tx.gov/Departments/Covenant-Administration/Permitting-Process", "The Woodlands Township"),
    "ci": A("https://communityimpact.com/the-woodlands/government/aging-neighborhoods-severe-weather-drive-home-upgrades-in-the-woodlands/", "Community Impact"),
    "tdlr": A("https://www.tdlr.texas.gov/electricians/compliance-guide.htm", "TDLR’s electrician compliance guide"),
    "sac": A("https://www.jonloomer.com/special-ad-categories-meta-ads/", "Jon Loomer’s summary of Meta’s special ad categories"),
    "lsa": A("https://support.google.com/localservices/answer/6224841?hl=en", "Google’s Local Services Ads category list"),
    # septic post
    "tac": A("https://www.law.cornell.edu/regulations/texas/30-Tex-Admin-Code-SS-285-7", "30 TAC 285.7"),
    "tceqm": A("https://www.tceq.texas.gov/permitting/ossf/ossfmaintenance.html", "TCEQ’s OSSF maintenance page"),
    "tceql": A("https://www.tceq.texas.gov/licensing/licenses/ossflic", "TCEQ’s OSSF licensing page"),
    "mcpermit": A("https://cms1files.revize.com/montgomerycountytx/document_center/1%20Environmental%20Health/How%20to%20Obtain%20a%20Septic.pdf", "Montgomery County Environmental Health"),
    "har": A("https://www.har.com/web/ellenpool/blogs/150561", "a HAR.com explainer on Montgomery County septic rules"),
    "hcoce": A("https://oce.harriscountytx.gov/Divisions/Watershed-Protection/Wastewater/Wastewater-FAQ", "the Harris County Engineer’s wastewater FAQ"),
    "trec": A("https://www.law.cornell.edu/regulations/texas/22-Tex-Admin-Code-SS-535-233", "TREC’s optional systems standard (22 TAC 535.233)"),
    # water post
    "hpw": A("https://www.houstonpublicworks.org/sites/g/files/nwywnm456/files/doc/003_2025_houston_water_quality_report.pdf", "Houston’s 2025 Drinking Water Quality Report"),
    "sjra": A("https://www.sjra.net/?p=1298", "the San Jacinto River Authority"),
    "wts": A("https://www.tceq.texas.gov/licensing/licenses/wtslic", "TCEQ’s water treatment specialist page"),
    "aqua": A("https://www.ftc.gov/legal-library/browse/cases-proceedings/aqua-finance", "the FTC’s Aqua Finance case"),
    "cool": A("https://consumer.ftc.gov/articles/buyers-remorse-ftcs-cooling-rule-may-help", "the FTC’s Cooling-Off Rule"),
    "dtpa": A("https://texas.public.law/statutes/tex._bus._&_com._code_section_17.46", "Section 17.46 of the Texas DTPA"),
    "nsf": A("https://www.nsf.org/knowledge-library/nsf-ansi-44-technical-requirements", "NSF’s summary of NSF/ANSI 44"),
}

L = lambda href, text: f'<a href="{href}">{text}</a>'  # noqa: E731

POSTS = [
    # ------------------------------------------------------------------ post 1: standby generators (playbook)
    {
        "slug": "standby-generator-installer-marketing-houston",
        "title": "Standby Generator Marketing in Houston: Turn Outage Searches Into Installs",
        "seo_title": "Standby Generator Marketing in Houston & The Woodlands",
        "desc": "A playbook for Houston generator installers: outage-driven demand, HOA and permit rules, Google Ads keywords, financing ads and a seasonal calendar.",
        "category": "Local marketing",
        "icons": ["Google Ads", "Meta", "Google Business Profile"],
        "art": "b2",
        "hero": "bolt",
        "hero_alt": "Illustration of a lightning bolt for standby generator marketing in Houston and The Woodlands",
        "related": ["electrician-marketing-houston-the-woodlands", "hurricane-season-marketing-playbook-houston-the-woodlands", "solar-company-marketing-houston"],
        "sections": [
            (None, f"""<p>Five times. That’s how far Generac’s in-home standby generator consultations in Texas ran above their previous six-month average in July 2024, the month Hurricane Beryl knocked out power across Houston, per {SRC['mkt']}. The phones rang because the lights went out. Most installers did nothing to earn that month except exist.</p>
<p><b>The short answer:</b> standby generator installers in Houston and The Woodlands win by building demand before the outage, not after it. That means year-round search ads on high-intent terms, a Google Business Profile that proves licensing and local installs, financing presented honestly, and a landing page that explains permits, HOA approval and gas meter timing better than anyone else in town.</p>
<!--fig:demand-->
<p>This is the playbook we’d hand a generator dealer or electrical contractor who wants steadier installs and fewer feast-or-famine months. It covers who buys, the paperwork that slows every job (and why that paperwork belongs in your marketing), the ads we’d run, and a month-by-month calendar.</p>"""),

            ("Why Houston generator demand arrives in spikes", f"""<p>Houston doesn’t buy generators on a smooth curve. It buys them in waves after the grid fails, and the waves have been getting closer together.</p>
<p>In February 2021, around 4 million Texas homes and businesses were without power at the worst point of the winter storm, per {SRC['uri']}. In July 2024, Beryl took out about 2.26 million CenterPoint customers at its peak, per {SRC['beryl']}, in the middle of a Houston summer. Generac’s CEO told Marketplace that Houston residents reach the point of buying a generator faster than anywhere else he sees.</p>
<p>You can see it in The Woodlands, too. The Township’s Development Standards Committee chair told {SRC['ci']} in May 2025 that generator applications rank among the committee’s three most common, and that their use has grown with outages and severe weather.</p>
<!--fig:waves-->
<p>The marketing problem is obvious once you chart it. After a big outage, everybody advertises, cost per click jumps, and your install calendar fills for months whether your ads are good or not. Then demand fades, the budget gets cut, and you start from zero before the next storm. The companies that do best keep a steady baseline running all year so they own the reviews, the rankings and the remarketing lists when the next spike hits.</p>"""),

            ("Who is actually buying a standby generator in Houston?", f"""<p>Generac said the median home value among its customers is about $450,000, per {SRC['mkt']}. That lines up with where we’d expect demand in Greater Houston: established neighborhoods in The Woodlands, Kingwood, Memorial, Sugar Land, Cypress and Clear Lake, plus larger lots in Tomball, Magnolia and Spring. It’s not only the wealthy, though. Three groups show up again and again:</p>
<ul>
<li><b>Households with medical needs.</b> Oxygen concentrators, CPAP machines, refrigerated medication. Seven of the 20 Beryl-related deaths in Harris County were attributed to heat exposure from outages, all among people 50 or older, per Marketplace.</li>
<li><b>Adult children buying for parents.</b> The person searching often lives in Katy and the parent lives in Conroe. Your ads and landing page should speak to both.</li>
<li><b>People who work from home.</b> A week without power during Beryl meant a week without income for a lot of Houston freelancers and small business owners.</li>
</ul>
<!--fig:map-->
<p>Target by radius around the neighborhoods you can actually serve within your install crew’s drive time. A crew based off the Grand Parkway in Spring can reasonably cover The Woodlands, Tomball, Cypress and Kingwood. Stretching to Sugar Land and Pearland usually means longer site visits, slower installs and worse reviews.</p>"""),

            ("Permits, HOAs and the utility: put the paperwork in your marketing", f"""<p>The paperwork is the part homeowners fear most, and it’s where you can look better than every competitor. Explain it plainly on your site.</p>
<p><b>City permits.</b> Since Sept. 1, 2025, two state laws changed how Houston handles home backup power, per {SRC['hpc']}. SB 1252 limits cities from regulating the installation of residential backup systems rated 50 kW or less; Houston now inspects only the service connections, meaning the electrical service equipment and fuel gas piping. SB 1202 lets a qualified third party (a Master Electrician, a certified electrical inspector or a Texas PE) review or inspect installations at one- and two-family homes. Expect an electrical service permit and, for natural gas units, a gas permit.</p>
<p><b>The gas utility.</b> CenterPoint’s own page says the dealer pulls permits, a plumber connects the gas line, an electrician completes the generator and transfer switch, and after inspection the paperwork goes to CenterPoint, which handles the meter upgrade for a fee, per {SRC['cnpgen']}. After Beryl, ABC13 reported that CenterPoint’s automatic transfer switch approvals averaged about eight weeks against a stated wait of up to a month, per {SRC['ats']}. Never promise a power-on date you don’t control.</p>
<p><b>HOAs.</b> Texas Property Code Section 202.019 says a property owners association can’t prohibit a permanently installed standby generator of at least 7 kW. It can regulate location and screening, but a location rule can’t raise installation cost by more than 10%, and approval can’t be withheld when the plan meets the association’s lawful standards, per {SRC['hoa']}. In The Woodlands, any structure or improvement on a lot needs prior written approval from the Residential Design Review Committee, per {SRC['wdl']}.</p>
<!--fig:path-->
<div class="tbl bp-tbl"><table>
<thead><tr><th>Step</th><th>Who approves</th><th>What to say in your marketing</th></tr></thead>
<tbody>
<tr><td>HOA or covenant approval</td><td>HOA, or the Township’s RDRC in The Woodlands</td><td>“We prepare and submit the application with you.”</td></tr>
<tr><td>Electrical and gas permits</td><td>City, where it applies; third-party review allowed under SB 1202</td><td>“Permits included. We tell you which ones your address needs.”</td></tr>
<tr><td>Transfer switch and meter</td><td>CenterPoint</td><td>“Utility timing varies. We submit the day inspection passes.”</td></tr>
<tr><td>Final start-up</td><td>Your crew</td><td>“We test under load and walk you through it.”</td></tr>
</tbody></table></div>
<p>A page called “Generator permits and HOA approval in The Woodlands” will get read by exactly the people you want. It also gives your sales team something to send when a prospect asks why the job takes weeks.</p>"""),

            ("Licensing your ads need to show", f"""<p>Texas requires a licensed electrical contractor with a Master Electrician of record. TDLR’s compliance guide says contractors must put their name and license number (with the TECL prefix) on both sides of every vehicle and on all proposals, invoices and written contracts, per {SRC['tdlr']}. Gas piping needs a licensed plumber.</p>
<p>Put the TECL number in your website footer, on your Business Profile description and on your quote PDFs. Name the plumbing partner or license too. After every big storm, Houston gets a wave of out-of-town crews and side-job installers, and a buyer comparing three quotes will notice which company shows its licenses without being asked.</p>"""),

            ("Google Ads for generator installers: keywords, negatives and copy", f"""<p>Search is where the money is. People typing these terms already decided they want a standby unit:</p>
<ul>
<li>standby generator installation the woodlands</li>
<li>whole house generator houston</li>
<li>generac dealer near me (only if you’re an authorized dealer)</li>
<li>natural gas generator installer spring tx</li>
<li>home generator cost houston</li>
<li>generator maintenance near me (a smaller, steadier campaign)</li>
</ul>
<p>Add these as negatives on day one: portable, rental, rent, used, for sale by owner, harbor freight, inverter, camping, rv, jobs, salary, manual, how to install, diy. Portable-generator searches spike hardest during outages and will eat a budget in hours.</p>
<p>Sample responsive search ad lines:</p>
<ul>
<li>Headline: Whole-Home Generators, Installed</li>
<li>Headline: Permits and HOA Paperwork Handled</li>
<li>Headline: Licensed TECL [your number]</li>
<li>Description: Natural gas standby generators for Houston and The Woodlands homes. Site visit, permits, HOA application and start-up. Financing available to qualified buyers.</li>
</ul>
<p>Use call assets and a lead form, and track both. Our guide to {L('/blog/call-tracking-which-ads-make-phone-ring/', 'call tracking')} shows how to tie phone calls back to keywords, which matters because generator buyers call more than they fill out forms.</p>
<p>What about Local Services Ads? Generators aren’t a listed category, but Electricians are, per {SRC['lsa']}. An electrical contractor can run LSA under Electricians, though leads will include panel swaps and ceiling fans. We compared the two formats in {L('/blog/local-services-ads-vs-google-ads-home-services/', 'Local Services Ads vs. Google Ads')}.</p>
<!--fig:budget-->
<p>Budget: in accounts we’ve run for home services in Houston, a generator installer needs enough daily budget to get a handful of clicks on high-intent terms every day, all year. That usually lands in the low thousands per month for a single-crew company, rising after outages. Treat that as our experience, not a benchmark, and judge it by cost per sold install, not cost per lead.</p>"""),

            ("Financing ads and Meta’s special ad category", f"""<p>Standby generators are a big ticket, so financing sells. Be careful how you advertise it. Meta places ads promoting credit or long-term financing in its Financial Products and Services special ad category, per {SRC['sac']}. Ads in that category can’t target by ZIP code, can’t narrow age or gender, and must include at least a 15-mile radius around any location. Housing repairs fall under Meta’s Housing category with the same limits.</p>
<p>So keep two kinds of creative. Brand and education ads (a 30-second video of an install in Kingwood, a homeowner walk-through, “what happens in a Houston outage when your generator kicks in”) run normally. Ads with a monthly-payment hook go in the special category with broader targeting. If you mention a rate or payment, link to the full terms, and state who the lender is.</p>
<p>Meta is better at building the list than closing the sale. Retarget site visitors and video viewers, then let search and your sales team close. Our {L('/blog/facebook-instagram-ads-local-businesses/', 'Facebook and Instagram ads guide')} covers the setup.</p>"""),

            ("When should generator companies advertise in Houston?", f"""<p>All year, at different intensities. The calendar below is how we’d pace a Houston and The Woodlands generator budget. Hurricane season runs June 1 to Nov. 30, and freezes are the other risk window.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Months</th><th>What’s happening</th><th>What to run</th></tr></thead>
<tbody>
<tr><td>Jan.-Feb.</td><td>Freeze risk; Uri memories</td><td>Search at baseline; freeze-ready messaging; maintenance offers</td></tr>
<tr><td>March-April</td><td>Quiet before storm season</td><td>Push installs now: “beat the summer backlog”; HOA approvals take time</td></tr>
<tr><td>May</td><td>Pre-season planning</td><td>Increase search; launch video and retargeting; email past quotes</td></tr>
<tr><td>June-Oct.</td><td>Hurricane season, peak heat</td><td>Full search budget; storm-response plan ready (see below)</td></tr>
<tr><td>Nov.-Dec.</td><td>Season ends; holidays</td><td>Maintenance and annual service; nurture open quotes</td></tr>
</tbody></table></div>
<p>The spring push is the one most installers skip. Install capacity is open, HOA committees aren’t buried, and you can honestly tell a buyer they’ll be running before June. Our {L('/blog/hurricane-season-marketing-playbook-houston-the-woodlands/', 'hurricane season marketing playbook')} has the prep checklist for the storm months.</p>"""),

            ("What to do in the week after a major outage", f"""<p>The week after the next big outage will decide your year, so plan it now.</p>
<p>While customers are still dark, don’t run fear ads. People are hot, angry and charging phones in their cars. Post useful things: safe portable generator use, carbon monoxide warnings, how to check CenterPoint’s outage map. When power comes back, open an “install list” with honest timing, such as “site visits within two weeks, installs scheduled in order.” Raise search budgets gradually rather than in one jump, and watch search terms twice a day for portable and rental junk.</p>
<!--fig:mindset-->
<p>Then answer the phone. A missed call during a surge is a lost install, because the buyer is calling three companies. Our post on {L('/blog/speed-to-lead-response-time-follow-up-crm/', 'speed to lead')} covers how to cover the phones when volume triples.</p>"""),

            ("What to track, and your first 90 days", f"""<p>Track the full chain, not just leads. A generator sale takes a site visit, a quote and often a spouse’s approval, so the gap between a click and a signed contract can be weeks.</p>
<!--fig:funnel-->
<ul>
<li><b>Days 1-30:</b> Fix tracking (calls, forms, booked site visits), clean up your Business Profile with install photos by neighborhood, publish the permits and HOA page, launch search with tight negatives.</li>
<li><b>Days 31-60:</b> Add retargeting and one install video. Start asking every finished customer for a review that mentions their area. Cut keywords with no site visits.</li>
<li><b>Days 61-90:</b> Compare cost per site visit and close rate by campaign. Build the storm-response campaign and leave it paused. Email every open quote older than 30 days.</li>
</ul>
<p>Mistakes we see: bidding on “generator” alone, promising power-on dates that depend on CenterPoint, hiding the license number, and going dark from November to May. For broader trade advice, our {L('/blog/electrician-marketing-houston-the-woodlands/', 'electrician marketing guide')} and our {L('/services/search-marketing/', 'search marketing')} team are good next stops. If you want a senior strategist to build a plan around your crews and service area, <a href="/contact/">get in touch</a>.</p>"""),
        ],
        "faq": [
            ("How much should a generator company spend on Google Ads in Houston?",
             "There is no fixed number, but a single-crew installer usually needs enough budget for several high-intent clicks every day, all year, which in our experience lands in the low thousands per month. Budgets rise after outages when search volume jumps. Judge spending by cost per sold install, not cost per lead, because generator sales involve a site visit, a quote and often weeks of decision time."),
            ("Can my HOA stop me from installing a standby generator in Texas?",
             "No. Texas Property Code Section 202.019 says a property owners association cannot prohibit a permanently installed standby generator of at least 7 kilowatts. The association can regulate location, screening and testing times, and it can require approval first. But a location rule cannot raise installation cost by more than 10 percent, and approval cannot be withheld if the plan meets the association’s lawful standards."),
            ("Do you need a permit for a standby generator in Houston?",
             "Usually yes, but less than before. Since September 1, 2025, state law limits Houston to inspecting the service connections for residential backup systems of 50 kW or less, which means the electrical service equipment and the fuel gas piping. Expect an electrical service permit and a gas permit for natural gas units. A qualified third party can now review or inspect many residential installations."),
            ("When is the best time to advertise standby generators in Houston?",
             "Run a steady baseline all year and push hardest in March through May, before hurricane season starts June 1. Spring buyers can be installed before summer, HOA committees are less busy, and click costs are lower than after an outage. After a major outage, raise budgets gradually, block portable and rental searches, and be honest about install backlogs."),
            ("Can generator dealers use Google Local Services Ads?",
             "Generators are not a listed Local Services Ads category, but Electricians is. A licensed electrical contractor that installs generators can run Local Services Ads under that category and pay per lead. Expect some leads for other electrical work, like panels and lighting. Most generator installers pair it with regular Google Search campaigns built on generator-specific keywords and strong negatives."),
        ],
        "figures": {
            "demand": {
                "type": "stats",
                "title": "Houston outages drive generator demand",
                "stats": [["5x", "Generac’s Texas in-home consultations in July 2024 vs. prior six-month average"], ["2.26M", "CenterPoint outages at Beryl’s peak"], ["~4M", "Texas homes and businesses dark in the 2021 freeze"], ["Top 3", "Generator applications among The Woodlands DSC’s most common"]],
                "note": "Sources: Marketplace, Texas Tribune, Community Impact",
                "alt": "Statistics on standby generator demand in Houston and The Woodlands after Hurricane Beryl and Winter Storm Uri",
                "caption": "Each big outage resets how many Houston homeowners consider a standby generator.",
            },
            "waves": {
                "type": "columns",
                "title": "How generator leads tend to move through a Houston year",
                "sub": "Relative lead volume by month for an installer with no outage, then one in July",
                "labels": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
                "values": [30, 35, 32, 34, 40, 45, 100, 85, 60, 45, 30, 25],
                "highlight": [6, 7],
                "y_label": "Lead volume",
                "note": "Illustrative example",
                "alt": "Illustrative column chart of standby generator lead volume by month for a Houston and The Woodlands installer, spiking after a July outage",
                "caption": "The spike is free. The baseline you build in the quiet months is what you control.",
            },
            "map": {
                "type": "map",
                "title": "Where Houston generator buyers cluster",
                "sub": "Established neighborhoods and larger lots, within a crew’s drive time",
                "highlight": ["The Woodlands", "Kingwood", "Memorial", "Sugar Land", "Cypress", "Tomball", "Spring", "Clear Lake", "Magnolia"],
                "alt": "Map of Greater Houston showing standby generator demand areas from The Woodlands and Kingwood to Memorial, Sugar Land and Clear Lake",
                "caption": "Pick the areas your crews can reach quickly. Install speed shows up in your reviews.",
            },
            "path": {
                "type": "steps",
                "title": "From signed quote to power on",
                "sub": "The steps a Houston or The Woodlands buyer should see on your website",
                "steps": [["Site visit", "Pick the location, size the unit, check gas meter and panel."], ["HOA approval", "Submit to the HOA or The Woodlands RDRC with a site plan."], ["Permits", "Electrical service and gas permits where they apply."], ["Install", "Pad, gas line by a licensed plumber, transfer switch by the electrician."], ["Utility sign-off", "Paperwork to CenterPoint for transfer switch and meter upgrade."], ["Start-up", "Load test and owner walk-through."]],
                "alt": "Six-step process for standby generator installation in Houston and The Woodlands from site visit to start-up",
                "caption": f"Sources for the process: {SRC['cnpgen']} and {SRC['hpc']}.",
            },
            "budget": {
                "type": "bars",
                "title": "One way to split a generator ad budget",
                "sub": "Share of monthly spend for a single-crew installer outside storm season",
                "items": [["Google Search, high-intent terms", 55, "55%"], ["Meta video and retargeting", 15, "15%"], ["Local Services Ads (Electricians)", 15, "15%"], ["Maintenance-plan search campaign", 10, "10%"], ["Testing and new keywords", 5, "5%"]],
                "highlight": [0],
                "note": "Illustrative example",
                "alt": "Illustrative bar chart of a standby generator installer's ad budget split for Houston and The Woodlands",
                "caption": "Search does the selling. Everything else feeds it.",
            },
            "mindset": {
                "type": "compare",
                "title": "Two ways to handle the next outage",
                "left": {"title": "Storm-chaser mode", "items": ["Turns ads on the day power fails", "Bids on broad “generator” terms", "Promises install dates it can’t keep", "Misses calls during the surge", "Goes quiet by November"]},
                "right": {"title": "Year-round mode", "items": ["Baseline search and reviews all year", "Storm campaign built and paused", "Honest backlog and utility timing", "Phone coverage plan for surges", "Spring push before June 1"]},
                "alt": "Comparison of storm-chaser and year-round marketing for standby generator installers in Houston and The Woodlands",
                "caption": "The right column costs a little more in March and a lot less in July.",
            },
            "funnel": {
                "type": "funnel",
                "title": "Generator sales funnel to track",
                "stages": [["Calls and form leads", "100"], ["Qualified (own home, in area)", "70"], ["Site visits held", "45"], ["Quotes sent", "40"], ["Signed installs", "14"]],
                "note": "Illustrative example",
                "alt": "Illustrative sales funnel for a standby generator installer in Houston and The Woodlands from leads to signed installs",
                "caption": "If site visits are low, fix the phone. If signed installs are low, fix the quote.",
            },
        },
    },

    # ------------------------------------------------------------------ post 2: septic (cost / numbers-led)
    {
        "slug": "septic-service-marketing-montgomery-county",
        "title": "Septic Service Marketing in Montgomery County and North Houston",
        "seo_title": "Septic Service Marketing in Montgomery County, TX",
        "desc": "How septic companies in Montgomery County and north Houston win customers: TCEQ maintenance contract rules, county permits, rural search, LSA and realtors.",
        "category": "Local marketing",
        "icons": ["Google Ads", "Google Business Profile", "Nextdoor"],
        "art": "b3",
        "hero": "wrench",
        "hero_alt": "Illustration of a wrench for septic service marketing in Montgomery County and north Houston",
        "related": ["maintenance-plan-membership-marketing-home-services", "reaching-customers-conroe-montgomery", "home-inspector-marketing-houston-the-woodlands"],
        "sections": [
            (None, f"""<p>What is one aerobic septic customer in Montgomery County worth to you? More than the pump-out that brought them in, and most septic marketing gets this wrong.</p>
<p><b>The short answer:</b> septic companies in Montgomery County and north Houston grow fastest by marketing the maintenance contract, not the one-time pump. Texas rules require a service policy on new systems and inspections reported every four months on contracts, so each customer can mean years of visits. Win them with local search, Local Services Ads, Business Profile reviews and realtor and inspector referrals.</p>
<!--fig:numbers-->
<p>This post is built around the numbers that drive the business: the rules that create recurring revenue, what the county charges, what search costs, and the lifetime math that tells you how much you can afford to spend on a new customer. Where a number comes from our experience instead of a published source, we say so.</p>"""),

            ("The rules that make septic a recurring business", f"""<p>Texas regulates on-site sewage facilities (OSSFs) through TCEQ, with counties and river authorities acting as local permitting authorities. A few rules matter more to your marketing than any ad setting.</p>
<ul>
<li><b>Two-year service policy.</b> Every new OSSF gets an initial two-year service policy, and the owner must give the permitting authority a signed copy before the system is approved for use, per {SRC['tac']}.</li>
<li><b>Renewals.</b> After that, owners must submit a new signed maintenance contract 30 days before the old one expires, unless they maintain the system themselves. Single-family homeowners may do that after the initial period; commercial and multifamily properties may not.</li>
<li><b>Reports.</b> Maintenance providers inspect and report to the permitting authority and the owner at least every four months, or every six months with an electronic monitor, per {SRC['tceqm']}. TCEQ notes local authorities can be stricter, including banning homeowner maintenance.</li>
<li><b>Pumping.</b> TCEQ suggests pumping conventional tanks every three to five years. Harris County’s engineer recommends every two to three years, per {SRC['hcoce']}.</li>
<li><b>Licenses.</b> Servicing aerobic systems takes a TCEQ Maintenance Provider license; installing takes an Installer I or II, per {SRC['tceql']}.</li>
</ul>
<p>Read those again as a marketer. There’s a legal deadline every year or two, a visit every four months, and a buyer who has to have a contract on file. That’s a subscription business with built-in reminders.</p>
<!--fig:ltv-->
<p>The chart is illustrative, but the shape holds across the accounts we’ve seen: a pump-only customer is a transaction every few years, and a contract customer is revenue three times a year plus the repairs you find on those visits. If your marketing treats both the same, you’ll underspend on the customer worth five times more.</p>"""),

            ("Who permits septic systems around Montgomery County and north Houston?", f"""<p>Your service area probably crosses several permitting authorities, and buyers often don’t know which one they’re under. Knowing it makes you look like the expert on the first call.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Area</th><th>Permitting authority</th><th>Useful detail</th></tr></thead>
<tbody>
<tr><td>Most of unincorporated Montgomery County</td><td>Montgomery County Environmental Health Services, Conroe</td><td>New residential permit $285 plus $10 TCEQ fee; no permits in the regulatory floodway</td></tr>
<tr><td>Within 2,075 feet of Lake Conroe</td><td>San Jacinto River Authority</td><td>SJRA generally requires a licensed provider under contract</td></tr>
<tr><td>Unincorporated Harris County (parts of Spring, Tomball, Humble)</td><td>Harris County Office of the County Engineer</td><td>Site evaluation and design by an engineer or registered sanitarian</td></tr>
<tr><td>Inside city limits</td><td>The city</td><td>Ask the city which office keeps permits and records</td></tr>
</tbody></table></div>
<p>Sources: {SRC['mcpermit']}, {SRC['har']} and {SRC['hcoce']}. Montgomery County also expects lots of at least 0.75 acre without a private well, or 1.5 acres with one, with special consideration for lots on record before Dec. 1, 1986.</p>
<!--fig:map-->
<p>Build one page per permitting area on your website. “Aerobic septic maintenance near Lake Conroe (SJRA rules)” is a page nobody else in your market has written, and it answers a question every lakefront buyer in Montgomery and Willis eventually asks.</p>"""),

            ("How rural Montgomery County customers search for septic help", f"""<p>Septic searches fall into two groups, and they need different handling.</p>
<p><b>Urgent searches</b> come from phones, often at night: “septic alarm going off,” “septic backing up,” “aerobic septic alarm red light,” “septic pumping near me.” These people call the first company that answers. Business Profile, call ads and Local Services Ads win here.</p>
<p><b>Planned searches</b> come from homeowners whose contract is expiring, buyers closing on a house in Magnolia or New Caney, and people who got a letter from the county: “aerobic septic maintenance contract Conroe,” “septic inspection for home sale,” “septic contract cost Montgomery County.” These people compare, read reviews and fill out forms.</p>
<p>Rural addresses add quirks. A lot of Montgomery County customers have long driveways, no visible house number and a gate code. Ask for those on your form. And many rural homeowners still find services through neighborhood Facebook groups and Nextdoor, so a profile and a few helpful answers there pay off. Our post on {L('/blog/is-nextdoor-advertising-worth-it/', 'whether Nextdoor ads are worth it')} covers the paid side.</p>
<p>For your Google Business Profile, use “Septic system service” as the primary category, hide your address if you don’t take walk-ins, and list the towns you actually serve: Conroe, Montgomery, Magnolia, Willis, Porter, New Caney, Splendora, Tomball and the north edge of Spring. Our guide to {L('/blog/rank-in-google-map-pack-houston/', 'ranking in the Google map pack')} covers the rest.</p>"""),

            ("Should a septic company use Local Services Ads?", f"""<p>Usually yes, for the urgent half of the business. Google’s Local Services Ads list includes a “Sewage system” category, per {SRC['lsa']}. You pay per lead rather than per click, your ad shows above regular search ads, and the Google badge carries weight with a homeowner who has sewage in the yard.</p>
<p>Two caveats. Availability varies by area, so check eligibility for your ZIP codes. And LSA leads skew toward emergencies and price shoppers. Dispute junk leads promptly; our guide to {L('/blog/local-services-ads-lead-disputes-credits/', 'LSA lead disputes and credits')} explains what Google will credit. Keep regular search ads running for the planned, contract-style searches that LSA doesn’t catch well.</p>"""),

            ("Google Ads: keywords, negatives and budget math", f"""<p>Keywords we’d start with, grouped by intent:</p>
<ul>
<li><b>Emergency:</b> septic pumping near me, septic backup service, aerobic septic alarm repair, septic company conroe tx</li>
<li><b>Contracts:</b> aerobic septic maintenance contract, septic maintenance provider montgomery county, septic inspection every 4 months</li>
<li><b>Real estate:</b> septic inspection for home sale, septic inspection magnolia tx</li>
</ul>
<p>Negatives: diy, how to, septic tank for sale, septic safe, toilet paper, rv, camper, jobs, salary, license class, course, tablets (unless you sell chlorine), and the name of any city you don’t serve.</p>
<p>Now the math. Say your average contract customer is worth [your price] a year and stays four years, and one in three leads becomes a customer. Your break-even cost per lead is a third of four years’ gross margin. Most septic companies we talk to have never done this calculation, so they set budgets by gut and cut them in slow months.</p>
<!--fig:cpl-->
<p>In the Houston home-services accounts we’ve run, cost per lead from search for niche trades like septic usually falls between plumbing and pest control, and it rises in the wet months when backups spike. Treat those as our experience, not benchmarks. Your own call tracking is the only number that counts; our post on {L('/blog/understanding-cost-per-lead/', 'understanding cost per lead')} shows how to calculate it.</p>"""),

            ("Turn the maintenance contract into the product", f"""<p>Sell the contract on purpose. Give it a name, a price on your website (or “from [your price]”), and a page that explains what happens at each visit.</p>
<!--fig:lifecycle-->
<p>The renewal deadline is the best marketing moment you’ll get. Texas requires the new contract 30 days before the old one expires, per {SRC['tac']}, so start reminders at 60 days by text and email, then call. For new construction, the initial two-year policy runs out on a known schedule, which makes month 20 the time to reach owners in fast-growing parts of Magnolia, Montgomery and Willis. Our {L('/blog/maintenance-plan-membership-marketing-home-services/', 'maintenance plan marketing guide')} covers pricing and renewals for home-service memberships.</p>
<p>When a customer switches to you from another provider, remember the provider who loses a contract has to notify the permitting authority. Make the switch easy: offer to handle the paperwork and the first inspection report.</p>"""),

            ("Do home inspectors check septic systems in Texas?", f"""<p>Not by default. TREC’s standards treat private sewage disposal systems as an optional system, and inspectors who agree to inspect one report the type, the drain field location and visible problems, but they don’t have to excavate or judge size or efficiency, per {SRC['trec']}. A HAR.com explainer for Montgomery County buyers recommends a separate septic inspection during the option period, and notes maintenance responsibility passes to the buyer, who must have a contract in place or maintain the system where allowed, per {SRC['har']}.</p>
<p>That gap is a referral channel. Agents and inspectors in The Woodlands, Conroe and Magnolia need a septic company that can inspect within the option period and send a clear report.</p>
<!--fig:packet-->
<p>Build a one-page “septic for home buyers” guide, offer fast turnaround on inspections, and visit inspector and agent offices with it. Our posts on {L('/blog/home-inspector-marketing-houston-the-woodlands/', 'home inspector marketing')} and {L('/blog/real-estate-agent-marketing-the-woodlands-houston/', 'real estate agent marketing')} show what those businesses care about, which helps you pitch them.</p>"""),

            ("How much should a septic company spend on marketing?", f"""<p>Less than a plumber, usually, and more than most septic owners do now. The ranges below are from the Houston home-services accounts we’ve run and quotes we see in the market. They aren’t published benchmarks, and a two-truck company in Willis will sit at the low end of every row.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Channel</th><th>Typical monthly range</th><th>Best for</th></tr></thead>
<tbody>
<tr><td>Google Business Profile and reviews</td><td>Staff time only</td><td>Emergency calls, map rankings</td></tr>
<tr><td>Local Services Ads (Sewage system)</td><td>$500 to $2,000 in lead spend</td><td>Backups, alarms, pump-outs</td></tr>
<tr><td>Google Search ads</td><td>$1,000 to $3,000 in ad spend</td><td>Contracts, inspections, planned work</td></tr>
<tr><td>Website with area and contract pages</td><td>One-time build, then upkeep</td><td>Everything above converts better</td></tr>
<tr><td>Realtor and inspector outreach</td><td>Printing and a few hours a month</td><td>Home-sale inspections and new contracts</td></tr>
</tbody></table></div>
<p>Management fees sit on top of ad spend if an agency runs the accounts. Our post on {L('/blog/set-a-marketing-budget-small-business/', 'setting a marketing budget')} walks through how to size the total against revenue, and the break-even math above tells you where the ceiling is.</p>
<p>One honest caveat: if your trucks are booked three weeks out, don’t buy more emergency leads. Spend on contract customers, raise prices a little, and hire before you scale ads.</p>"""),

            ("Rain, floods and the septic calendar in north Houston", f"""<p>Septic demand in Montgomery County follows the weather more than the calendar. Heavy rain saturates drain fields and spray areas, and backups follow within days. Hurricane season (June 1 to Nov. 30) and the wet spring months are when emergency volume climbs; a dry August is when people forget you exist.</p>
<p>Plan for both. Keep an emergency ad group ready to raise when the forecast shows several inches of rain over Conroe and Magnolia, and post a short “what to do if your septic backs up after a storm” guide on your site and Business Profile. In the dry months, push contracts, inspections and pump-out reminders to past customers. Remember too that the county won’t permit new systems in the regulatory floodway, per {SRC['mcpermit']}, so flood maps shape where new installs can even happen. Our {L('/blog/hurricane-season-marketing-playbook-houston-the-woodlands/', 'hurricane season marketing playbook')} covers storm-week messaging in more detail.</p>"""),

            ("What to track, and your first 90 days", f"""<p>Track septic leads by type, because an emergency pump and a contract signup are different businesses.</p>
<!--fig:funnel-->
<ul>
<li><b>Days 1-30:</b> Set up call tracking, fix your Business Profile category and service areas, publish the contract page and one permitting-area page, launch LSA and an emergency search campaign.</li>
<li><b>Days 31-60:</b> Add contract and real estate campaigns. Start renewal reminders. Ask every customer for a review that mentions their town.</li>
<li><b>Days 61-90:</b> Compare cost per customer by campaign. Visit five inspectors and five agents with your buyer guide. Add a second permitting-area page.</li>
</ul>
<p>Mistakes we see: advertising “septic pumping” only, no price or scope for contracts, letting renewals lapse silently, and service areas that cover towns the trucks rarely reach. For a broader look at the north side of the county, see our guide to {L('/blog/reaching-customers-conroe-montgomery/', 'reaching customers in Conroe and Montgomery')}, and our {L('/services/search-marketing/', 'search marketing')} team can build the campaigns. If you want a senior strategist to work out your contract math and a plan for your trucks, <a href="/contact/">get in touch</a>.</p>"""),
        ],
        "faq": [
            ("How do septic companies get more customers?",
             "The strongest mix is a well-reviewed Google Business Profile, Local Services Ads for urgent jobs, Google Search ads for contract and real estate searches, and referrals from home inspectors and real estate agents. The biggest lever is selling maintenance contracts instead of one-time pumping, because Texas rules create renewals and visits every four months, so each customer is worth far more over time."),
            ("Is an aerobic septic maintenance contract required in Montgomery County?",
             "Every new system in Texas starts with a two-year service policy, and after that owners need a maintenance contract unless a single-family homeowner chooses to maintain the system personally where local rules allow. Local authorities can be stricter. Near Lake Conroe, within 2,075 feet, the San Jacinto River Authority generally requires a licensed provider under a written contract. Check with the permitting authority for the exact property."),
            ("How much does a septic permit cost in Montgomery County, Texas?",
             "Montgomery County Environmental Health lists $285 plus a $10 TCEQ fee, $295 in total, for a new residential system. Commercial systems are $345 in total. The owner also pays for a site evaluation and a design by a registered sanitarian or professional engineer. The county will not permit systems in the regulatory floodway, and it sets minimum lot sizes."),
            ("Should a septic company use Google Local Services Ads?",
             "For most septic companies, yes. Google lists a Sewage system category, leads are paid per lead rather than per click, and the ads appear above regular search results. They work best for urgent calls like backups and alarms. Availability varies by area, so check eligibility, dispute junk leads, and keep regular search ads for planned contract and inspection searches."),
            ("Do Texas home inspectors inspect septic systems?",
             "Not automatically. Under TREC standards, septic systems are an optional item. An inspector who agrees to look at one reports the type, drain field location and visible problems, but does not have to dig or judge size or efficiency. Buyers in Montgomery County are usually advised to order a separate septic inspection during the option period from a licensed provider."),
        ],
        "figures": {
            "numbers": {
                "type": "stats",
                "title": "Septic numbers in Montgomery County",
                "stats": [["$295", "New residential septic permit, county fee plus TCEQ fee"], ["4 mo.", "Maximum gap between maintenance reports"], ["2 yrs", "Initial service policy on a new system"], ["0.75 ac", "Minimum lot without a private well"]],
                "note": "Sources: Montgomery County Environmental Health, TCEQ, 30 TAC 285.7",
                "alt": "Key septic permit and maintenance numbers for septic service companies in Montgomery County and north Houston",
                "caption": "Each of these numbers is a marketing hook: a deadline, a visit or a requirement buyers ask about.",
            },
            "ltv": {
                "type": "bars",
                "title": "Five-year revenue per septic customer",
                "sub": "Pump-only vs. aerobic maintenance contract customers",
                "items": [["Pump-only customer", 900, "$900"], ["Contract customer, no repairs", 2500, "$2.5K"], ["Contract customer with repairs", 4200, "$4.2K"]],
                "highlight": [2],
                "note": "Illustrative example",
                "alt": "Illustrative bar chart comparing five-year revenue from pump-only and maintenance contract septic customers in Montgomery County",
                "caption": "Plug in your own prices. The gap is usually bigger than owners expect.",
            },
            "map": {
                "type": "map",
                "title": "Septic country north of Houston",
                "sub": "Rural and semi-rural areas with the most on-site systems",
                "highlight": ["Conroe", "Montgomery", "Magnolia", "Willis", "Porter", "New Caney", "Tomball", "Spring"],
                "alt": "Map of Montgomery County and north Houston septic service areas including Conroe, Magnolia, Montgomery, Willis and New Caney",
                "caption": "Lake Conroe frontage falls under SJRA rules; most of the rest is county.",
            },
            "cpl": {
                "type": "steps",
                "title": "Work out what a septic lead is worth",
                "sub": "Do this before you set a Google Ads budget",
                "steps": [["Average yearly value", "Contract price plus typical repairs per customer."], ["Years retained", "How long contract customers usually stay with you."], ["Gross margin", "What’s left after labor, disposal and truck costs."], ["Close rate", "Share of leads that become customers."], ["Break-even CPL", "Lifetime margin times close rate. Spend below it."]],
                "alt": "Steps for calculating break-even cost per lead for a septic service company in Montgomery County and Houston",
                "caption": "If your break-even cost per lead is higher than you thought, you’ve probably been underspending.",
            },
            "lifecycle": {
                "type": "checklist",
                "title": "Maintenance contract touchpoints",
                "sub": "Moments to contact every septic contract customer",
                "items": ["Welcome text with what each visit includes", "Visit reminder two days before each inspection", "Report summary in plain English after each visit", "Review request after the second visit", "Renewal reminder 60 days before expiration", "Renewal call 40 days out if no reply", "Pump-out reminder based on sludge readings", "Referral ask when a neighbor’s home sells"],
                "alt": "Checklist of customer touchpoints for septic maintenance contracts in Montgomery County and north Houston",
                "caption": "Texas wants the renewal on file 30 days before expiration, so your reminders should beat that.",
            },
            "packet": {
                "type": "compare",
                "title": "What buyers get from a septic company",
                "left": {"title": "Typical pump company", "items": ["Pump-out, invoice, done", "No report for the agent", "Can’t schedule in the option period", "Buyer finds out rules later"]},
                "right": {"title": "Home-sale ready", "items": ["Inspection inside the option period", "Plain-English report for the agent", "Permit file and contract status checked", "Contract offered before closing"]},
                "alt": "Comparison of a typical septic pump company and a home-sale ready septic company for buyers in The Woodlands and Montgomery County",
                "caption": "Agents remember the company that saved a closing.",
            },
            "funnel": {
                "type": "funnel",
                "title": "Septic leads to contract customers",
                "stages": [["Calls and forms", "100"], ["In service area", "80"], ["Job completed", "55"], ["Offered a contract", "40"], ["Signed contract", "18"]],
                "note": "Illustrative example",
                "alt": "Illustrative funnel from septic service leads to signed maintenance contracts in Montgomery County",
                "caption": "Most companies lose the most customers at “offered a contract.” Make it a standard step.",
            },
        },
    },

    # ------------------------------------------------------------------ post 3: water treatment (myth-led)
    {
        "slug": "water-treatment-softener-marketing-the-woodlands",
        "title": "Water Softener and Water Treatment Marketing in The Woodlands and Houston",
        "seo_title": "Water Softener Marketing in The Woodlands & Houston",
        "desc": "Marketing for water softener and treatment companies in The Woodlands and Houston: real local water data, honest claims, in-home demo leads and financing.",
        "category": "Local marketing",
        "icons": ["Google Ads", "Meta", "Google Business Profile"],
        "art": "b4",
        "hero": "plumbing",
        "hero_alt": "Illustration of plumbing for water softener and water treatment marketing in The Woodlands and Houston",
        "related": ["how-to-get-more-plumbing-service-calls-houston", "facebook-lead-ads-bad-leads-fix-quality", "fake-reviews-rule-local-businesses"],
        "sections": [
            (None, f"""<p>Myth: Houston has terrible water, so every homeowner needs a softener and your ads just need to say so loudly.</p>
<p>The data says otherwise. The City of Houston’s main system averaged 135.5 mg/L of hardness in 2025, about 7.9 grains per gallon, with readings from 43.5 to 229, per {SRC['hpw']}. That’s hard enough to sell softeners. It isn’t a crisis, and ads that treat it like one are how water treatment companies end up in trouble.</p>
<p><b>The short answer:</b> water softener and treatment companies in The Woodlands and Houston get the best leads by using each customer’s actual utility data, making only claims they can prove, booking in-home tests with clear expectations, presenting financing honestly, and building reviews that mention real results like less scale and spotless glass.</p>
<!--fig:facts-->
<p>Below are six myths we see in this category, with what to do instead.</p>"""),

            ("Myth 1: Everyone in Houston has the same water", f"""<p>Houston’s main system blends about 90.3% surface water from the San Jacinto and Trinity rivers (Lake Conroe, Lake Houston, Lake Livingston) with 9.7% groundwater from 104 deep wells, per {SRC['hpw']}. The same report lists separate smaller systems with their own numbers.</p>
<!--fig:hardness-->
<p>The Woodlands is different again. {SRC['sjra']} says its Woodlands Division blends groundwater from 38 wells in the Evangeline and Jasper aquifers with Lake Conroe water treated at SJRA’s 30-million-gallon-a-day surface water plant. Each Woodlands MUD publishes its own annual water quality report. Out in Magnolia, Montgomery and rural Waller County, plenty of homes are on private wells, which aren’t covered by those reports at all.</p>
<p>That variety is a marketing advantage for whoever explains it. Build a “What’s in your water?” page for each area you serve, quoting the utility’s own report and linking to it. A homeowner in Kingwood (124 mg/L in the city’s 2025 sampling) and one on a well in Magnolia need different conversations, and a page that shows you know the difference earns the test appointment.</p>
<!--fig:map-->
<p>Convert units for people. Utilities report mg/L or ppm; softener sales talk in grains per gallon. Divide mg/L by 17.1 and say both, so nobody thinks you’re fudging.</p>"""),

            ("Myth 2: Scary claims sell more softeners", f"""<p>They might, for a while. They also create legal risk. Section 17.46 of the Texas Deceptive Trade Practices Act lists as deceptive, among other things, claiming goods have benefits or characteristics they don’t, claiming a standard or quality they don’t meet, and holding back known information to get a sale, per {SRC['dtpa']}. The FTC enforces the federal version.</p>
<p>The water treatment industry has a history here. In 2024 the FTC reached a settlement with Aqua Finance, which funded water filtering and softening systems sold door to door by a national dealer network. The FTC said dealers misled buyers about financing terms, leaving some with unexpected debt and trouble selling their homes; the order brought $43.6 million in refunds and debt forgiveness, per {SRC['aqua']}.</p>
<!--fig:claims-->
<div class="tbl bp-tbl"><table>
<thead><tr><th>Claim</th><th>Safe to run?</th><th>What you need behind it</th></tr></thead>
<tbody>
<tr><td>“Reduces hardness to near zero”</td><td>Yes, if true</td><td>Certified performance data for the unit, test before and after</td></tr>
<tr><td>“NSF/ANSI 44 certified”</td><td>Only if that exact model is</td><td>Listing for the model; NSF/ANSI 44 covers hardness reduction, capacity and brine accuracy, per {SRC['nsf']}</td></tr>
<tr><td>“Your water is unsafe”</td><td>No</td><td>Houston and Woodlands utility water meets drinking standards; don’t imply otherwise</td></tr>
<tr><td>“Removes chlorine taste”</td><td>Yes, for the right filter</td><td>Spec sheet for the carbon stage</td></tr>
<tr><td>“Cures dry skin and eczema”</td><td>No</td><td>Health claims need real scientific evidence</td></tr>
<tr><td>“Saves you [amount] a year”</td><td>Careful</td><td>Show the math and assumptions; use typical figures</td></tr>
</tbody></table></div>
<p>Honest claims still sell. “Less scale on your shower glass and water heater” is true for most Houston homes, visible within weeks, and something customers will repeat in reviews.</p>"""),

            ("Myth 3: The free water test is the whole lead", f"""<p>In-home tests are how most dealers sell, and they work. The problem is what happens around them. A booking from a sweepstakes or “free test” ad with no context brings in renters, curious people and anyone who wants a gift card.</p>
<p>Fix it in the form. Ask whether they own the home, whether they’re on city or well water, and what they’ve noticed (spots, scale, smell, taste). Say how long the visit takes and that you’ll quote a price. Meta lead forms with a “higher intent” review screen help, and our guide to {L('/blog/facebook-lead-ads-bad-leads-fix-quality/', 'fixing bad Facebook lead quality')} covers the settings.</p>
<p>Then know the rules for the sale itself. The FTC’s Cooling-Off Rule covers sales of $25 or more made at the buyer’s home: the buyer can cancel until midnight of the third business day, and the seller must give two copies of a cancellation form, per {SRC['cool']}. Build that into your demo script and paperwork. A rep who explains cancellation rights up front sounds confident, and cancellations drop when nobody feels rushed.</p>
<!--fig:demo-->"""),

            ("Myth 4: Financing is a footnote", f"""<p>A whole-home softener plus reverse osmosis can cost as much as a used car, so most buyers finance. That makes financing part of your marketing, and it changes your ads.</p>
<p>On Meta, ads promoting credit or long-term financing belong in the Financial Products and Services special ad category, per {SRC['sac']}. Targeting can’t use ZIP codes, age or gender and must cover at least a 15-mile radius. Keep financing ads separate from brand and education ads so the rest of your account keeps normal targeting.</p>
<p>On your site and in the home, state the lender, the term and the total cost. The Aqua Finance case was about buyers not understanding what they signed. Picture the customer’s house going on the market three years later: if a lien or a contract surprises them at closing, that’s a one-star review and possibly a complaint to the Texas Attorney General.</p>"""),

            ("Myth 5: Any salesperson can install a softener", f"""<p>Not in Texas. Anyone who installs, exchanges, connects or services water treatment equipment under contract on a public or private water system needs a TCEQ water treatment specialist license (Class I, II or III), unless they’re a licensed plumber or fall under another exemption, per {SRC['wts']}. Class II covers most installs; reverse osmosis needs Class III or supervision.</p>
<p>Show it. Put license numbers on your website, in your Business Profile description and on the quote. When a buyer compares you with a big-box install or a guy from Marketplace, the license is a reason to pay more.</p>"""),

            ("Myth 6: Reviews take care of themselves", f"""<p>Water treatment reviews tend to arrive either right after install (when nothing has changed yet) or right after a problem. Time the request for three to four weeks after install, when the customer notices clean glass and softer laundry. Ask them to mention what changed and where they live, which helps your rankings in The Woodlands, Spring and Conroe.</p>
<p>Don’t buy reviews or gate them by sentiment. The FTC’s rule on fake reviews applies to local businesses; our post on {L('/blog/fake-reviews-rule-local-businesses/', 'the FTC fake reviews rule')} explains it, and our {L('/blog/complete-guide-google-reviews/', 'complete guide to Google reviews')} covers how to ask.</p>"""),

            ("Where the best water treatment customers come from", f"""<p>Paid ads aren’t the only source, and often they aren’t the best one. Three referral channels tend to produce buyers who already trust you.</p>
<p><b>New movers.</b> Someone who just bought a house in Creekside Park, Harper’s Preserve or a new section of Magnolia is replacing things, setting up service accounts and noticing spots on the new glass shower. They haven’t picked a water company yet. Direct mail and Meta campaigns aimed at recent movers, timed for the first two months after closing, work well for this category; our guide to {L('/blog/new-mover-marketing-the-woodlands-houston/', 'new mover marketing in The Woodlands and Houston')} covers the lists and timing.</p>
<p><b>Plumbers and water heater installers.</b> They see the scale inside a failed tank every week. If you don’t do plumbing, a referral arrangement with a plumber who doesn’t sell treatment can be worth more than a month of ads. If you are the plumber, put the hardness reading on every water heater invoice.</p>
<p><b>Realtors and home builders.</b> Buyers who inherit an empty softener loop or an aging unit ask their agent what to do with it. A plain one-page guide to local water and options, with no hard sell, gets passed along.</p>"""),

            ("Sell the service, not just the box", f"""<p>The install is one sale. Salt delivery, filter changes, RO membrane replacements and annual service are years of revenue, and they keep you in the house when a neighbor asks who did their system.</p>
<p>Put service on the website with prices or starting prices, offer it at the quote, and remind people on a schedule. Carbon prefilters and RO filters have replacement intervals printed by the manufacturer, which makes them easy to automate by text. A service plan also gives you a reason to retest water each year and show the customer that the system is still working, which is the single best moment to ask for a review.</p>
<p>Houston’s weather matters here, too. After a hard freeze, softener bypass valves and outdoor lines crack. After a long outage, systems may need to be reset. A quick text to customers after either event (“check your system, here’s how, call us if the display is blank”) costs nothing and builds the kind of loyalty that shows up in reviews.</p>"""),

            ("How do water softener companies get leads in Houston?", f"""<p>Search first, then social, then referrals from plumbers and realtors.</p>
<ul>
<li><b>Search keywords:</b> water softener installation the woodlands, whole house water filter houston, reverse osmosis system install spring tx, water softener repair near me, hard water conroe tx.</li>
<li><b>Negatives:</b> salt, salt delivery (unless you deliver), pellets, home depot, lowes, costco, jobs, manual, diy, how to regenerate, rental (unless you rent), pitcher, shower head.</li>
<li><b>Sample ad:</b> “Hard Water in The Woodlands? | Free In-Home Water Test | Licensed Installers. We test your water, show the results and quote a fixed price. Financing available to qualified buyers.”</li>
</ul>
<p>Avoid bidding on competitor brand names unless you’re an authorized dealer for that brand; it confuses buyers and invites trademark complaints. For plumbing companies adding treatment as a line, our guide to {L('/blog/how-to-get-more-plumbing-service-calls-houston/', 'getting more plumbing calls in Houston')} shows how to run both from one account.</p>
<p>What about Local Services Ads? Water treatment isn’t on Google’s list of supported categories, per {SRC['lsa']}. Plumbers is, so a licensed plumbing company that also installs softeners can run LSA, but the leads will be mostly plumbing. For a dedicated treatment company, regular Search campaigns and a strong Business Profile do the work. Pick the closest primary category (for example, “Water softening equipment supplier” or “Water treatment supplier”), add photos of real installs in garages around The Woodlands and Houston, and post the area water pages as updates.</p>
<p>Meta and YouTube are for demand you create rather than demand you catch. Short videos work: a hardness test strip turning color in a Spring kitchen, a scaled-up showerhead next to a clean one, a technician explaining what a regeneration cycle is in 30 seconds. Retarget viewers with the test offer. Keep every one of those videos free of health claims; it’s easy for a rep ad-libbing on camera to say something your lawyer wouldn’t.</p>
<!--fig:funnel-->
<p>Budget: in accounts we’ve run for home services in Houston, a single-market water treatment company can test properly on a modest four-figure monthly search budget. Judge it by installs per dollar, not tests booked. Our {L('/services/search-marketing/', 'search marketing')} and {L('/services/paid-social-advertising/', 'paid social')} teams build both sides.</p>"""),

            ("Your first 90 days, and the mistakes we see", f"""<!--fig:launch-->
<ul>
<li><b>Days 1-30:</b> Build area water pages from each utility’s report, add license numbers everywhere, tighten lead forms, rewrite any claim you can’t document.</li>
<li><b>Days 31-60:</b> Launch search with negatives, separate financing ads into their own Meta campaign, add the cancellation explanation to the demo script.</li>
<li><b>Days 61-90:</b> Compare cost per install by source. Start the three-week review request. Add one before-and-after video of a real install.</li>
</ul>
<p>Mistakes we see: health claims, “your water is unsafe” scare copy, gift-card lead magnets that fill the calendar with renters, hidden financing terms, and one generic hardness number for the whole metro. Fix those and you’ll book fewer tests and close more of them. If you want a senior strategist to build a plan for your service area, <a href="/contact/">get in touch</a>.</p>"""),
        ],
        "faq": [
            ("Is Houston water hard enough to need a softener?",
             "Houston’s main water system averaged 135.5 mg/L of hardness in 2025, roughly 7.9 grains per gallon, with readings from 43.5 to 229 mg/L. That is hard enough to cause scale on fixtures and water heaters, so many homeowners choose a softener. It is a comfort and maintenance choice rather than a safety issue, and numbers vary by system, MUD and private well."),
            ("Can a water treatment company advertise that its system removes contaminants?",
             "Only for contaminants the specific system is proven to reduce, with test data or certification to back it up. The Texas DTPA treats claiming benefits or standards a product does not have as deceptive. Avoid health claims and avoid implying that utility water in Houston or The Woodlands is unsafe. Specific, documented claims like hardness reduction or chlorine taste removal are safer and still persuasive."),
            ("Do you need a license to install water softeners in Texas?",
             "Yes, in most cases. Texas requires a TCEQ water treatment specialist license for anyone who installs, exchanges, connects or services water treatment equipment under contract on a public or private water system. There are three classes, and reverse osmosis work needs the highest class or supervision. Licensed plumbers are exempt. Companies should show license numbers on their website and quotes."),
            ("How do water softener companies get good leads?",
             "Google Search ads on installation and repair keywords bring the highest intent, especially with negatives for salt, big-box stores and DIY terms. Meta lead forms work when they ask whether the person owns the home, uses city or well water and what problems they see. Area pages built from local water reports and steady reviews round it out."),
            ("Does the three-day cancellation rule apply to water softener sales in Texas?",
             "If the sale of $25 or more is made in the buyer’s home, the FTC’s Cooling-Off Rule generally gives the buyer until midnight of the third business day to cancel, and the seller must provide two copies of a cancellation form. Water treatment companies selling through in-home demos should build that explanation into their script and paperwork."),
        ],
        "figures": {
            "facts": {
                "type": "stats",
                "title": "Houston water, by the numbers",
                "stats": [["135.5", "Average hardness, mg/L, Houston main system, 2025"], ["7.9 gpg", "The same average in grains per gallon"], ["90.3%", "Share of Houston’s main supply from surface water"], ["$43.6M", "Relief in the FTC’s Aqua Finance water treatment case"]],
                "note": "Sources: City of Houston 2025 Water Quality Report, FTC",
                "alt": "Statistics on Houston water hardness and water treatment advertising rules for The Woodlands and Houston companies",
                "caption": "Hard enough to sell softeners on comfort. Not a reason to sell them on fear.",
            },
            "hardness": {
                "type": "bars",
                "title": "Hardness across City of Houston water systems",
                "sub": "Total hardness as calcium carbonate, 2025 sampling",
                "items": [["Willow Chase (average)", 163.5, "164 mg/L"], ["Main system (average)", 135.5, "136 mg/L"], ["Belleau Woods", 129, "129 mg/L"], ["Kingwood", 124, "124 mg/L"], ["District 82", 107, "107 mg/L"], ["District 73", 97.4, "97 mg/L"]],
                "highlight": [1],
                "note": "Source: City of Houston 2025 Drinking Water Quality Report. Divide by 17.1 for grains per gallon.",
                "alt": "Bar chart of 2025 water hardness across City of Houston water systems for water softener marketing in Houston and The Woodlands",
                "caption": "Even inside one city, hardness varies. Quote the right system.",
            },
            "map": {
                "type": "map",
                "title": "Different water, different pitch",
                "sub": "City of Houston, SJRA-supplied Woodlands MUDs and private wells",
                "highlight": ["The Woodlands", "Houston", "Kingwood", "Spring", "Conroe", "Magnolia", "Montgomery", "Tomball"],
                "alt": "Map of The Woodlands, Houston, Kingwood, Conroe and Magnolia showing different water sources for water treatment marketing",
                "caption": "Build one water page per utility or source, not one for the whole metro.",
            },
            "claims": {
                "type": "compare",
                "title": "Water treatment claims",
                "left": {"title": "Claims to drop", "items": ["“Your tap water is unsafe”", "“Cures dry skin and eczema”", "“Certified” with no listing", "“Free system” with financing", "Savings with no math shown"]},
                "right": {"title": "Claims you can back", "items": ["Hardness from the utility report", "Before-and-after test results", "Certification for the exact model", "Total price and lender named", "Less scale on glass and heaters"]},
                "alt": "Comparison of risky and supportable water softener advertising claims for The Woodlands and Houston companies",
                "caption": f"Based on {SRC['dtpa']}. This is marketing guidance, not legal advice.",
            },
            "demo": {
                "type": "steps",
                "title": "An honest in-home water demo",
                "sub": "A flow that books fewer tests and closes more of them",
                "steps": [["Qualify on the form", "Owner, city or well water, what they’ve noticed."], ["Confirm the visit", "Time, rep name and photo, and that a quote is coming."], ["Test and explain", "Show readings next to the utility report."], ["Quote in writing", "Total price, lender and term, no pressure."], ["Explain cancellation", "Three business days, two copies of the form."], ["Install and follow up", "Licensed installer, review request at week three."]],
                "alt": "Six-step in-home water test and sales process for water softener companies in The Woodlands and Houston",
                "caption": f"Cancellation terms from {SRC['cool']}.",
            },
            "funnel": {
                "type": "funnel",
                "title": "Water treatment leads to installs",
                "stages": [["Leads from ads and forms", "100"], ["Qualified homeowners", "60"], ["Tests completed", "45"], ["Quotes presented", "40"], ["Installs (after cancellations)", "15"]],
                "note": "Illustrative example",
                "alt": "Illustrative funnel from water softener leads to installs for a The Woodlands and Houston water treatment company",
                "caption": "Count installs that stick past the cancellation window, not signed paperwork.",
            },
            "launch": {
                "type": "checklist",
                "title": "Before you spend another dollar",
                "sub": "Water treatment marketing checks for Houston and The Woodlands",
                "items": ["Area pages cite each utility’s own water report", "TCEQ license numbers on site, profile and quotes", "Every performance claim has a test or certification", "No health or safety scare language", "Financing ads in Meta’s special ad category", "Lender, term and total cost shown before signing", "Cancellation rights in the demo script", "Lead form asks owner and water source"],
                "alt": "Checklist for water softener and water treatment marketing compliance in Houston and The Woodlands",
                "caption": "Most of these take an afternoon. All of them protect your reviews.",
            },
        },
    },
]
