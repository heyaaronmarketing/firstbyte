"""Batch 21 (module u_c): three B2B and regulated-niche playbooks for Houston and The Woodlands. Commercial real
estate marketing for brokers and landlords, marketing for architecture and engineering firms, and independent and
compounding pharmacy marketing.

Research, CRE post: Lee & Associates Houston office report Q3 2026 (direct vacancy 22.9%, total 24.0%, The Woodlands
total 10.6%, CBD 26.3%, West Loop/Galleria 32.8%, Westchase 27.5%, Katy Freeway East 13.2%, Greenway 27.4%, Q3
leasing about 2.03M SF, 4.85M SF of sublease space available); CRE Daily on Newmark's 3Q26 numbers (25.6% vacancy,
weakest nine-month leasing since 2009, $31.02 average asking rent); CBRE Houston office figures Q3 2026 (leasing 53%
below Q3 2025, slightly negative absorption) and industrial figures Q3 2026 (6.3% vacancy, 7.2M SF absorbed, 18.4M SF
under construction, Southeast led with 2.3M SF); Lee & Associates industrial Q3 2026 (direct vacancy 5.2%, Far West
1.5%, Southeast 7.6%) and retail Q3 2026 (direct vacancy 5.6%, $22.03 NNN asking rent, North Far Montgomery County
4.0% and 150,290 SF absorbed); TREC's advertising FAQ (Rules 535.154, 535.155, 531.20: broker name at least half the
size of the largest agent or team contact info, "sales agent" label, IABS homepage link wording and font sizes,
"just leased" only if you took part); FAA Part 107 airspace authorization page.

Research, A/E post: Texas Government Code 2254.004 (qualifications-based selection, then fee negotiation); TxDOT's
QBS and PEPS contract advertisement pages (PEPS procurements posted in Euna Procurement eSET; ESBD for other
solicitations); 22 TAC 1.123 (who may use "architect" and "architecture" in a firm name) and 1.144(b) (no false,
misleading or deceptive advertising); 22 TAC 137.63(c)(4) and (c)(6) (no gifts to induce engineering work, no false
or misleading advertising), 137.71 (firm names) and 137.79 (PSPA compliance); Click2Houston on Cy-Fair ISD voters
rejecting a $1.636 billion bond package on Nov. 3, 2026; SMPS Houston chapter events; AIA Houston 2026 Design Awards
call for entries; Texas Society of Architects 2026 Honor Awards.

Research, pharmacy post: 22 TAC 291.131(d)(1)(F) (Texas pharmacies may advertise non-sterile compounding services and
name specific drug products and classes) and (d)(1)(D) (no essentially-copies of commercially available products);
Texas Pharmacy Act Sec. 554.054 (board may restrict advertising only to prohibit false, misleading or deceptive
practices) and Sec. 560.003 (an unlicensed pharmacy may not advertise its services in Texas); FDA press announcement
of March 3, 2026 (30 warning letters to telehealth companies; compounded drugs are not FDA-approved and are not
generics; flagged sameness claims and obscured compounder identity); AJMC on FDA's Feb. 6, 2026 announcement (intent
to restrict GLP-1 ingredients in mass-marketed compounded drugs; no "generic," "same active ingredient" or "same
results" claims); TechTarget on the September 2025 letters (more than 50); Foley on the semaglutide shortage
resolution (Feb. 21, 2025; 503A discretion ended April 22, 2025; 503B May 22, 2025); Venable on salt forms and
investigational peptides; Google Ads prescription drug services policy (Google certification required, LegitScript,
NABP or G2 accreditation may be needed, apply per child account); Meta's drugs and pharmaceuticals ad standards;
LegitScript certification page ($975 application, $2,150 annual, per domain; recognized by Google, Meta, Microsoft
and TikTok); Texas Medical Center (about 10 million patient encounters a year, more than 120,000 employees); HHS OIG
fraud and abuse laws page. Meta's exact age-targeting rule for pharmacy ads could not be read from Meta's page from
here, so it is not stated.
"""

A = lambda url, name: f'<a href="{url}" target="_blank" rel="noopener">{name}</a>'  # noqa: E731

SRC = {
    # CRE post
    "lee_off": A("https://www.lee-associates.com/houston/2026/10/19/greater-houston-office-market-report-q3-2026/", "Lee & Associates’ Q3 2026 office report"),
    "newmark": A("https://www.credaily.com/?p=224319", "Newmark’s Q3 numbers, via CRE Daily"),
    "cbre_off": A("https://www.cbre.com/insights/figures/houston-office-figures-q3-2026", "CBRE’s Q3 2026 office figures"),
    "cbre_ind": A("https://www.cbre.com/insights/figures/houston-industrial-figures-q3-2026", "CBRE’s Q3 2026 industrial figures"),
    "lee_ind": A("https://www.lee-associates.com/houston/2026/10/01/houston-industrial-distribution-market-report-q3-2026/", "Lee & Associates’ Q3 industrial report"),
    "lee_ret": A("https://www.lee-associates.com/houston/2026/11/03/houston-retail-market-report-2026-q3/", "Lee & Associates’ Q3 retail report"),
    "trec": A("https://www.trec.texas.gov/article/trecs-advertising-rules-what-you-need-know", "TREC’s advertising rules FAQ"),
    "iabs": A("https://www.trec.texas.gov/link-iabs-form-required-my-website", "TREC"),
    "faa": A("https://www.faa.gov/uas/commercial_operators/part_107_airspace_authorizations", "the FAA’s Part 107 airspace page"),
    # A/E post
    "pspa": A("https://texas.public.law/statutes/tex._gov't_code_section_2254.004", "Texas Government Code 2254.004"),
    "qbs": A("https://www.txdot.gov/business/peps/working-with-peps/qualifications-based-selection.html", "TxDOT’s QBS page"),
    "peps": A("https://www.txdot.gov/business/peps/opportunities/peps-contract-advertisements.html", "TxDOT’s PEPS advertisements page"),
    "tbae123": A("https://regulations.justia.com/states/texas/title-22/part-1/chapter-1/subchapter-g/section-1-123", "22 TAC 1.123"),
    "tbae144": A("https://www.law.cornell.edu/regulations/texas/22-Tex-Admin-Code-SS-1-144", "22 TAC 1.144"),
    "pels63": A("https://www.law.cornell.edu/regulations/texas/22-Tex-Admin-Code-SS-137-63", "22 TAC 137.63"),
    "pels71": A("https://www.law.cornell.edu/regulations/texas/22-Tex-Admin-Code-SS-137-71", "22 TAC 137.71"),
    "pels79": A("https://www.law.cornell.edu/regulations/texas/22-Tex-Admin-Code-SS-137-79", "22 TAC 137.79"),
    "cfisd": A("https://www.click2houston.com/decision-2026/2026/11/04/cy-fair-isd-voters-reject-164-billion-school-bond-package/", "Click2Houston"),
    "smps": A("https://smpshouston.starchapter.com/meetinginfo.php", "SMPS Houston"),
    "aiah": A("https://aiahouston.submittable.com/submit/345398/2026-design-awards", "AIA Houston’s 2026 Design Awards"),
    "txa": A("https://texasarchitects.org/2026/07/16/2026-honor-awards/", "Texas Society of Architects"),
    # pharmacy post
    "tsbp131": A("https://law.cornell.edu/regulations/texas/22-Tex-Admin-Code-SS-291-131", "Texas State Board of Pharmacy Rule 291.131"),
    "tpa": A("https://www.pharmacy.texas.gov/files_pdf/Texas_Pharmacy_Act.pdf", "the Texas Pharmacy Act"),
    "fda_mar": A("https://www.fda.gov/news-events/press-announcements/fda-warns-30-telehealth-companies-against-illegal-marketing-compounded-glp-1s", "the FDA’s March 3, 2026 announcement"),
    "ajmc": A("https://ajmc.com/view/fda-to-restrict-ingredients-used-in-mass-marketed-compounded-glp-1s-crack-down-on-misleading-ads", "AJMC"),
    "tt": A("https://www.techtarget.com/PharmaLifeSciences/news/366631512/FDA-cracks-down-on-online-advertising-of-compounded-GLP-1-drugs", "TechTarget"),
    "foley": A("https://www.foley.com/insights/publications/2025/02/glp-1-drugs-fda-removes-semaglutide-from-drug-shortage-list", "Foley & Lardner"),
    "venable": A("https://www.venable.com/insights/publications/2026/03/fdas-latest-glp-1-crackdown-what-compounders", "Venable"),
    "g_rx": A("https://support.google.com/adspolicy/answer/15598647?hl=en", "Google’s prescription drug services policy"),
    "meta_rx": A("https://transparency.meta.com/policies/ad-standards/restricted-goods-services/drugs-pharmaceuticals/", "Meta’s drugs and pharmaceuticals ad standards"),
    "legit": A("https://www.legitscript.com/certification/healthcare-certification/", "LegitScript’s certification page"),
    "tmc": A("https://www.tmc.edu/about-tmc/", "the Texas Medical Center"),
    "oig": A("https://www.oig.hhs.gov/compliance/physician-education/fraud-abuse-laws/", "HHS OIG"),
}

L = lambda href, text: f'<a href="{href}">{text}</a>'  # noqa: E731

POSTS = [
    # ------------------------------------------------------------------ post 1: commercial real estate
    {
        "slug": "commercial-real-estate-broker-marketing-houston",
        "title": "Commercial Real Estate Marketing in Houston: How Brokers and Landlords Fill Space",
        "seo_title": "Commercial Real Estate Marketing in Houston",
        "desc": "How Houston CRE brokers and landlords fill office, industrial and retail space: listing sites, LinkedIn, property websites, drone video and TREC ad rules.",
        "category": "Strategy",
        "icons": ["LinkedIn", "Google", "YouTube"],
        "art": "b2",
        "hero": "realestate",
        "hero_alt": "Illustration of a commercial building for commercial real estate marketing in Houston and The Woodlands",
        "related": ["linkedin-ads-b2b-houston", "property-management-company-marketing-houston", "b2b-marketing-houston-energy-industrial"],
        "sections": [
            (None, f"""<p>10.6% versus 32.8%. Those are the total office vacancy rates for The Woodlands and for West Loop/Galleria in the third quarter of 2026, per {SRC['lee_off']}. Same metro, same quarter, and a completely different marketing job.</p>
<p><b>The short answer:</b> Houston brokers and landlords fill space by matching the channel to the submarket. List every availability on LoopNet, Crexi and CoStar, build a fast property website for each building, run LinkedIn and email to tenant-rep brokers and decision-makers, shoot drone and walkthrough video, and keep every ad inside TREC’s rules on broker names and the IABS notice.</p>
<!--fig:vacancy-->
<p>The rest of this guide goes property type by property type, then channel by channel, with the TREC rules that trip up commercial teams and a 90-day plan for a new listing in Houston or The Woodlands.</p>"""),

            ("Houston office, industrial and retail: where the space is in 2026", f"""<p>Start with the market, because it decides how hard your marketing has to work.</p>
<p><b>Office is the hard one.</b> Houston’s overall office vacancy sat at 24.0% total (22.9% direct) in Q3 2026, with about 4.85 million square feet of sublease space on the market, per {SRC['lee_off']}. Newmark put it at 25.6% and called year-to-date leasing the weakest nine months since 2009, per {SRC['newmark']}. CBRE counted leasing 53% below the same quarter of 2025, per {SRC['cbre_off']}. Different brokerages measure differently, so don’t mix their numbers in one pitch deck. The direction is the same in all three.</p>
<p>The spread between submarkets is the useful part. The Woodlands (10.6% total) and Katy Freeway East (13.2%) are tight. CBD (26.3%), Westchase (27.5%), Greenway Plaza (27.4%) and West Loop/Galleria (32.8%) are not. A landlord in The Woodlands is marketing to a small pool of tenants who have few choices. A landlord in Westchase is competing with dozens of buildings and a stack of subleases, often at a discount.</p>
<p><b>Industrial is busy.</b> CBRE had Houston industrial vacancy at 6.3% in Q3 2026, with 7.2 million square feet absorbed in the quarter and 18.4 million under construction, per {SRC['cbre_ind']}. Lee & Associates had direct vacancy at 5.2%, ranging from 1.5% in the Far West (Katy, Brookshire, Waller) to 7.6% in the Southeast near the port, per {SRC['lee_ind']}. New spec buildings along the Grand Parkway and 290 are the ones that need marketing most, because they’re competing with each other.</p>
<p><b>Retail is tight and getting pricier.</b> Direct retail vacancy was 5.6% and average asking rent was $22.03 per square foot NNN, up 8.1% year over year, per {SRC['lee_ret']}. North Far Montgomery County, which covers The Woodlands, Spring and Conroe, was at 4.0% and absorbed 150,290 square feet in the quarter. Good retail space here leases through relationships and a sign on the pad site. Second-generation restaurant space and big boxes are where marketing earns its fee.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Houston submarket (Q3 2026)</th><th>Vacancy</th><th>What marketing has to do</th></tr></thead>
<tbody>
<tr><td>The Woodlands office</td><td>10.6% total</td><td>Reach the few tenants in market fast; most demand is already local</td></tr>
<tr><td>West Loop/Galleria office</td><td>32.8% total</td><td>Win the tour against dozens of options; amenities, spec suites, video</td></tr>
<tr><td>Westchase office</td><td>27.5% total</td><td>Compete with subleases on price and move-in speed</td></tr>
<tr><td>Far West industrial</td><td>1.5% direct</td><td>Mostly pre-leasing; investor and corporate site-selection audience</td></tr>
<tr><td>Southeast industrial</td><td>7.6% direct</td><td>Port and logistics users; specs (clear height, dock doors, yard) up front</td></tr>
<tr><td>North Far Montgomery County retail</td><td>4.0% direct</td><td>Pad sites and end caps go fast; sign and broker calls do most of the work</td></tr>
</tbody></table></div>
<p>Sources: {SRC['lee_off']}, {SRC['lee_ind']} and {SRC['lee_ret']}.</p>
<!--fig:mktstats-->
<!--fig:map-->"""),

            ("Tenant rep or landlord rep: who are you marketing to?", f"""<p>Commercial marketing goes wrong most often when a firm runs one plan for two different jobs.</p>
<p><b>Landlord rep</b> markets a building. The audience is tenant-rep brokers (who bring most deals), corporate real estate managers, and business owners whose lease is coming up. The goal is tours. Your assets are the property: the website, the flyer, the video, the specs.</p>
<p><b>Tenant rep</b> markets a person or a team. The audience is business owners, CFOs and COOs who sign a lease every five to ten years and have no idea who to call. The goal is trust well before the lease expires. Your assets are expertise: market reports, case studies of deals you’ve done, and a LinkedIn presence that shows you know the Energy Corridor from Greenspoint.</p>
<!--fig:repcompare-->
<p>Many Houston brokerages do both, which is fine. Just give each side its own messaging and its own budget line, so a slow listing doesn’t eat the tenant-rep pipeline.</p>"""),

            ("Which listing sites do Houston CRE brokers actually need?", f"""<p>Every availability should be on the big three: CoStar (where brokers and researchers look), LoopNet (where owner-users and smaller tenants search), and Crexi (growing fast for both leasing and investment sales). Leaving one out to save a subscription fee is a false economy on any listing worth more than a few thousand dollars a month in rent.</p>
<p>Listing sites reward completeness. A listing with 20 photos, a floor plan, a virtual tour link, the actual asking rent (or at least a range) and a direct phone number gets more inquiries than one with a single exterior shot and “call for pricing.” If ownership won’t publish rent, publish the operating expenses, the TI allowance range and the available date. Give people something to compare.</p>
<p>Write listing copy for the person scanning 40 of them. Lead with what makes this space different in one line: “Second-floor 4,800 SF spec suite, Woodlands Waterway views, move-in ready” beats “Excellent opportunity in a premier location.” Every listing in Houston claims a premier location.</p>
<p>Don’t forget Google. Larger buildings should have their own Google Business Profile (category “Office space rental agency” or “Commercial real estate agency” for the leasing office, as appropriate) with current photos, hours for the leasing office and a link to the property site. People search the building’s name before a tour.</p>"""),

            ("Property websites that get the tour", f"""<p>A single-property website is the best money a landlord spends on a multi-tenant building. Not a page on the brokerage site buried three clicks deep. Its own domain, or at least its own clean URL, that loads fast on a phone in a parking lot.</p>
<!--fig:propsite-->
<p>The pages that matter: availabilities with floor plans and rent ranges, an amenities page with real photos (the fitness center, the conference center, the café, the parking garage), a location page with drive times to the Hardy Toll Road, I-45, the Grand Parkway or wherever your tenants commute from, and a contact form that goes to a person who answers the same day.</p>
<p>A small detail that pays off: put a downloadable PDF flyer on every availability, and make the download a tracked event in Google Analytics. That tells you which suites people are actually interested in. Our guide to {L('/blog/track-form-submissions-phone-calls-ga4-google-ads/', 'tracking forms and calls in GA4')} covers the setup, and {L('/blog/landing-pages-101/', 'landing pages 101')} covers what makes a page convert.</p>"""),

            ("LinkedIn and email for tenant-rep brokers and decision-makers", f"""<p>Houston CRE runs on a few hundred tenant-rep brokers. If they don’t know your building has space, it doesn’t. The most reliable channel is still a short, specific email to brokers who work the submarket, sent when space comes available and again when something changes (a new spec suite, a rent adjustment, a renovated lobby).</p>
<p>Keep broker emails to a photo, three bullet points, the rent or range, the commission and a tour link. Brokers get dozens a week. The ones that say “6,200 SF, Katy Freeway East, [your rate], tour Thursday” get read. The ones with a paragraph about the owner’s vision don’t.</p>
<p>LinkedIn works for both sides. For landlord rep, a few posts a month on the building (before-and-after renovation photos, a new tenant moving in, a short video tour) keep it in front of brokers who follow you. For tenant rep, LinkedIn is the whole game: market commentary, short takes on what’s happening in the Energy Corridor or The Woodlands, and posts about deals you closed (with the client’s permission).</p>
<p>Paid LinkedIn can target job titles like CFO, COO, office manager and director of real estate at companies of a certain size in Greater Houston. It’s expensive per click compared with search, so use it for a specific campaign with a specific audience, like companies in a building whose major leases you know expire next year. Our {L('/blog/linkedin-ads-b2b-houston/', 'LinkedIn ads guide for Houston B2B')} has the setup and the budget math, and our broader {L('/blog/b2b-marketing-houston-energy-industrial/', 'B2B marketing guide for energy and industrial companies')} covers the industries that fill most Houston office and flex space.</p>
<p>Google Ads has a narrower role. Searches like “office space for lease The Woodlands,” “warehouse for lease Katy” and “retail space for rent Spring TX” are real, and they come mostly from small owner-users. That makes search worth a modest budget for small suites, flex and retail. Add negative keywords for <i>apartment</i>, <i>home</i>, <i>jobs</i>, <i>storage unit</i> and <i>virtual office</i> unless you sell those.</p>"""),

            ("Drone and video: what to shoot and the rules", f"""<p>Video is the cheapest way to make a building in a crowded submarket look different from the one across Westheimer. You need three pieces:</p>
<ul>
<li><b>An aerial of the site and surroundings.</b> Show the freeway access, the nearby restaurants, the proximity to The Woodlands Mall or the Energy Corridor, the truck court on an industrial site.</li>
<li><b>A 60- to 90-second walkthrough</b> of the best available suite, shot on a gimbal, with the rent and size on screen at the end.</li>
<li><b>Short vertical clips</b> (15 to 30 seconds) for LinkedIn and Instagram: the lobby, the view, the amenity floor.</li>
</ul>
<p>Commercial drone work needs a pilot with an FAA Part 107 remote pilot certificate, and much of Houston sits under controlled airspace around Bush Intercontinental, Hobby, Ellington and smaller airports like Conroe-North Houston Regional. Flights there need FAA authorization, usually through LAANC, per {SRC['faa']}. Ask any drone vendor for their certificate and insurance before they fly your property.</p>
<p>Budget is wide. Our {L('/blog/video-production-cost-houston/', 'Houston video production cost guide')} breaks down what a shoot like this typically costs. One tip: shoot in the morning outside summer, or right after a cool front. Houston’s haze in August makes every skyline look tired.</p>
"""),

            ("What does TREC require in commercial real estate ads?", f"""<p>TREC’s advertising rules apply to commercial license holders the same way they apply to residential agents, per {SRC['trec']}. The ones commercial teams miss most:</p>
<ul>
<li><b>Broker name size.</b> The broker’s name (or registered assumed name) must be at least half the size of the largest contact information for any sales agent, associated broker or team in the ad (Rule 535.155). That includes signs, flyers, LinkedIn graphics and email signatures. On a logo, it’s the broker’s name that has to meet the half-size rule, not the whole logo.</li>
<li><b>Sales agent label.</b> Sales agents must make clear they’re not the broker, for example by putting “sales agent” next to their name. “REALTOR” or “agent” alone isn’t enough.</li>
<li><b>Team names.</b> Team names must end in “team” or “group,” can’t use words like “company” or “associates,” and must be registered with TREC before you advertise with them (Rule 535.154).</li>
<li><b>IABS link.</b> Your website’s homepage needs a readily noticeable link to the Information About Brokerage Services form, labeled “Texas Real Estate Commission Information About Brokerage Services” in at least 10-point font or “TREC Information About Brokerage Services” in at least 12-point font, per {SRC['iabs']}. A property website that a license holder publishes should have it too.</li>
<li><b>“Just leased” posts.</b> Only post a deal you actually participated in. Reposting a competitor’s lease announcement as if it were yours is a misleading ad.</li>
</ul>
<!--fig:trec-->
<p>This isn’t legal advice, and TREC updates its rules. Have your broker of record review templates once, then reuse them, so every new flyer doesn’t become a compliance question.</p>"""),

            ("A 90-day plan for a new Houston listing", f"""<p>Here’s how we’d run a new office or flex listing in a competitive Houston submarket. Smaller retail and tight markets like The Woodlands need less paid media and more phone calls.</p>
<!--fig:plan-->
<p>Track a short list each week: listing views and inquiries by site, property site visits and flyer downloads, broker email opens and replies, tours booked, and proposals issued. Tours per month is the number ownership cares about, so put it at the top of every report. If views are high and tours are low, the problem is usually price, photos or follow-up speed. Our post on {L('/blog/speed-to-lead-response-time-follow-up-crm/', 'speed to lead')} is about service businesses, but the lesson holds for leasing inquiries: an answer within the hour wins.</p>"""),

            ("Mistakes we see in commercial real estate marketing", f"""<p><b>One flyer, no website.</b> A PDF attached to an email can’t be found on Google, can’t be tracked and can’t be updated without resending.</p>
<p><b>Hiding the rent.</b> Some ownership groups have good reasons. Most don’t. Tenants filter by budget, and “call for pricing” sends them to the next listing.</p>
<p><b>Stock photos.</b> Tenants tour the real building. Show it, including the parking garage and the restrooms.</p>
<p><b>Ignoring hurricane and freeze questions.</b> After Beryl and Winter Storm Uri, Houston tenants ask about generators, flood history and how the building held up. Put backup power, elevation and flood-zone information on the property site if the answers are good.</p>
<p><b>Marketing the owner instead of the space.</b> Your investment strategy matters to investors. Tenants want to know if their team will like coming to work there.</p>
<p>For commercial property managers, our {L('/blog/property-management-company-marketing-houston/', 'property management marketing guide')} covers the owner-acquisition side, and our {L('/blog/houston-growth-corridors-new-customers-2027/', 'Houston growth corridors post')} looks at where population and new rooftops are heading, which drives retail demand.</p>
<p>Our {L('/services/web-design-seo-pr/', 'web design team')} builds property sites and our {L('/services/paid-social-advertising/', 'paid social team')} runs LinkedIn and Meta campaigns for B2B audiences. If you’d like a senior strategist to build a plan around your listings and your submarket, <a href="/contact/">get in touch</a>.</p>"""),
        ],
        "faq": [
            ("How much does it cost to market a commercial property in Houston?",
             "It depends on size and submarket. A small retail or flex listing in a tight market may need only listing-site subscriptions, good photos and broker emails. A large office building in a high-vacancy submarket like Westchase or the Galleria often justifies a property website, drone and walkthrough video, LinkedIn campaigns and broker events. In our experience the budget should scale with the rent at stake and how many competing buildings there are."),
            ("Is LoopNet or Crexi better for Houston commercial listings?",
             "Use both, plus CoStar. LoopNet reaches many owner-users and small tenants, Crexi has grown quickly for both leasing and investment sales, and CoStar is where brokers and researchers look. The cost of missing a tenant who searches only one of them is usually higher than the subscription. Whichever you use, a complete listing with photos, a floor plan and a rent range matters more than the platform."),
            ("Do commercial real estate agents in Texas need the IABS link on their website?",
             "Yes. TREC requires license holders to put a readily noticeable link to the Information About Brokerage Services form on their website homepage. The link must be labeled Texas Real Estate Commission Information About Brokerage Services in at least 10-point font, or TREC Information About Brokerage Services in at least 12-point font. Check TREC's current rules before you launch a new site or property website."),
            ("Do I need a licensed drone pilot to film my commercial building in Houston?",
             "Yes, if the footage is for business use. The pilot needs an FAA Part 107 remote pilot certificate, and much of Houston is controlled airspace near Bush Intercontinental, Hobby and other airports, so flights there require FAA authorization, usually through LAANC. Ask your vendor for proof of certification and insurance before they fly. Shooting outside the summer haze also gives much better aerials."),
            ("Should a commercial landlord run Google Ads for office space in The Woodlands?",
             "For small suites, executive suites, flex and retail, a modest search budget can work, because owner-users do search phrases like office space for lease The Woodlands. For large blocks of space, most tenants come through brokers, so broker outreach and a strong property website matter more. Use negative keywords like apartment, jobs and virtual office to keep spending on the right people."),
        ],
        "figures": {
            "vacancy": {
                "type": "bars",
                "title": "Houston office vacancy by submarket, Q3 2026",
                "sub": "Total vacancy, including sublease",
                "items": [["The Woodlands", 10.6, "10.6%"], ["Katy Freeway East", 13.2, "13.2%"], ["Houston overall", 24.0, "24.0%"], ["CBD", 26.3, "26.3%"], ["Greenway Plaza", 27.4, "27.4%"], ["Westchase", 27.5, "27.5%"], ["West Loop/Galleria", 32.8, "32.8%"]],
                "highlight": [0, 6],
                "note": "Source: Lee & Associates, Greater Houston Office Market Report Q3 2026",
                "alt": "Bar chart of Q3 2026 office vacancy by submarket in Houston, with The Woodlands lowest and the Galleria highest",
                "caption": f"From {SRC['lee_off']}. Other brokerages measure slightly differently.",
            },
            "map": {
                "type": "map",
                "title": "Where Houston’s tight and loose submarkets sit",
                "sub": "Office, industrial and retail areas mentioned in this guide",
                "highlight": ["The Woodlands", "Katy", "Galleria", "Memorial", "Spring", "Conroe", "Baytown"],
                "alt": "Map of Greater Houston showing The Woodlands, Katy, the Galleria and other commercial real estate submarkets",
                "caption": "The Woodlands and Far West industrial run tight; the Galleria and Westchase office markets have the most space to fill.",
            },
            "repcompare": {
                "type": "compare",
                "title": "Landlord rep vs. tenant rep marketing",
                "left": {"title": "Landlord rep", "items": ["Markets a building", "Audience: tenant-rep brokers first", "Goal: tours this quarter", "Assets: site, flyer, video, specs", "Channels: listing sites, broker email"]},
                "right": {"title": "Tenant rep", "items": ["Markets a person or team", "Audience: owners, CFOs, COOs", "Goal: trust before the lease is up", "Assets: market reports, deal stories", "Channels: LinkedIn, referrals, search"]},
                "alt": "Comparison of landlord rep and tenant rep commercial real estate marketing in Houston and The Woodlands",
                "caption": "Two jobs, two plans. Firms that do both should budget them separately.",
            },
            "propsite": {
                "type": "checklist",
                "title": "What a property website needs",
                "sub": "For a multi-tenant office, flex or retail building",
                "items": ["Availabilities with floor plans and rent ranges", "Real photos of amenities and parking", "Drive times to I-45, Grand Parkway or 290", "Walkthrough and aerial video", "Tracked PDF flyer download per suite", "Contact form answered the same day", "TREC IABS link if a license holder publishes it", "Loads in under three seconds on a phone"],
                "alt": "Checklist for a commercial property website for a Houston or The Woodlands office or retail building",
                "caption": "One building, one site. It’s the asset every other channel points to.",
            },
            "mktstats": {
                "type": "stats",
                "title": "Houston industrial and retail in Q3 2026",
                "stats": [["6.3%", "industrial vacancy (CBRE)"], ["18.4M", "SF of industrial under construction"], ["5.6%", "direct retail vacancy (Lee)"], ["$22.03", "retail asking rent per SF, NNN"]],
                "note": "Sources: CBRE Houston industrial figures Q3 2026; Lee & Associates Houston retail Q3 2026",
                "alt": "Stats on Houston industrial and retail vacancy and rents relevant to commercial real estate marketing in Houston",
                "caption": f"From {SRC['cbre_ind']} and {SRC['lee_ret']}. New spec industrial competes with itself, which is where video earns its keep.",
            },
            "trec": {
                "type": "steps",
                "title": "TREC check before any CRE ad goes out",
                "sub": "Applies to signs, flyers, emails, social posts and websites",
                "steps": [["Broker name", "At least half the size of the largest agent or team contact info"], ["Agent label", "“Sales agent” next to the name, not just REALTOR"], ["Team name", "Ends in team or group and is registered with TREC"], ["IABS link", "On the homepage, labeled and sized per Rule 531.20"], ["Deal claims", "Only “just leased” what you took part in"]],
                "note": "Summary of TREC’s advertising FAQ; not legal advice",
                "alt": "Steps to check commercial real estate ads against TREC advertising rules in Houston and The Woodlands",
                "caption": f"Based on {SRC['trec']}.",
            },
            "plan": {
                "type": "funnel",
                "title": "90-day plan for a new listing",
                "stages": [["Week 1: shoot and list", "Days 1-7"], ["Weeks 2-3: site, broker email", "Days 8-21"], ["Month 2: LinkedIn, broker event", "Days 22-60"], ["Month 3: review rent, refresh", "Days 61-90"]],
                "note": "Illustrative example",
                "alt": "Funnel showing a 90-day marketing plan for a new commercial real estate listing in Houston",
                "caption": "Tours per month is the number that decides whether the plan or the price needs to change.",
            },
        },
    },
    # ------------------------------------------------------------------ post 2: architecture and engineering
    {
        "slug": "architecture-engineering-firm-marketing-houston",
        "title": "Marketing for Architecture and Engineering Firms in Houston: Win Better Projects",
        "seo_title": "Architecture & Engineering Firm Marketing in Houston",
        "desc": "A Houston marketing playbook for architecture and engineering firms: public RFQs, TBAE and TBPELS ad rules, project pages, LinkedIn, SMPS, awards and SEO.",
        "category": "Strategy",
        "icons": ["LinkedIn", "Google", "Search Console"],
        "art": "b4",
        "hero": "layout",
        "hero_alt": "Illustration of a building layout for architecture and engineering firm marketing in Houston and The Woodlands",
        "related": ["linkedin-ads-b2b-houston", "get-press-coverage-houston-the-woodlands", "b2b-marketing-houston-energy-industrial"],
        "sections": [
            (None, f"""<p>Our verdict, up front: most Houston architecture and engineering firms don’t have a lead problem. They have a proof problem. Their best work is buried in a PDF statement of qualifications, their website hasn’t changed since the last principal retired, and the shortlist goes to the firm whose project pages answered the selection committee’s questions first.</p>
<p><b>The short answer:</b> A/E firms in Houston win better projects by tracking public RFQs early, building a detailed project page for every relevant job, keeping principals visible on LinkedIn and in groups like SMPS Houston and AIA Houston, entering awards that matter to their clients, and staying inside TBAE and TBPELS advertising rules.</p>
<!--fig:pipeline-->
<p>Below: how public selection works in Texas, what the licensing boards say about advertising, how to build project pages and case studies, and a 90-day plan.</p>"""),

            ("How do architecture firms get public projects in Texas?", f"""<p>Through qualifications, not price. Under {SRC['pspa']}, a Texas governmental entity buying architectural, engineering or land surveying services first picks the most highly qualified provider based on demonstrated competence and qualifications, then tries to negotiate a fair price. If that negotiation fails, it moves to the next most qualified firm. TxDOT describes its own process the same way, per {SRC['qbs']}.</p>
<p>That has a big marketing consequence. Your SOQ, your project sheets, your references and your interview are the sales process. And everything a committee member finds when they search your firm’s name between the submittal and the shortlist either backs up the SOQ or quietly contradicts it.</p>
<p>Where to watch in the Houston area:</p>
<ul>
<li><b>State agencies:</b> the Electronic State Business Daily (ESBD) carries state solicitations. TxDOT posts its professional engineering procurement (PEPS) solicitations in the Euna Procurement eSET system, per {SRC['peps']}.</li>
<li><b>Cities and counties:</b> the City of Houston, Harris County, Montgomery County, Fort Bend County and suburban cities like Sugar Land, Pearland, Conroe and League City each post their own RFQs.</li>
<li><b>School districts and colleges:</b> Conroe, Katy, Cy-Fair, Klein, Fort Bend and Houston ISD, plus Lone Star College and the University of Houston system.</li>
<li><b>Special districts:</b> METRO, Port Houston, the Harris County Flood Control District, water districts and MUDs, and The Woodlands Township.</li>
</ul>
<p>Bond elections drive a lot of this work, and they don’t always pass. On Nov. 3, 2026, Cy-Fair ISD voters rejected all four bond propositions totaling $1.636 billion, per {SRC['cfisd']}. A firm that built its 2027 plan around one district’s bond is now rebuilding it. Spread the pipeline across agencies and private clients.</p>
<!--fig:map-->
<p>Two habits separate firms with high shortlist rates. First, they ask for a debrief after every loss. Most agencies will walk you through your scores if you ask politely, and the notes tell you exactly which part of the SOQ was weak: thin comparable projects, a project manager the committee didn’t know, or a schedule that looked optimistic. Second, they keep a living project database (role, size, budget, schedule, photos, client contact, permission status) so the SOQ team isn’t digging through old server folders at 11 p.m. the night before a submittal. That same database feeds the website, which is why we treat the two as one job.</p>"""),

            ("The Houston A/E pipeline: public vs. private work", f"""<p>Public RFQs are visible to everyone, which makes them competitive and slow. Private work (developers, hospital systems in the Texas Medical Center, energy companies, industrial owners along the Ship Channel, churches, private schools) moves through relationships and referrals. Most firms need both.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Client type</th><th>How they find firms</th><th>What your marketing must prove</th></tr></thead>
<tbody>
<tr><td>Cities, counties, ISDs</td><td>Public RFQ, SOQ, interview</td><td>Similar public projects, budgets met, local staff, HUB participation if required</td></tr>
<tr><td>TxDOT and state agencies</td><td>PEPS and ESBD solicitations, precertification</td><td>Category qualifications, key personnel, past TxDOT performance</td></tr>
<tr><td>Developers and builders</td><td>Referrals, repeat relationships, LinkedIn</td><td>Speed, entitlement experience, cost control on similar product types</td></tr>
<tr><td>Healthcare and institutional</td><td>Shortlists from owner’s reps and past work</td><td>Occupied-facility phasing, infection control, regulatory approvals</td></tr>
<tr><td>Industrial and energy</td><td>Vendor qualification, MSAs, referrals</td><td>Safety record, discipline depth, plant and pipeline experience</td></tr>
</tbody></table></div>
<p>Notice how much of the right-hand column depends on specific, findable project evidence. That’s what your website and LinkedIn should be built around. Our {L('/blog/b2b-marketing-houston-energy-industrial/', 'B2B marketing guide for Houston energy and industrial companies')} goes deeper on selling to plant owners and operators.</p>
<!--fig:clientmix-->"""),

            ("TBAE and TBPELS advertising rules, in plain language", f"""<p>Both licensing boards keep their advertising rules short, and both come down to honesty. They still catch firms out.</p>
<p><b>Architects (TBAE).</b> Only registered architects may describe themselves with any form of the words “architect” or “architecture,” and a firm may use those words in its name or to describe its services only if it employs or associates with at least one registered architect who supervises the architectural work, per {SRC['tbae123']}. And an architect may not advertise in a false, misleading or deceptive way, per {SRC['tbae144']}. In practice: a design-build firm or drafting service without a registered architect shouldn’t say “architecture” on its website or Google Business Profile, and someone in the Architectural Experience Program can use “architectural intern,” not “architect.”</p>
<p><b>Engineers (TBPELS).</b> Engineers may not solicit work through false or misleading advertising, and may not give or offer a commission, gift, favor or gratuity to induce specific engineering work, per {SRC['pels63']}. Firm names are covered separately in {SRC['pels71']}, and {SRC['pels79']} ties engineers to the qualifications-based selection rules above, so a fee quote in response to a public RFQ is a problem for the engineer as well as the agency.</p>
<p>Where marketing gets firms in trouble:</p>
<ul>
<li><b>Project credit.</b> Showing a project you worked on at a previous firm without saying so, or implying your firm was architect of record when you did one discipline. Say exactly what you did: “structural engineer of record,” “MEP design,” “design architect in association with...”</li>
<li><b>Staff titles.</b> Listing unlicensed staff as “architect” or “engineer” on the team page or in LinkedIn headlines.</li>
<li><b>Images.</b> Using renderings or photos you don’t have the rights to, or a photographer’s images without credit if the license requires it.</li>
<li><b>Client gifts.</b> Event tickets and dinners for public clients can run into both TBPELS rules and the agency’s own ethics policies. Ask before you invite.</li>
</ul>
<!--fig:rules-->
<p>This isn’t legal advice, and both boards update their rules. Have a principal check the website, the SOQ boilerplate and team bios once a year.</p>"""),

            ("Project pages and case studies that win shortlists", f"""<p>The project page is the most important page on an A/E website, and most are a hero photo and two sentences. A selection committee member reading it wants answers to the questions they’ll score you on.</p>
<!--fig:projectpage-->
<p>Write each one like a short case study. Name the client (with permission) and the project type. State your role precisely. Give the size, the budget and the schedule, and say whether you hit them. Describe one real problem and how you solved it: the Harvey-era flood elevation requirement on a Meyerland renovation, phasing a school renovation in Katy around the school year, designing an industrial building in Baytown for hurricane wind loads. Add a client quote only if it’s real and you have permission to use it.</p>
<p>Then tag projects by market and service so a visitor can filter to “K-12 in Montgomery County” or “municipal water and wastewater.” Committees often look for two or three comparable projects. Make them easy to find.</p>
<p>Photos matter more here than in almost any other industry. Pay for professional architectural photography on your best projects, and keep the license terms on file. Our guide to {L('/blog/website-copy-that-sells/', 'website copy that sells')} covers the writing; the structure above covers what to say.</p>"""),

            ("LinkedIn, SMPS and AIA Houston: being known before the RFQ drops", f"""<p>The firms that win often had a relationship with the client before the RFQ was posted. That doesn’t mean lobbying. It means the facilities director already knew your project manager from a panel, a lunch or a site tour.</p>
<p><b>LinkedIn</b> is where Houston owners, developers and agency staff actually see A/E firms between projects. Post project milestones (groundbreakings, topping outs, ribbon cuttings), short explanations of a technical solution, and people: new hires, licenses earned, a principal speaking at an event. Principals and project managers should post too; personal accounts get far more reach than company pages. Our {L('/blog/linkedin-ads-b2b-houston/', 'LinkedIn ads guide')} covers paid campaigns if you want to target facility directors at hospital systems or ISD bond program staff.</p>
<p><b>SMPS Houston</b>, the local chapter of the Society for Marketing Professional Services, runs programs on the region’s development outlook and agency pipelines, per {SRC['smps']}. It’s where A/E marketers and business developers meet owners and agency speakers. <b>AIA Houston</b> runs programs, continuing education and the annual Design Awards. ACEC Texas, ASCE’s Texas Section and the Houston chapters of ULI and CREW are worth a look depending on your clients. Our post on {L('/blog/chambers-networking-groups-the-woodlands-houston/', 'chambers and networking groups')} covers how to pick which ones to join.</p>
<p>Show up consistently in one or two groups instead of occasionally in six. Volunteer for a committee. Present a project. The goal is for an owner to think of your firm when their board approves a project.</p>"""),

            ("Awards and press: which ones matter", f"""<p>Awards help when the client cares about them. A design award impresses a university or a museum board. A municipal water district cares more about an ACEC engineering excellence award or a safety record.</p>
<p>For Houston architects, the local and state programs are the obvious targets: {SRC['aiah']} accepts entries in several categories, and the {SRC['txa']} runs the statewide Honor Awards. Engineering firms have ACEC Texas’s Engineering Excellence Awards and national programs by discipline.</p>
<p>Then use the award. Put it on the project page, post it on LinkedIn with photos and the client tagged, mention it in the next relevant SOQ, and pitch it to the Houston Business Journal, the Houston Chronicle’s real estate coverage, Community Impact (for suburban public projects) and trade outlets. Our guide on {L('/blog/get-press-coverage-houston-the-woodlands/', 'getting press coverage in Houston and The Woodlands')} walks through how to pitch local reporters without wasting their time.</p>
<!--fig:awardstats-->"""),

            ("SEO for niche A/E services in Houston", f"""<p>Nobody searches “architect” and hires the first result for a $40 million school. But specific searches do bring real projects, especially from private owners: “MEP engineering firm Houston,” “structural engineer for foundation repair Spring TX,” “church architect Houston,” “civil engineer for commercial site plan Conroe,” “industrial architect Pasadena TX.”</p>
<p>The fix is service pages that match how clients describe their problem. One page per service and market, with the projects that prove it, the licensed professionals who lead it, and the Houston-area cities you work in. A page titled “Healthcare Architecture” with three paragraphs and no projects won’t rank. A page titled “Medical office and outpatient clinic architecture in Houston” with eight project examples, a phasing explanation and a principal’s bio often will.</p>
<p>Keep a Google Business Profile for each real office (The Woodlands, Downtown, Sugar Land, wherever you have staff), with the right primary category (“Architect,” “Civil engineer,” “Structural engineer” and so on), project photos and reviews from clients who are willing. Watch Search Console for the queries that bring impressions to your project pages, and write the missing pages. Our posts on {L('/blog/blogging-for-local-seo/', 'blogging for local SEO')} and {L('/blog/show-up-in-chatgpt-ai-search-aeo/', 'showing up in ChatGPT and AI search')} cover the content side, since owners increasingly ask AI tools for a shortlist.</p>"""),

            ("A 90-day marketing plan for a Houston A/E firm", f"""<p>Here’s the order we’d work in for a 20- to 80-person firm with a dated website and no full-time marketer.</p>
<!--fig:plan-->
<p>Measure what matters to principals: RFQs pursued and shortlisted, the shortlist rate, interviews won, and private-sector inquiries by source. Website traffic is a supporting number. A firm that goes from a 25% shortlist rate to 40% has changed its year, whatever Google Analytics says.</p>"""),

            ("Mistakes we see A/E firms make", f"""<p><b>Marketing only when the backlog is thin.</b> Relationships take a year or two to pay off. Starting when work dries up is too late.</p>
<p><b>Project pages without roles.</b> Committees notice when three firms claim the same project. State your scope.</p>
<p><b>The website written by and for designers.</b> Facilities directors and city engineers want schedules, budgets and how you handled the hard part. Save the design theory for awards submittals.</p>
<p><b>Principals who won’t be seen.</b> The firm’s reputation lives with its people. If nobody posts, presents or writes, the firm is invisible between RFQs.</p>
<p><b>Ignoring the boards.</b> A drafting firm calling itself “architecture,” or a team page listing EITs as “engineers,” is an avoidable complaint.</p>
<p>Our {L('/services/web-design-seo-pr/', 'web design, SEO and PR team')} builds A/E websites and project libraries, and our {L('/services/creative-branding/', 'creative and branding team')} handles SOQ design and photography direction. If you want a senior strategist to build a plan around your markets, your pipeline and your best work, <a href="/contact/">get in touch</a>.</p>"""),
        ],
        "faq": [
            ("Can architecture firms compete on price for public projects in Texas?",
             "Not at the selection stage. Texas Government Code 2254.004 requires governmental entities to select architects, engineers and surveyors based on demonstrated competence and qualifications first, then negotiate a fair and reasonable fee with the top-ranked firm. If they cannot agree, the entity moves to the next firm. That makes your statement of qualifications, project examples, references and interview the real sales tools."),
            ("Can a design-build company call itself an architecture firm in Texas?",
             "Only if it qualifies under Texas Board of Architectural Examiners rules. A business may use forms of the words architect or architecture in its name or to describe its services if it employs or associates with at least one registered architect who supervises the architectural work. Otherwise it should avoid those words on its website, signage, Google Business Profile and proposals."),
            ("Where do I find Houston city and county RFQs for engineering services?",
             "Check the procurement pages for the City of Houston, Harris County, Montgomery County and Fort Bend County, plus suburban cities and school districts you want to work with. State agency solicitations appear on the Electronic State Business Daily, and TxDOT posts its professional engineering procurements in the Euna Procurement eSET system. Many firms also use paid bid-tracking services to catch smaller agencies and MUDs."),
            ("Is LinkedIn worth it for engineering firms in Houston?",
             "Usually yes, mostly through organic posts by principals and project managers rather than paid ads. Facility directors, developers and agency staff in Houston use LinkedIn to see what firms are working on between projects. Paid campaigns can work for a defined audience, such as hospital facilities leaders or school bond program staff, but they cost more per click than search ads, so set a specific goal first."),
            ("How many projects should be on an architecture firm's website?",
             "Enough to show two or three strong examples in every market and service you pursue. For most firms that means 20 to 60 detailed project pages, tagged by market and service so visitors can filter. Each page should state your role, size, budget, schedule and the problem you solved. A dozen detailed pages beat a hundred thumbnails with no explanation."),
        ],
        "figures": {
            "pipeline": {
                "type": "funnel",
                "title": "How a public A/E project is won",
                "stages": [["Relationship before RFQ", "Months ahead"], ["RFQ posted, SOQ submitted", "2-4 weeks"], ["Shortlist and interview", "Scored on proof"], ["Fee negotiated", "Top-ranked firm"]],
                "note": "Typical Texas qualifications-based selection sequence",
                "alt": "Funnel showing how architecture and engineering firms win public projects in Houston through qualifications-based selection",
                "caption": "Price comes last in Texas public selection. Proof comes first.",
            },
            "clientmix": {
                "type": "bars",
                "title": "Sample A/E pipeline by client type",
                "sub": "Share of active pursuits for a mid-size Houston firm",
                "items": [["Cities and counties", 30, "30%"], ["School districts", 20, "20%"], ["Private developers", 25, "25%"], ["Healthcare and institutional", 15, "15%"], ["Industrial and energy", 10, "10%"]],
                "highlight": [2],
                "note": "Illustrative example",
                "alt": "Bar chart of an example architecture and engineering firm pipeline by client type in Houston and The Woodlands",
                "caption": "No single bond program should carry the year.",
            },
            "map": {
                "type": "map",
                "title": "Public A/E work across Greater Houston",
                "sub": "Counties, cities and districts that post RFQs regularly",
                "highlight": ["The Woodlands", "Conroe", "Katy", "Cypress", "Sugar Land", "Pearland", "League City", "Baytown"],
                "alt": "Map of Greater Houston cities where architecture and engineering firms pursue public RFQs, including The Woodlands and Katy",
                "caption": "Every city, county, ISD and special district runs its own procurement. Track the ones that fit your work.",
            },
            "rules": {
                "type": "compare",
                "title": "Board-safe vs. risky A/E marketing",
                "left": {"title": "Risky", "items": ["“Architecture” with no registered architect", "Old-firm projects shown as yours", "Unlicensed staff titled “engineer”", "Gifts to win specific work", "Fee quotes in a public RFQ response"]},
                "right": {"title": "Board-safe", "items": ["Registered architect supervises the work", "Exact role stated on every project", "“Architectural intern,” “EIT” titles", "Education and events within agency ethics rules", "Qualifications first, fee after selection"]},
                "alt": "Comparison of risky and compliant marketing for architecture and engineering firms under Texas TBAE and TBPELS rules in Houston",
                "caption": f"Based on {SRC['tbae123']}, {SRC['tbae144']} and {SRC['pels63']}. Not legal advice.",
            },
            "projectpage": {
                "type": "checklist",
                "title": "What every project page should show",
                "sub": "Written for a selection committee",
                "items": ["Client and project type", "Your exact role and disciplines", "Size, budget and schedule, and whether you hit them", "One real problem and how you solved it", "Professional photos with license on file", "Licensed professionals who led it", "Market and service tags for filtering", "Real client quote, with permission"],
                "alt": "Checklist for architecture and engineering project pages and case studies for firms in Houston and The Woodlands",
                "caption": "Committees look for two or three comparable projects. Make them easy to find.",
            },
            "awardstats": {
                "type": "stats",
                "title": "Context for Houston A/E marketing",
                "stats": [["2254", "Texas Gov’t Code chapter requiring selection by qualifications"], ["$1.636B", "Cy-Fair ISD bond rejected Nov. 3, 2026"], ["1", "registered architect needed to call a firm “architecture”"]],
                "note": "Sources: Texas Government Code; Click2Houston; 22 TAC 1.123",
                "alt": "Stats on qualifications-based selection, a failed bond and TBAE naming rules for architecture firm marketing in Houston",
                "caption": f"From {SRC['pspa']}, {SRC['cfisd']} and {SRC['tbae123']}.",
            },
            "plan": {
                "type": "steps",
                "title": "First 90 days",
                "sub": "For a 20- to 80-person firm with a dated website",
                "steps": [["Days 1-15", "Audit project list, roles, photos; fix board-risky titles"], ["Days 16-45", "Build 15-20 detailed project pages and service pages"], ["Days 30-60", "Set up RFQ tracking; refresh SOQ templates"], ["Days 45-75", "Principals post weekly on LinkedIn; join one group"], ["Days 60-90", "Enter one award; pitch one project story to press"]],
                "note": "Illustrative example",
                "alt": "Steps in a 90-day marketing plan for an architecture or engineering firm in Houston and The Woodlands",
                "caption": "Website and project proof first. Everything else points to it.",
            },
        },
    },
    # ------------------------------------------------------------------ post 3: compounding pharmacy
    {
        "slug": "compounding-pharmacy-marketing-houston",
        "title": "Independent and Compounding Pharmacy Marketing in Houston",
        "seo_title": "Compounding Pharmacy Marketing in Houston",
        "desc": "Marketing an independent or compounding pharmacy in Houston: Texas pharmacy board ad rules, FDA limits, Google and Meta certification, prescriber outreach.",
        "category": "Local marketing",
        "icons": ["Google Business Profile", "Google Ads", "Meta"],
        "art": "b6",
        "hero": "medical",
        "hero_alt": "Illustration of medical icons for independent and compounding pharmacy marketing in Houston and The Woodlands",
        "related": ["hipaa-compliant-marketing-healthcare-houston", "medical-practice-marketing-houston", "weight-loss-clinic-marketing-houston-the-woodlands"],
        "sections": [
            (None, f"""<p>There’s a myth among independent pharmacy owners that you can’t advertise compounding at all. In Texas, you can. The state rule says a pharmacy may advertise and promote that it provides non-sterile compounding services and may name specific drug products and classes of drugs, per {SRC['tsbp131']}. What you can’t do is make false or misleading claims, and since 2025 the FDA has been very clear about which GLP-1 claims it considers misleading.</p>
<p><b>The short answer:</b> Houston independent and compounding pharmacies grow by owning local search (Google Business Profile, reviews, service pages), building relationships with prescribers in the Texas Medical Center, The Woodlands and the suburbs, and running paid ads only after getting Google’s certification and LegitScript where it’s required, while never implying a compounded drug is FDA-approved or the same as a brand.</p>
<!--fig:rules-->"""),

            ("What can a Texas pharmacy say in its ads?", f"""<p>More than most owners think, and less than some telehealth companies tried.</p>
<p><b>State rules.</b> The Texas Pharmacy Act limits how far the board can go: it may not adopt rules restricting advertising except to prohibit false, misleading or deceptive practices, and it can’t restrict the advertising medium, the size of an ad or the use of a trade name, per Sec. 554.054 of {SRC['tpa']}. Sec. 560.003 adds that a pharmacy not licensed in Texas may not advertise its services in the state. For compounding specifically, Rule 291.131 allows non-sterile compounders to advertise their compounding services and name specific products and drug classes, and it prohibits compounding what are essentially copies of commercially available products, except where a prescriber specifically orders a different strength or dosage form.</p>
<p><b>Federal rules.</b> Compounded drugs are not FDA-approved, which means the FDA doesn’t review their safety, effectiveness or quality before they’re sold, and they aren’t generics either, per {SRC['fda_mar']}. That single fact shapes almost every claim you can make.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Usually fine</th><th>Avoid</th></tr></thead>
<tbody>
<tr><td>“We compound custom medications prescribed by your doctor.”</td><td>“FDA-approved compounded semaglutide.”</td></tr>
<tr><td>“Dye-free, allergen-free and flavored formulations for patients who need them.”</td><td>“Same as Ozempic, for less.” or “Generic Wegovy.”</td></tr>
<tr><td>“Hormone, dermatology, pediatric and veterinary compounding.”</td><td>“Same active ingredient, same results as the brand.”</td></tr>
<tr><td>“Licensed by the Texas State Board of Pharmacy.”</td><td>Superlatives you can’t prove: “safest,” “best results in Houston.”</td></tr>
<tr><td>“Ask your prescriber whether a compounded option is right for you.”</td><td>Selling a mass-produced product as “personalized.”</td></tr>
</tbody></table></div>
<p>The right column comes straight from what the FDA has flagged. Its February 2026 announcement said companies can’t promote compounded GLP-1s as generic or equivalent to approved drugs, or claim the same active ingredient or the same clinical results, per {SRC['ajmc']}.</p>"""),

            ("GLP-1 compounding rules: what changed and what it means for your marketing", f"""<p>If your pharmacy compounded semaglutide or tirzepatide during the shortage, the rules have moved several times. Here’s the sequence we could verify.</p>
<!--fig:glp1-->
<p>The FDA declared the semaglutide shortage resolved on Feb. 21, 2025, and ended its enforcement discretion for 503A pharmacies on April 22, 2025, and for 503B outsourcing facilities on May 22, 2025, per {SRC['foley']}. Tirzepatide came off the shortage list earlier. In September 2025, the FDA sent more than 50 letters to telehealth platforms and clinics over compounded GLP-1 marketing, per {SRC['tt']}. On Feb. 6, 2026, it announced plans to restrict the GLP-1 ingredients used in mass-marketed compounded drugs, per {SRC['ajmc']}. On March 3, 2026, it sent 30 more warning letters to telehealth companies, flagging claims that a compounded product is the same as an approved one and branding that hides who actually compounds the drug, per {SRC['fda_mar']}. The FDA has also said salt forms of semaglutide can’t be used in compounding, per {SRC['venable']}.</p>
<p>What that means for a Houston pharmacy’s marketing:</p>
<ul>
<li><b>Stop running “compounded semaglutide” price ads to consumers.</b> Even where a patient-specific prescription makes compounding legitimate, a price-led consumer ad looks exactly like what the FDA is going after.</li>
<li><b>Audit your telehealth partners.</b> If a weight-loss brand sells your compounded product under its own name, the March 2026 letters say that can mislead patients about who the compounder is. Your name may end up in the conversation.</li>
<li><b>Market the service, not the molecule.</b> Talk about patient-specific compounding, allergies, dosage forms and pharmacist consultations. Let the prescriber decide on the drug.</li>
</ul>
<p>Weight-loss clinics in The Woodlands and Katy that prescribe GLP-1s face the same issues from the other side; our {L('/blog/weight-loss-clinic-marketing-houston-the-woodlands/', 'weight-loss clinic marketing guide')} covers their version. This area changes fast, so check the FDA’s current guidance and talk to a pharmacy attorney before you run anything about GLP-1s.</p>"""),

            ("Can a pharmacy run Google Ads and Meta ads?", f"""<p>Yes, with conditions. Most independent pharmacies can run brand and local ads without special certification, as long as the ads don’t promote prescription drugs or online dispensing. Once you want to bid on prescription drug terms or advertise online prescription services, the rules change.</p>
<p><b>Google.</b> Advertisers must be certified by Google to serve ads for prescription drug services, and some certifications require third-party accreditation from LegitScript, NABP or G2 first, per {SRC['g_rx']}. Apply in the Google Ads account itself (the policy says at the child account level, not the manager account), choose the certification that matches your business model, and submit one application per location group. Google says it errs on the side of caution with landing pages that look like they facilitate online prescribing or sales.</p>
<p><b>Meta.</b> Facebook and Instagram restrict ads for online pharmacies and prescription drugs to advertisers that meet Meta’s certification and permission requirements, per {SRC['meta_rx']}. In practice that means LegitScript certification for an online pharmacy.</p>
<p><b>LegitScript.</b> The application fee is $975 per website, with a $2,150 annual fee once approved, per {SRC['legit']}. Each domain needs its own application. LegitScript says its certification is recognized by Google, Meta, Microsoft and TikTok, among others.</p>
<!--fig:certcost-->
<p>Even without certification, a pharmacy can usually run search ads on its name and on non-drug services, like “compounding pharmacy near me,” “pharmacy that delivers in Spring TX,” “vaccines Kingwood” or “pet medication compounding Houston,” as long as the ad copy and landing page stay away from specific prescription drug names. Expect some ads to be limited or disapproved while Google’s reviewers decide. If an account gets restricted, our guide to {L('/blog/meta-ad-account-disabled-restricted-fix/', 'fixing a disabled Meta ad account')} covers the appeal process.</p>
<p>Negative keywords that save money for a local pharmacy: <i>jobs</i>, <i>technician</i>, <i>school</i>, <i>CVS</i>, <i>Walgreens</i>, <i>H-E-B</i> (unless you want competitor traffic), <i>wholesale</i>, <i>online cheap</i>, <i>no prescription</i>, <i>Ozempic</i>, <i>Wegovy</i>, <i>Mounjaro</i>, <i>Zepbound</i>.</p>"""),

            ("Local search is the main channel for an independent pharmacy", f"""<p>Most people choose a pharmacy by proximity, insurance and a recommendation. Google Maps decides the first, so your Business Profile matters more than any ad.</p>
<ul>
<li><b>Category.</b> “Pharmacy” as primary; add “Compounding pharmacy” if you compound, plus “Medical supply store” or “Vaccination service” only if they’re true.</li>
<li><b>Services and attributes.</b> List compounding types, delivery areas, drive-through, languages spoken, vaccines and medication synchronization.</li>
<li><b>Hours.</b> Keep them exact, with holiday hours set before each holiday. A wrong Sunday hour sends a parent with a sick kid to the CVS down the road and earns you a one-star review.</li>
<li><b>Reviews.</b> Ask every satisfied patient. Never ask about their medication in the request, and never mention a condition in your reply.</li>
<li><b>Posts.</b> Flu shot availability, hurricane-season refill reminders, holiday hours.</li>
</ul>
<p>Apple Maps matters too, especially for iPhone users asking Siri for “a pharmacy open now.” Claim the location in Apple Business Connect and keep hours and phone number matching Google exactly. Bing Places takes ten minutes and feeds some in-car and voice results.</p>
<p>Our guides to {L('/blog/rank-in-google-map-pack-houston/', 'ranking in the Google map pack')} and {L('/blog/complete-guide-google-reviews/', 'Google reviews')} cover both in detail.</p>
<p>Your website should have one page per real service: non-sterile compounding, sterile compounding if you have the facility and license, hormone therapy compounding, pediatric flavoring, veterinary compounding, delivery, immunizations, durable medical equipment. Explain what each is, who it’s for, how a prescription gets to you and what insurance covers. Write a Spanish version if your patients need it; our {L('/blog/hispanic-marketing-houston-spanish-ads-seo/', 'Hispanic marketing guide')} has the details. Watch your website’s tracking pixels too. Our {L('/blog/hipaa-compliant-marketing-healthcare-houston/', 'HIPAA-compliant marketing guide')} explains why a Meta pixel on a refill page is a bad idea.</p>
<!--fig:map-->"""),

            ("Prescriber outreach in the Texas Medical Center and The Woodlands", f"""<p>For a compounding pharmacy, prescribers are the real customers. One dermatologist, OB-GYN, pediatrician, veterinarian or hormone clinic who trusts you can send more prescriptions than a year of consumer ads.</p>
<p>The Texas Medical Center alone sees about 10 million patient encounters a year and employs more than 120,000 people, per {SRC['tmc']}. North of the city, The Woodlands has its own hospital cluster (Houston Methodist The Woodlands, Memorial Hermann The Woodlands, St. Luke’s Health) and a dense ring of specialty practices along I-45, Research Forest and the Grand Parkway. Sugar Land, Katy, Kingwood and Clear Lake each have their own.</p>
<!--fig:outreach-->
<p>What good outreach looks like:</p>
<ul>
<li><b>Pick specialties you’re actually good at.</b> Pediatric flavoring, dermatology bases, BHRT, veterinary, pain creams. Don’t pitch everything to everyone.</li>
<li><b>Bring something useful.</b> A one-page formulary of what you compound, turnaround times, delivery zones, how to e-prescribe to you, and a direct line to the compounding pharmacist.</li>
<li><b>Lunch-and-learns</b> where the pharmacist explains a formulation problem you solve. Clinic staff remember who made their afternoon easier.</li>
<li><b>Follow up on every first prescription.</b> A quick call to the office: received, filled, delivered, patient counseled.</li>
</ul>
<p>Watch the money. Paying prescribers or their staff for referrals, or giving them anything of value to steer prescriptions, can violate the federal Anti-Kickback Statute when federal health programs pay for the drugs, per {SRC['oig']}, and Texas has its own rules. Modest educational lunches are common; anything beyond that needs a lawyer’s review first. Our {L('/blog/medical-practice-marketing-houston/', 'medical practice marketing guide')} shows how practices themselves think about vendors.</p>"""),

            ("Budgets, tracking and a first-month plan", f"""<p>These ranges are from our experience across healthcare and local accounts, not a pharmacy benchmark. A single-location independent can do a lot with $1,500 to $4,000 a month: local SEO and content, review requests, a modest Google search campaign on brand and service terms, and printed materials for prescriber visits. Compounders adding a delivery area or a second location should expect more, plus the LegitScript fees above if they need certification.</p>
<!--fig:budget-->
<p>What to track: new patient transfers and new prescriptions by source (ask, and add it to the intake form), calls from the Business Profile, website forms, prescribers who sent a first script and prescribers who sent a second one. The second script is the one that tells you a relationship is real.</p>
<p>A first month we’d run:</p>
<ul>
<li><b>Week 1:</b> Fix the Business Profile, hours and categories. Audit ads and the website for anything implying FDA approval or brand sameness.</li>
<li><b>Week 2:</b> Write or rewrite service pages. Remove pixels from prescription pages. Start review requests.</li>
<li><b>Week 3:</b> Build the prescriber one-pager and a list of 30 target practices by specialty and area.</li>
<li><b>Week 4:</b> Launch a small brand and service search campaign; book the first four lunch-and-learns.</li>
</ul>
<p>One more Houston-specific job: plan for weather. When a hurricane enters the Gulf or a hard freeze is forecast, patients on maintenance medications try to refill early, and roads around Kingwood, Humble and Clear Lake can flood for days. Have a pre-written Business Profile post, a text message and a homepage banner ready that explain early-refill options, your storm hours and how delivery will work. It’s the kind of service people remember, and it costs nothing to prepare in May.</p>
<p>For refill reminders and texting patients, Texas has its own rules on top of federal ones; our {L('/blog/sms-marketing-small-business-texas-rules/', 'SMS marketing rules post')} covers consent.</p>"""),

            ("Mistakes we see in pharmacy marketing", f"""<p><b>Copying telehealth ads.</b> Before-and-after weight-loss photos and “same drug, lower price” headlines are what got companies warning letters.</p>
<p><b>Running a pixel on refill and transfer pages.</b> That can send health information to ad platforms.</p>
<p><b>Ignoring hurricane season.</b> Houston patients need early refills before storms and freezes. A short Business Profile post and a text reminder when a storm is in the Gulf are good service and good marketing.</p>
<p><b>Generic “we care about you” messaging.</b> Every pharmacy says it. Say something specific: same-day delivery in The Woodlands and Spring, a compounding pharmacist who answers the phone, a vet line.</p>
<p><b>Skipping certification and hoping.</b> Ads for prescription drugs without the right certification get disapproved, and repeated violations can restrict the whole account.</p>
<p>Our {L('/services/search-marketing/', 'search marketing team')} runs Google Ads and local SEO for healthcare businesses that need to stay inside platform rules. If you’d like a senior strategist to build a plan around your pharmacy, your prescribers and your neighborhood, <a href="/contact/">get in touch</a>.</p>"""),
        ],
        "faq": [
            ("Can a compounding pharmacy advertise compounded semaglutide in Texas?",
             "It is very risky. Texas rules let pharmacies advertise compounding services, but the FDA has said compounded GLP-1s cannot be promoted as generic, FDA-approved or the same as brand drugs, and it has sent dozens of warning letters over that kind of marketing. Semaglutide is no longer in shortage, so compounding it needs a legitimate patient-specific reason. Talk to a pharmacy attorney before running any GLP-1 ad."),
            ("Does a local pharmacy need LegitScript to run Google Ads?",
             "Not for every ad. A local pharmacy can often advertise its name, location and non-drug services without certification. To promote prescription drugs or online prescription services, Google requires its own certification, and some certifications require accreditation from LegitScript, NABP or G2 first. LegitScript charges a $975 application fee and $2,150 a year per website, according to its certification page."),
            ("How do compounding pharmacies get more prescribers in Houston?",
             "Pick a few specialties you serve well, such as dermatology, pediatrics, hormone therapy or veterinary medicine, and build a short list of practices in the Texas Medical Center, The Woodlands or your suburb. Bring a one-page formulary, turnaround times and a direct pharmacist line, offer educational lunch-and-learns, and follow up on every first prescription. Avoid anything that could look like paying for referrals."),
            ("Can I put a Facebook pixel on my pharmacy website?",
             "Be very careful. A pixel on pages about refills, transfers or specific medications can send health information to Meta, which raises HIPAA and privacy concerns and can conflict with platform policies. Many healthcare businesses keep pixels off any page tied to a patient's care and track conversions with privacy-safe methods instead. Have whoever handles your HIPAA compliance review the setup."),
            ("What Google Business Profile category should a compounding pharmacy use?",
             "Use Pharmacy as the primary category and add Compounding pharmacy as a secondary category if you compound. Add others, such as Vaccination service or Medical supply store, only if you really offer them. Then fill in services, delivery areas, languages and exact hours, including holiday hours, and ask satisfied patients for reviews without mentioning their medications or conditions."),
        ],
        "figures": {
            "rules": {
                "type": "stats",
                "title": "Four facts that shape pharmacy ads",
                "stats": [["291.131", "Texas rule allowing compounding ads"], ["Not FDA", "compounded drugs are not FDA-approved"], ["30", "FDA warning letters on March 3, 2026"], ["$975", "LegitScript application fee per site"]],
                "note": "Sources: 22 TAC 291.131; FDA; LegitScript",
                "alt": "Stats on Texas pharmacy advertising rules, FDA compounding limits and LegitScript fees for compounding pharmacies in Houston",
                "caption": f"From {SRC['tsbp131']}, {SRC['fda_mar']} and {SRC['legit']}.",
            },
            "glp1": {
                "type": "steps",
                "title": "Compounded GLP-1 rule changes",
                "sub": "Key dates for 503A pharmacies",
                "steps": [["Feb. 21, 2025", "FDA declares semaglutide shortage resolved"], ["April 22, 2025", "Enforcement discretion ends for 503A pharmacies"], ["Sept. 2025", "50+ letters to telehealth firms and clinics"], ["Feb. 6, 2026", "FDA plans GLP-1 ingredient limits, ad crackdown"], ["March 3, 2026", "30 more warning letters on sameness claims"]],
                "note": "Sources: Foley & Lardner; TechTarget; AJMC; FDA",
                "alt": "Timeline of FDA compounded GLP-1 rule changes affecting compounding pharmacy marketing in Houston and The Woodlands",
                "caption": "Check the FDA’s current guidance before any GLP-1 marketing; this has changed often.",
            },
            "certcost": {
                "type": "bars",
                "title": "LegitScript certification costs",
                "sub": "Per website, from LegitScript’s certification page",
                "items": [["Application fee", 975, "$975"], ["Annual certification", 2150, "$2,150"], ["Expedited review (optional)", 2500, "$2,500"], ["Probationary, per year", 3995, "$3,995"]],
                "highlight": [0, 1],
                "note": "Source: LegitScript Healthcare Certification page; each domain needs its own application",
                "alt": "Bar chart of LegitScript certification fees for online pharmacy ads relevant to pharmacies in Houston and The Woodlands",
                "caption": f"From {SRC['legit']}. Budget the first year at about $3,125 before any ad spend.",
            },
            "map": {
                "type": "map",
                "title": "Prescriber clusters around Houston",
                "sub": "Medical hubs worth a pharmacy’s outreach list",
                "highlight": ["The Woodlands", "Bellaire", "Sugar Land", "Katy", "Kingwood", "Clear Lake", "Memorial", "Cypress"],
                "alt": "Map of medical hubs in Greater Houston, including The Woodlands and the Texas Medical Center area, for pharmacy prescriber outreach",
                "caption": "The Texas Medical Center sits just east of Bellaire on this map. Each suburb has its own specialty cluster.",
            },
            "outreach": {
                "type": "funnel",
                "title": "Prescriber outreach funnel",
                "stages": [["30 target practices", "By specialty"], ["12 first visits", "One-pager, contact"], ["6 lunch-and-learns", "Pharmacist leads"], ["3 regular prescribers", "Second script sent"]],
                "note": "Illustrative example",
                "alt": "Funnel of prescriber outreach for a compounding pharmacy in Houston and The Woodlands",
                "caption": "Count prescribers who send a second script. That’s the relationship.",
            },
            "budget": {
                "type": "columns",
                "title": "Sample monthly budget split",
                "sub": "Single-location independent pharmacy, about $2,500 a month",
                "labels": ["Local SEO", "Search ads", "Reviews/SMS", "Prescriber", "Content"],
                "values": [30, 30, 10, 20, 10],
                "highlight": [0, 1],
                "y_label": "Percent",
                "note": "Illustrative example",
                "alt": "Column chart of a sample monthly marketing budget for an independent pharmacy in Houston and The Woodlands",
                "caption": "Local search and a small search campaign carry most single-location pharmacies.",
            },
        },
    },
]
