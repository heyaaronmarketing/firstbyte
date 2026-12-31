"""Batch 26 (module z_g): a buying guide to Spotify and podcast ads for Houston and The Woodlands businesses, and a
tiered guide to which local citations and directory listings still matter in 2027.

Research, audio post: Spotify Advertising's small-business self-serve tips page (Ads Manager starts at $250, daily or
lifetime budgets, bid caps; podcast ads only run alongside music ads in an Ads Manager campaign; reporting metrics);
Spotify's pricing page (auction, maximum bid or cost-per-result bidding); Spotify's location targeting help page (US:
country, state, city, postal code or DMA; IP-based); Spotify's targeting options help page (age, gender, location,
platform, one advanced option per ad set: interest, real-time context, genre, fan base); Spotify's podcast advertising
page (podcast category filtering, free voiceover and music); Spotify's audio ad specs (up to 30 seconds, no more than
65 words for :30, 100 words for :60, one HTTPS click URL, 600x600 companion image); Spotify Ad Analytics help on the
Spotify Pixel (page view, lead, add to cart, product view, checkout, purchase events); Edison Research Infinite Dial
2026 via Podnews (58% of Americans 12+ listened to a podcast in the last month, 45% weekly, 81% online audio
monthly); IAB/PwC 2025 podcast revenue of $2.86 billion via PPC Land; Libsyn Advertising's rate page (host-read $18-22
CPM for :30, $24-26 for :60, programmatic $12-15); Acast's cost guide (pre-recorded network $15-30, host-read $25-40,
city targeting raises CPM); Christoph Olivier Consulting's compilation of NHTSA media plans (Spotify audio $14.14 and
podcast $18.81 CPM in a 2024 federal plan); the FTC's Endorsement Guides FAQ (endorsements must reflect the honest
opinions and experience of the endorser). No Houston podcast is named because we couldn't verify current download
numbers or ad rates for any of them.

Research, citations post: Whitespark's 2026 Local Search Ranking Factors (published Nov. 6, 2025: citation signals
down about half a point for Maps; consistency on Google, Bing and Apple ranked #28, quantity of structured citations
#110; three of the top five AI search visibility factors are citation factors); BrightLocal's SEO Citations Study
(2018: top-3 businesses averaged 85 citations; 122,125 businesses; correlation not causation); BrightLocal's 2026 AI
directory sources study (Google Business Profile 28.63% of citations, Yelp 9.53%, Facebook 2.23%, TripAdvisor 1.79%,
OpenTable 1.18%, BBB 0.33%; Yelp in about 80% of ChatGPT answers); BrightLocal's data aggregators page (updated
November 2026: Data Axle, Foursquare, TransUnion Digital Business Profile formerly Neustar Localeze at $99 a year,
GPS Network, YP Network; Factual merged into Foursquare in 2020); Google's ranking help page (prominence includes how
many websites link to a business and reviews); Google Business Profile guidelines (real-world name, suite in address
line 2, service-area businesses hide address); Yext's help page on opting out (listings stay live, Yext stops sending
data, data may drift); Texas Secretary of State assumed-name FAQ (LLCs and corporations file with SOS, sole
proprietors with the county clerk; HB 3609, Sept. 1, 2019); The Woodlands Area Chamber, Greater Houston Partnership,
Fulshear Katy Area Chamber and BBB of Greater Houston and South Texas directories; Lone Star College's chamber list
(Greater Conroe/Lake Conroe, Greater Tomball, Magnolia, Lake Houston Area chambers). Whitespark's 2016 "cancel Yext"
case study was left out as too old.
"""

A = lambda url, name: f'<a href="{url}" target="_blank" rel="noopener">{name}</a>'  # noqa: E731

SRC = {
    # audio post
    "sptips": A("https://ads.spotify.com/en-US/news-and-insights/small-business-self-serve-ad-tips/", "Spotify’s small-business guide to Ads Manager"),
    "spprice": A("https://ads.spotify.com/pricing", "Spotify’s pricing page"),
    "sploc": A("https://ads.spotify.com/en-CA/help-center/location-targeting", "Spotify’s location targeting help page"),
    "sptarget": A("https://ads.spotify.com/en-GB/help-center/targeting-options", "Spotify’s targeting options page"),
    "sppod": A("https://ads.spotify.com/podcast-advertising-meta/", "Spotify’s podcast advertising page"),
    "spspecs": A("https://ads.spotify.com/ad-specs/audio-ad-specs/", "Spotify’s audio ad specs"),
    "sppixel": A("https://help.adanalytics.spotify.com/about-the-spotify-pixel", "Spotify’s help page on the Spotify Pixel"),
    "edison": A("https://podnews.net/press-release/infinite-dial-us-2026", "Edison Research’s Infinite Dial 2026"),
    "iab": A("https://ppc.land/podcasts-take-one-in-three-us-digital-audio-ad-dollars-triton-calculates/", "IAB and PwC figures reported by PPC Land"),
    "libsyn": A("https://advertising.libsyn.com/podcast-advertising-rates?id=119", "Libsyn Advertising’s rate page"),
    "acast": A("https://www.acast.com/news-and-insights/how-much-does-podcast-advertising-cost", "Acast’s podcast cost guide"),
    "nhtsa": A("https://christopholivierconsulting.com/spotify-ads-cost/", "a consultant’s compilation of federal media plans"),
    "ftc": A("https://www.ftc.gov/business-guidance/resources/ftcs-endorsement-guides-what-people-are-asking", "the FTC’s Endorsement Guides FAQ"),
    # citations post
    "ws": A("https://whitespark.ca/local-search-ranking-factors/", "Whitespark’s 2026 Local Search Ranking Factors"),
    "blcit": A("https://www.brightlocal.com/research/seo-citations-study/", "BrightLocal’s SEO Citations Study"),
    "blai": A("https://www.brightlocal.com/resources/ai-directory-sources/", "BrightLocal’s 2026 study of AI search sources"),
    "blagg": A("https://www.brightlocal.com/learn/local-seo/citations/data-aggregators/", "BrightLocal’s data aggregator guide"),
    "grank": A("https://support.google.com/business/answer/7091", "Google’s help page on local ranking"),
    "gguide": A("https://support.google.com/business/answer/3038177", "Google Business Profile guidelines"),
    "yext": A("https://help.yext.com/hc/en-us/articles/360030666932-What-Happens-After-Opting-Out-Listings-in-Yext", "Yext’s own help page"),
    "sos": A("https://www.sos.texas.gov/corp/namefilingsfaqs.shtml", "the Texas Secretary of State"),
    "twcc": A("https://business.woodlandschamber.org/list/member/the-woodlands-area-chamber-of-commerce-8814", "The Woodlands Area Chamber of Commerce directory"),
    "ghp": A("https://www.houston.org/membership/directory/subcategory/821", "Greater Houston Partnership member directory"),
    "katy": A("https://fulshearkatyareachamberofcommerce.growthzoneapp.com/directory/FindStartsWith?term=B", "Fulshear Katy Area Chamber directory"),
    "bbb": A("https://www.bbb.org/local-bbb/bbb-of-greater-houston-and-south-texas", "BBB of Greater Houston and South Texas"),
    "lsc": A("https://www.lonestar.edu/chambers-of-commerce.htm", "Lone Star College’s list of area chambers"),
}

L = lambda href, text: f'<a href="{href}">{text}</a>'  # noqa: E731

POSTS = [
    # ------------------------------------------------------------------ post 1: Spotify and podcast ads
    {
        "slug": "spotify-podcast-ads-local-business",
        "title": "Spotify and Podcast Ads for Local Businesses: How They Work and What They Cost",
        "seo_title": "Spotify and Podcast Ads for Local Businesses: Costs",
        "desc": "How Spotify and podcast ads work for Houston and The Woodlands businesses: the $250 minimum, ZIP targeting, host-read rates, a script template and tracking.",
        "category": "Paid ads",
        "icons": ["Google Analytics", "Google Ads", "Meta"],
        "art": "b3",
        "hero": "speech",
        "hero_alt": "Illustration of a speech bubble for Spotify and podcast ads for local businesses in Houston and The Woodlands",
        "related": ["radio-tv-advertising-cost-houston", "streaming-tv-ads-worth-it-small-business", "call-tracking-which-ads-make-phone-ring"],
        "sections": [
            (None, f"""<p>Our verdict first: Spotify and podcast ads are worth a test for a Houston or The Woodlands business that sells something people already think about, can be explained in 30 seconds, and has a way to tell whether listeners responded. They’re a poor first channel for anyone who hasn’t fixed their Google Business Profile and search ads yet.</p>
<p><b>The short answer:</b> Spotify’s self-serve Ads Manager starts at $250 per campaign, runs on an auction, and lets US advertisers target by state, city, ZIP code or DMA. Pre-produced podcast ads typically cost $15 to $30 per thousand plays; host-read spots on a single show run about $18 to $40 per thousand. Production can be free.</p>
<!--fig:numbers-->
<p>This is a buying guide. It covers what you’re actually buying on Spotify, how podcast sponsorships differ from the programmatic kind, what to pay, a script you can adapt, and how to measure a channel that rarely gets a click. Broadcast radio and TV rates live in our {L('/blog/radio-tv-advertising-cost-houston/', 'Houston radio and TV cost guide')}, so we won’t repeat them here.</p>"""),

            ("How do Spotify ads work for a local business?", f"""<p>Spotify sells ads two ways. Big brands buy through a sales rep or through programmatic platforms. Small businesses use Ads Manager, the self-serve tool, which starts at $250 and lets you set a daily or lifetime budget and a bid cap, per {SRC['sptips']}. Registration is free, and ads run on an auction where you choose a maximum bid or a cost-per-result strategy, according to {SRC['spprice']}.</p>
<p>Inside Ads Manager you can run three things a local business would care about:</p>
<ul>
<li><b>Audio ads</b> that play between songs for listeners on Spotify’s free tier, with a clickable companion image.</li>
<li><b>Podcast ads</b> that play inside podcasts Spotify sells. One catch: in Ads Manager, podcast ads only run alongside music ads in the same campaign, per the same guide. You can’t buy podcast-only inventory there.</li>
<li><b>Video ads</b>, shown with sound on between songs or as opt-in video.</li>
</ul>
<p>You don’t need a studio. Spotify will make the audio for free: you send a script, pick a voiceover and background music from its library, and it produces the spot, per {SRC['sppod']}. You can also upload your own file.</p>
<!--fig:setup-->
<p>Paid listeners on Spotify Premium don’t hear music ads, so you’re reaching the free tier plus podcast audiences. In general that audience skews younger than broadcast radio’s. For a lot of Houston businesses (fitness studios, med spas, restaurants, apartment communities, trade schools) that’s the point. For a business whose customers are mostly over 60, it usually isn’t.</p>"""),

            ("Spotify targeting: what a Houston business can aim at", f"""<p>Here’s where Spotify differs from buying a station. In the United States you can target by country, state, city, postal code or DMA, per {SRC['sploc']}. A plumber in Spring can buy a handful of ZIP codes instead of the whole Houston market. Spotify notes that location targeting relies on IP addresses, so expect some leakage at the edges. A listener on cellular data in Tomball can show up as somewhere else.</p>
<p>On top of location, Ads Manager targets by age, gender and platform, plus one advanced option per ad set: interests (based on podcast, playlist and platform preferences), real-time context (workout, commute, cooking), genre, or fan base, per {SRC['sptarget']}. Fan-base targeting is only for promoting artists or music events, so ignore it unless you run a venue.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Targeting option</th><th>What it does</th><th>A Houston-area use</th></tr></thead>
<tbody>
<tr><td>Postal code</td><td>Serves ads to listeners in chosen ZIPs</td><td>A pool builder buying 77382, 77389 and 77354 around The Woodlands and Magnolia</td></tr>
<tr><td>City or DMA</td><td>City limits or the whole Houston TV market</td><td>A multi-location urgent care covering Katy to Kingwood</td></tr>
<tr><td>Age and gender</td><td>First-party Spotify data</td><td>A med spa aiming at women 28 to 54</td></tr>
<tr><td>Real-time context</td><td>Moments like workout or commute</td><td>A gym running “on your drive home” creative on the 290 commute</td></tr>
<tr><td>Interest</td><td>Built from podcast and playlist habits</td><td>A financial planner reaching business and investing listeners</td></tr>
<tr><td>Genre</td><td>After someone streams a genre</td><td>A western wear shop during rodeo season</td></tr>
</tbody></table></div>
<!--fig:zips-->
<p>Don’t stack everything. A ZIP list plus an age band plus a narrow interest can shrink an audience until the $250 won’t spend. Start with geography and age, let it run two weeks, then split-test one advanced option.</p>"""),

            ("Podcast ads: host-read or programmatic?", f"""<p>“Podcast ads” covers two different purchases, and owners mix them up constantly.</p>
<p><b>Programmatic or network ads</b> are pre-produced spots inserted into many shows by a platform, priced per thousand impressions. Spotify’s Ads Manager podcast ads are this kind, and so are ads bought through hosting networks. They’re cheap, scalable and geotargetable. They’re also easy to tune out, because they sound like ads.</p>
<p><b>Host-read sponsorships</b> are the host reading your message in their own voice, usually from talking points you send. You buy them from the show or its network, by the episode or by downloads. They cost more and they’re harder to target by ZIP, but listeners trust hosts, and that trust is what you’re paying for.</p>
<!--fig:hostread-->
<p>Rates vary by show and category, and nobody publishes a rate card for everything. Two public references give a sensible range. {SRC['libsyn']} lists host-read averages of $18 to $22 per thousand downloads for a :30 and $24 to $26 for a :60, with programmatic at $12 to $15. {SRC['acast']} puts pre-recorded network ads at $15 to $30 and host-read sponsorships on individual shows at $25 to $40, and notes that adding city or regional targeting raises the price. For Spotify specifically, one public data point: {SRC['nhtsa']} shows a 2024 federal campaign paying about $14 per thousand for Spotify audio and about $19 for Spotify podcast placements.</p>
<!--fig:cpm-->
<p>The demand is real. {SRC['edison']} found 58% of Americans 12 and older listened to a podcast in the past month and 45% in the past week. US podcast ad revenue reached $2.86 billion in 2025, up 17.6%, per {SRC['iab']}. Most of that money is national brands, which is one reason a local advertiser can still find reasonable prices on regional shows.</p>"""),

            ("How to find and vet a local Houston podcast", f"""<p>We won’t name specific Houston or The Woodlands shows, because audience sizes change quickly and we couldn’t verify current numbers for any of them. The process matters more than a list anyway.</p>
<p>Search Spotify and Apple Podcasts for “Houston,” “The Woodlands,” your suburb and your industry (“Houston real estate,” “Texas small business,” “Houston food”). Shortlist shows that have published consistently for at least a year. A show that posts twice and then vanishes for two months is a bad place for a four-week sponsorship.</p>
<p>Then ask the host for numbers, and expect a small show to have them. Hosting platforms report downloads and listener location, so a real answer takes five minutes.</p>
<!--fig:vet-->
<p>Local shows usually price by the episode or by the month, not by CPM. That’s fine; convert it yourself. If a show averages 1,500 downloads in its first 30 days and asks $300 for a mid-roll read, you’re paying $200 per thousand. That can still be a good deal if 80% of those listeners live in Greater Houston and fit your customer, because a national network can’t give you that. It’s a bad deal if half the audience lives in another state.</p>
<p>Ask for extras that cost the host nothing: a link in the show notes (which also helps your search visibility, as we cover in our {L('/blog/local-link-building-houston/', 'local link building guide')}), a mention on their social posts, and the right to reuse the read on your own channels.</p>
<p>One rule to keep straight. If the host says they use your product, it has to be true. The FTC says an endorsement “must reflect the honest opinion of the endorser,” per {SRC['ftc']}. Send the host a free service or a sample so they can speak from experience, or write the talking points so they describe your business without claiming to be a customer. Our post on {L('/blog/ftc-rules-influencer-partnerships/', 'FTC rules for influencer partnerships')} covers disclosure in more detail.</p>"""),

            ("What should a first test cost?", f"""<p>Audio is an awareness channel, so the test has to be long enough for people to hear you more than once. Here’s how we’d think about three starting points for a single-location business. The dollar figures are examples, not quotes.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Test</th><th>Example spend</th><th>What you get</th><th>Good for</th></tr></thead>
<tbody>
<tr><td>Spotify Ads Manager minimum</td><td>$250 over 2 to 3 weeks</td><td>Roughly 12,000 to 17,000 ads served at $15 to $20 CPM</td><td>Checking whether your targeting spends and your script gets clicks</td></tr>
<tr><td>Spotify, one real month</td><td>$1,000 to $1,500</td><td>Enough frequency in a few ZIPs to see search and site lift</td><td>Home services, fitness, restaurants in a defined area</td></tr>
<tr><td>Local podcast sponsorship</td><td>$600 to $2,000 for 4 episodes</td><td>Host reads, show-notes link, trust</td><td>Professional services, real estate, B2B</td></tr>
</tbody></table></div>
<p>The $250 test is a mechanics check, not a verdict. It tells you whether the audience is big enough and whether anyone taps the banner. If you want to know whether audio moves the phone, budget for a month, keep the geography tight, and don’t change your other channels at the same time.</p>
<p>Spanish-language listening is a real opening in Houston. If your staff can answer the phone in Spanish, a Spanish script in Spanish-heavy ZIPs often costs less to reach than the English equivalent. Our {L('/blog/hispanic-marketing-houston-spanish-ads-seo/', 'guide to Hispanic marketing in Houston')} covers how to do that without a literal translation.</p>"""),

            ("A script template for a :30 Spotify ad", f"""<p>Spotify recommends no more than 65 words for a 30-second ad and about 100 for a :60, per {SRC['spspecs']}. Ads Manager audio ads run up to 30 seconds. Sixty-five words is less than it sounds, so every one has to earn its spot.</p>
<p>Our template, in five beats:</p>
<ol>
<li><b>Context (5 to 8 words).</b> Name the listener’s moment. “Stuck on I-45 again?”</li>
<li><b>Problem (10 to 15 words).</b> One problem, said the way customers say it.</li>
<li><b>You (15 to 20 words).</b> Who you are, where you are, one reason to believe.</li>
<li><b>Offer (10 words).</b> Something specific with a reason to act now.</li>
<li><b>Action (10 words).</b> One way to respond, said twice if you can.</li>
</ol>
<p>Say you run an HVAC company in Spring. A draft might read:</p>
<blockquote><p>“Hot upstairs bedroom again? If your AC runs all day and the second floor still won’t cool down, it’s usually airflow, not a new system. We’re [Company], a family-owned AC team in Spring serving The Woodlands and Tomball. Book a [your price] cooling check this month. Tap the banner or search [Company] Spring. Again, that’s [Company].”</p></blockquote>
<p>That’s about 60 words. Notice what’s missing: a phone number. Nobody remembers ten digits from audio. Give them a name they can search, or a short web address, and make sure your {L('/blog/landing-pages-101/', 'landing page')} matches the ad word for word.</p>
<p>For a host-read, don’t send a script. Send five talking points, the offer, the web address, and one thing you’d rather they didn’t say. Hosts who sound like themselves outperform hosts reading copy, in our experience, and they’ll tell you if the offer makes no sense to their listeners.</p>"""),

            ("How do you measure Spotify and podcast ads?", f"""<p>This is the part most local advertisers skip, and it’s why audio gets labeled “didn’t work.” Very few people tap an audio ad banner. They hear it, remember the name, and search for you later on a different device. If you only count clicks, you’ll undercount.</p>
<p>Use several signals at once:</p>
<ul>
<li><b>The Spotify Pixel.</b> Install it on your site and it records page views, leads, add-to-cart, product views, checkouts and purchases after someone hears or sees your ad, per {SRC['sppixel']}.</li>
<li><b>A vanity URL or promo code</b> used only in audio. “Visit [Company].com/spring” or “mention code PATIO.”</li>
<li><b>A tracking phone number</b> on the landing page. Our {L('/blog/call-tracking-which-ads-make-phone-ring/', 'call tracking guide')} explains how to set it up without hurting your local listings.</li>
<li><b>UTM tags</b> on the click URL so Google Analytics separates audio traffic. See {L('/blog/utm-parameters-explained/', 'UTM parameters explained')}.</li>
<li><b>Branded search volume</b> in Google Ads and Search Console. A lift in people searching your name in the targeted ZIPs is often the clearest signal.</li>
<li><b>A holdout area.</b> Run ads in some ZIPs and not in similar ones nearby, then compare calls and form fills.</li>
</ul>
<!--fig:measure-->
<p>Ads Manager reporting shows ads served, reach, frequency, completion rate, clicks and conversions, per {SRC['sptips']}. Look at frequency first. If the average listener heard you fewer than three times over the flight, the test didn’t really happen.</p>"""),

            ("When audio is the wrong buy", f"""<p>We’d steer you away from Spotify and podcasts if any of these are true:</p>
<ul>
<li>Your Google Business Profile, reviews and search ads aren’t in good shape. Audio sends people to search for you, and they’ll find whatever is there.</li>
<li>Your customers need you today. Emergency plumbing and towing live on search, not on a playlist.</li>
<li>You can only afford two weeks. Awareness channels need repetition.</li>
<li>Your offer needs a picture. A kitchen remodel sells on photos; video or {L('/blog/streaming-tv-ads-worth-it-small-business/', 'streaming TV')} will do more.</li>
</ul>
<p>Audio tends to earn its place as the second or third channel, after search is covering demand you already have. It’s cheaper than broadcast radio for a business that only serves part of Houston, and it’s one of the few places a small brand can sound personal at scale. If you’re weighing it against other awareness spend, our post on {L('/blog/brand-awareness-vs-lead-generation/', 'brand awareness vs. lead generation')} helps decide where the next dollar goes.</p>
<p>Our {L('/services/ctv-ooh-streaming-radio/', 'streaming, radio and out-of-home team')} plans and buys audio for businesses across Houston and The Woodlands, from Spotify ZIP tests to local podcast sponsorships. If you’re trying to decide whether audio fits your budget, or which ZIPs and shows would actually reach your customers, <a href="/contact/">get in touch</a> and a senior strategist will put together a plan for your business.</p>"""),
        ],
        "faq": [
            ("What is the minimum budget for Spotify ads?", "Spotify’s self-serve Ads Manager starts at $250 per campaign, with daily or lifetime budgets and an optional bid cap. Registering is free and Spotify can produce the audio for free from your script. Bigger reserved buys go through a Spotify sales rep and cost far more. For a local business, $250 is enough to check targeting and creative, but a real test usually needs a month."),
            ("Can I target Spotify ads to specific ZIP codes in Houston?", "Yes. In the United States, Spotify Ads Manager lets you target by country, state, city, postal code or DMA. A business in The Woodlands could target only 77380, 77381 and 77382, for example. Spotify uses IP addresses to determine location, so some ads will reach people just outside the ZIPs you chose, especially listeners on mobile data."),
            ("How much does it cost to sponsor a local podcast?", "Small local shows usually price by the episode or by the month rather than by CPM. Public benchmarks put host-read ads at roughly $18 to $40 per thousand downloads, but a small Houston show might charge a flat fee for a mid-roll read and show-notes link. Divide the fee by average 30-day downloads to compare, and ask what share of listeners live in Greater Houston."),
            ("Are host-read podcast ads better than pre-recorded ads?", "Host-read ads usually cost more and are harder to target geographically, but listeners trust hosts, so the message lands differently. Pre-recorded programmatic ads are cheaper, easy to target by location and simple to scale, but they sound like ads. Many local businesses test programmatic first for reach, then sponsor one or two local shows whose audience closely matches their customers."),
            ("How long should a Spotify audio ad script be?", "Spotify recommends no more than 65 words for a 30-second ad and about 100 words for a 60-second ad. Self-serve audio ads run up to 30 seconds. Write for the ear: one problem, one reason to believe, one offer and one action. Skip phone numbers, which listeners can’t remember, and give a business name or short web address they can search later."),
        ],
        "figures": {
            "numbers": {
                "type": "stats", "title": "Spotify and podcast ads in four numbers",
                "stats": [["$250", "minimum per Spotify Ads Manager campaign"], ["65", "words, max, for a 30-second Spotify ad"], ["58%", "of Americans 12+ heard a podcast last month"], ["$2.86B", "US podcast ad revenue in 2025"]],
                "note": "Sources: Spotify Advertising, Edison Research Infinite Dial 2026, IAB/PwC",
                "alt": "Key numbers on Spotify and podcast ad costs and reach for local businesses in Houston and The Woodlands",
                "caption": f"From {SRC['sptips']}, {SRC['spspecs']}, {SRC['edison']} and {SRC['iab']}.",
            },
            "setup": {
                "type": "steps", "title": "Setting up a first Spotify Ads Manager campaign",
                "sub": "The order we’d follow for a local test",
                "steps": [["Install the Spotify Pixel", "Put it on your site before launch so the first plays count."], ["Pick the objective", "Clicks for a local service; reach if the goal is name recall."], ["Set location first", "ZIPs or city for your service area, then an age band."], ["Write or upload the audio", "65 words or fewer; Spotify can voice it for free."], ["Add the companion image", "Square, 600x600 or larger, with your name readable."], ["Budget and flight", "$250+ lifetime over two to four weeks; check frequency weekly."]],
                "alt": "Six steps to set up a Spotify Ads Manager campaign for a local business in Houston or The Woodlands",
                "caption": "Do the pixel first. Adding it halfway through leaves you with half a test.",
            },
            "zips": {
                "type": "map", "title": "Buy the ZIPs you serve, not the market",
                "sub": "Spotify allows city, ZIP and DMA targeting in the US",
                "highlight": ["The Woodlands", "Spring", "Shenandoah", "Conroe", "Magnolia", "Tomball"],
                "note": "Illustrative example: a north-side service area",
                "alt": "Map of Greater Houston showing a ZIP-targeted Spotify ad area around The Woodlands, Spring, Conroe, Magnolia and Tomball",
                "caption": "A broadcast station sells the whole Houston market. Spotify lets a north-side business pay only for the north side.",
            },
            "hostread": {
                "type": "compare", "title": "Host-read vs. programmatic podcast ads", "neutral": True,
                "left": {"title": "Programmatic or network", "items": ["Pre-produced spot, 15 to 30 seconds", "About $12 to $30 per thousand", "Geotarget by city or ZIP", "Runs across many shows", "Easy to scale up or pause"]},
                "right": {"title": "Host-read sponsorship", "items": ["Host reads your points in their voice", "About $18 to $40+ per thousand", "Audience defined by the show", "Listeners trust the host", "Often adds show-notes link"]},
                "alt": "Comparison of host-read and programmatic podcast ads for local businesses in Houston and The Woodlands",
                "caption": f"Ranges from {SRC['libsyn']} and {SRC['acast']}. Local shows often quote a flat fee instead.",
            },
            "cpm": {
                "type": "bars", "title": "What audio costs per thousand plays",
                "sub": "Published benchmarks, US, top of each range",
                "items": [["Programmatic podcast", 15, "$12-$15"], ["Spotify audio (2024 plan)", 14.14, "$14"], ["Spotify podcast (2024 plan)", 18.81, "$19"], ["Host-read :30", 22, "$18-$22"], ["Host-read :60", 26, "$24-$26"], ["Host-read, single show", 40, "$25-$40"]],
                "highlight": [1, 2],
                "note": "Sources: Libsyn Advertising, Acast, NHTSA media plans compiled by Christoph Olivier Consulting",
                "alt": "Bar chart of Spotify and podcast ad CPM benchmarks for local advertisers in Houston and The Woodlands",
                "caption": "Bars show the top of each published range. Local targeting pushes prices toward the high end.",
            },
            "vet": {
                "type": "checklist", "title": "Ask a local podcast for these before you pay",
                "sub": "Any show on a hosting platform can pull them in minutes",
                "items": ["Average downloads per episode in the first 30 days", "Share of listeners in Texas and in the Houston area", "Episode schedule for the past 12 months", "Where the read runs: pre-roll, mid-roll or post-roll", "Whether the read stays in the episode permanently", "Show-notes link and social mention included", "Rights to reuse the read in your own ads", "Two past sponsors you can call"],
                "alt": "Checklist for vetting a local podcast sponsorship for a business in Houston or The Woodlands",
                "caption": "If a host won’t share downloads and location, assume the numbers aren’t good.",
            },
            "measure": {
                "type": "funnel", "title": "How an audio ad turns into a lead",
                "stages": [["Ads served", "20,000"], ["Unique listeners", "6,500"], ["Searched your name", "120"], ["Visited site or called", "60"], ["Leads", "9"]],
                "note": "Illustrative example: one month, a few ZIPs, average frequency about 3",
                "alt": "Funnel showing how Spotify and podcast ads produce searches, calls and leads for a Houston or The Woodlands business",
                "caption": "Most of the response arrives through search, not the banner. Measure branded search or you’ll miss it.",
            },
        },
    },
    # ------------------------------------------------------------------ post 2: local citations
    {
        "slug": "local-citations-directory-listings",
        "title": "Local Citations: Which Directory Listings Still Matter in 2027",
        "seo_title": "Local Citations: Which Directory Listings Matter in 2027",
        "desc": "Which local citations and directory listings still matter in 2027 for Houston and The Woodlands businesses, which to skip, and how to clean up old ones.",
        "category": "SEO & AI search",
        "icons": ["Google Business Profile", "Yelp", "Search Console"],
        "art": "b2",
        "hero": "pins",
        "hero_alt": "Illustration of map pins for local citations and directory listings for Houston and The Woodlands businesses",
        "related": ["apple-business-connect-bing-places-houston", "local-link-building-houston", "google-business-listing-scam-calls"],
        "sections": [
            (None, f"""<p>The myth: you need 100 or more directory listings to rank on Google Maps, and the agency selling the package will build them for you. That number traces back to a 2018 study that found businesses in Google’s top three local results averaged 85 citations, per {SRC['blcit']}. The study’s own authors noted that correlation isn’t causation. Most of those listings came from being in business a long time, not from buying them.</p>
<p><b>The short answer:</b> the directory listings that still matter in 2027 are Google Business Profile, Apple Business Connect, Bing Places, Yelp, Facebook and the BBB; the data aggregators that feed maps and navigation apps; a few sites specific to your industry; and your local chamber. Past that, accuracy beats quantity. Two hundred thin directories won’t move your rankings.</p>
<!--fig:research-->
<p>Below is our tiered list for Houston and The Woodlands businesses: what to claim, what to clean up, and what to ignore when the next caller offers to “submit you to 300 directories.”</p>"""),

            ("Do citations still matter for local SEO in 2027?", f"""<p>Yes, but for a different reason than they used to.</p>
<p>A citation is any mention of your business name, address and phone number (NAP) on another site, linked or not. For years, citation volume was a ranking lever. That has faded. In {SRC['ws']}, published in November 2025, citation signals lost about half a percentage point of weight for Map Pack rankings, continuing a decline across several editions. The highest-rated citation factor was consistency of your listings on the primary platforms (Google, Bing and Apple Maps) at #28. Sheer quantity of structured citations came in at #110.</p>
<p>What changed is AI search. The same survey found three of the top five factors for visibility in AI search were citation factors. Whitespark’s Darren Shaw summed it up as “mentions (citations) are the new link.” {SRC['blai']}, which analyzed nearly 2 million citations in Google AI Overviews, AI Mode and ChatGPT answers, found Google Business Profile was the most cited source overall at 28.63%, followed by Yelp at 9.53%. In ChatGPT, Yelp showed up in about 80% of answers.</p>
<!--fig:aisources-->
<p>Google’s own description of local ranking points the same way. Prominence, one of its three factors, is “based on info like how many websites link to your business and how many reviews you have,” per {SRC['grank']}.</p>
<p>So the job in 2027 is narrower: be accurate and complete on the handful of sources that Google, Apple, Bing and AI tools actually read, and be mentioned by real local and industry sites. That second part is closer to link building than listing building, which we cover in our {L('/blog/local-link-building-houston/', 'local link building guide for Houston')}. For more on AI answers specifically, see {L('/blog/show-up-in-chatgpt-ai-search-aeo/', 'how to show up in ChatGPT and AI search')}.</p>"""),

            ("Tier 1: the must-have listings", f"""<p>If you do nothing else, claim, verify and fully complete these. Every one is free.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Tier</th><th>Listing</th><th>Why it matters</th><th>Cost</th></tr></thead>
<tbody>
<tr><td>1</td><td>Google Business Profile</td><td>Maps, local pack, and the most cited source in Google’s AI answers</td><td>Free</td></tr>
<tr><td>1</td><td>Apple Business Connect</td><td>Apple Maps, Siri and iPhone search</td><td>Free</td></tr>
<tr><td>1</td><td>Bing Places</td><td>Bing search and Bing Maps, which other tools draw on</td><td>Free</td></tr>
<tr><td>1</td><td>Yelp</td><td>The top source in ChatGPT local answers in BrightLocal’s study</td><td>Free listing</td></tr>
<tr><td>1</td><td>Facebook page</td><td>Third most cited source overall; people check hours there</td><td>Free</td></tr>
<tr><td>1</td><td>BBB</td><td>Cited by ChatGPT; checked by homeowners before hiring</td><td>Free profile; accreditation is paid</td></tr>
<tr><td>2</td><td>Data aggregators</td><td>Feed navigation apps, smaller directories and data buyers</td><td>Free to about $99 a year each</td></tr>
<tr><td>3</td><td>Industry sites</td><td>Relevance for your category; often where customers compare</td><td>Varies</td></tr>
<tr><td>4</td><td>Houston-area chambers and associations</td><td>Local relevance plus a real link and referrals</td><td>Membership dues</td></tr>
<tr><td>Skip</td><td>Bulk “300 directories” packages</td><td>Low-value sites, duplicate risk, little ranking effect</td><td>Not worth it</td></tr>
</tbody></table></div>
<p>Apple and Bing get skipped more than any other Tier 1 listing, which is odd, since every iPhone in Houston defaults to Apple Maps. Our {L('/blog/apple-business-connect-bing-places-houston/', 'Apple Business Connect and Bing Places walkthrough')} covers both step by step. On Yelp, you don’t need to buy ads to have a complete listing; our post on {L('/blog/is-yelp-advertising-worth-it-small-business/', 'whether Yelp advertising is worth it')} explains the difference.</p>
<p>The BBB of Greater Houston and South Texas maintains free business profiles whether or not you pay for accreditation; see the {SRC['bbb']}. Claim yours so the hours and phone are right.</p>"""),

            ("Tier 2: the data aggregators, and which still operate", f"""<p>Data aggregators collect business data and sell or license it to navigation systems, apps and smaller directories. Fix your record with them and the correction spreads to sites you’d never find on your own. The list has shrunk. As of November 2026, {SRC['blagg']} lists five for the US:</p>
<ul>
<li><b>Data Axle</b> (formerly Infogroup), which takes updates through its Local Listings tool, with a bulk option for ten or more locations.</li>
<li><b>Foursquare</b>, which absorbed Factual in 2020 and powers location data for companies including Uber, Nextdoor and Redfin. You claim through Foursquare for Business.</li>
<li><b>TransUnion Digital Business Profile</b>, formerly Neustar Localeze, which costs $99 a year per profile and says it feeds more than 80 platforms, including Bing and Apple.</li>
<li><b>GPS Network</b>, which submits to navigation apps.</li>
<li><b>YP Network</b>, covering Yellow Pages, SuperPages and DexKnows.</li>
</ul>
<!--fig:flow-->
<p>If a vendor quotes you for Acxiom, Infogroup, Factual or “Neustar” by those names, their materials are out of date. Ask what they’re actually submitting to.</p>
<p>A note on subscription listing tools like Yext. They work by pushing your data to publishers while you pay. When you stop, {SRC['yext']} says the listing stays live but Yext stops sending data, the publisher can accept data from other sources, and the information may drift over time. That’s fine if you’re a multi-location brand that will pay forever. For a single location in Spring or Kingwood, fixing the aggregators and the Tier 1 sites by hand usually holds up better.</p>"""),

            ("Tier 3: industry directories worth claiming", f"""<p>Industry sites carry relevance for your category, and they’re often where customers compare you with competitors. Which ones matter depends on what people in your field actually use, so check before signing up for anything. Search your main service plus “Houston” and “The Woodlands,” and note which directories appear on page one. Those are your industry citations.</p>
<p>The patterns we typically see:</p>
<ul>
<li><b>Restaurants and hospitality:</b> TripAdvisor and OpenTable. In BrightLocal’s AI study, they made up 7% and 6.6% of AI citations for restaurants.</li>
<li><b>Healthcare and dental:</b> Healthgrades, Zocdoc, WebMD’s directory and your insurance networks’ provider finders. Those insurance lists get stale when a provider moves offices.</li>
<li><b>Home services:</b> Angi, Thumbtack, Houzz for remodelers and the manufacturer dealer locators (Trane, Carrier, Pentair) if you’re an authorized dealer.</li>
<li><b>Legal:</b> Avvo, Justia, and the State Bar of Texas lawyer search.</li>
<li><b>Real estate:</b> your brokerage profile, Zillow and Realtor.com agent pages, and your local association.</li>
</ul>
<p>Licensing databases count too. Texas license lookups from TDLR, the Texas Medical Board or the Texas Real Estate Commission are public records that customers check. Make sure your business name and phone there match everything else.</p>"""),

            ("Tier 4: Houston and The Woodlands directories that exist", f"""<p>Local business associations give you a citation, a link from a real Houston-area site and, at their best, referrals from other members. These are directories we verified exist:</p>
<ul>
<li>{SRC['twcc']} for businesses in The Woodlands, Spring, Shenandoah and south Montgomery County.</li>
<li>The {SRC['ghp']}, Houston’s regional chamber.</li>
<li>The {SRC['katy']} on the west side.</li>
<li>The Greater Conroe/Lake Conroe Area, Greater Tomball Area, Magnolia Area and Lake Houston Area chambers, all on {SRC['lsc']}.</li>
</ul>
<!--fig:local-->
<p>Membership costs money, so judge it like any other marketing spend: would you join for the events and referrals alone? If yes, the listing is a bonus. Some chambers mark member links “nofollow,” which limits the direct SEO value but not the citation or the referrals.</p>
<p>Other local mentions that count: youth sports and school sponsor pages, neighborhood association vendor lists, the Community Impact business news pages when you open or move, and local event sponsor pages. Our post on {L('/blog/local-sponsorships-youth-sports-the-woodlands-houston/', 'local sponsorships in The Woodlands and Houston')} covers how to turn those into real mentions.</p>"""),

            ("What to skip", f"""<p>Skip these, and stop paying for them if you are:</p>
<ul>
<li><b>Bulk submission packages.</b> “We’ll list you on 300 directories for $199.” Most of those sites get no traffic and nobody reads them, Google included. Some create duplicates you’ll have to clean up later.</li>
<li><b>Paid “Google listing” services.</b> Google doesn’t charge to list, verify or rank you. The robocalls claiming otherwise are covered in our post on {L('/blog/google-business-listing-scam-calls/', 'Google Business listing scam calls')}.</li>
<li><b>Directories with no human editors and no traffic</b>, especially ones whose only purpose is to sell you an upgraded listing.</li>
<li><b>Out-of-area directories.</b> A Houston roofer gets nothing from a Phoenix business directory.</li>
<li><b>Paid “enhanced” listings</b> on sites your customers never use, even when the sales rep shows you a page-view count.</li>
</ul>
<!--fig:tools-->"""),

            ("How to keep your NAP consistent", f"""<p>Consistency is where most Houston businesses lose points, and it’s usually small stuff: “Ste” vs. “Suite,” an old 281 number, a former name.</p>
<p>Start with your name. Google says your Business Profile name should match your real-world name “as used consistently on your storefront, website, stationery,” with no keywords or taglines added, per {SRC['gguide']}. If you operate under a name that isn’t your legal entity, make sure the assumed name is on file. In Texas, LLCs and corporations file assumed names with the Secretary of State; sole proprietors and general partnerships file with the county clerk in each county where they have an office, per {SRC['sos']}.</p>
<p>Addresses are trickier around The Woodlands, where the postal city might be Spring or Conroe while customers say “The Woodlands.” Pick the format the US Postal Service uses and repeat it everywhere. Our post on {L('/blog/the-woodlands-spring-conroe-address-local-seo/', 'The Woodlands, Spring and Conroe addresses')} explains how to handle it without hurting your rankings. Google allows a suite number on its own address line and doesn’t allow remote P.O. boxes. Service-area businesses that work from home should hide the address on Google, per the same guidelines.</p>
<!--fig:nap-->
<p>Phone numbers: use your main local number on every citation. If you use call tracking, keep the tracking numbers in your ads and on your website, and list the main number on directories. Our {L('/blog/call-tracking-which-ads-make-phone-ring/', 'call tracking guide')} explains how Google Business Profile handles a tracking number as primary with your main line as an additional phone.</p>
<p>Your website should carry the same NAP in its footer and in {L('/blog/local-business-schema-markup-guide/', 'LocalBusiness schema markup')}, so search engines and AI tools can match your listings to you.</p>"""),

            ("How do I clean up old or wrong business listings?", f"""<p>Cleanup is the most valuable citation work for a business that has moved, changed names or switched phone systems, which describes a lot of companies that have been in Houston for more than five years.</p>
<!--fig:cleanup-->
<p>Two tips that save time. First, fix the aggregators and Tier 1 sites before chasing small directories; many of the small ones pull from the aggregators and will correct themselves over the following months. Second, search for your old phone numbers, not just your business name. Old numbers turn up listings you didn’t know about.</p>
<p>If you moved, update Google carefully. A sudden address change can trigger re-verification or a suspension; see our guide to {L('/blog/change-business-address-google-without-suspension/', 'changing your business address on Google without a suspension')}. After a storm closure, a Beryl-style power outage or a holiday, set special hours on Google, Apple and Bing at the same time so the three don’t contradict each other.</p>
<p>How long it takes: in our experience, a single-location business with a messy history needs 6 to 12 hours of work spread over a few weeks, plus a couple of months for corrections to propagate. A clean business needs an hour a quarter to check that nothing has drifted.</p>"""),

            ("Where citations fit in your local SEO plan", f"""<p>Citations are maintenance work. They rarely win you the top spot on their own, but inconsistent ones can hold you back, and they increasingly decide what AI tools say about you. The bigger levers for most Houston and The Woodlands businesses remain the Business Profile itself, reviews, and a website with real pages for each service and area; our guide to {L('/blog/rank-in-google-map-pack-houston/', 'ranking in the Google Map Pack in Houston')} puts those in order.</p>
<p>Our {L('/services/web-design-seo-pr/', 'SEO and web team')} handles citation cleanup and local SEO for businesses around Houston and The Woodlands. If your business has moved, renamed or changed phone numbers and you’re not sure what’s still floating around with the old details, <a href="/contact/">get in touch</a>, tell us about your business and goals, and a senior strategist will build a plan to clean it up and get you found.</p>"""),
        ],
        "faq": [
            ("How many citations does a local business need?", "There’s no target number. A 2018 BrightLocal study found top-ranked local businesses averaged about 85 citations, but most of those built up over years in business. In 2027, accuracy on Google, Apple, Bing, Yelp, Facebook, the BBB, the data aggregators and a few industry and local sites matters far more than volume. Adding hundreds of low-quality directories rarely changes rankings and can create duplicates."),
            ("Are paid citation building services worth it?", "Paid help is worth it for cleanup, when a business has moved, renamed or changed phone numbers and old details are scattered across the web. Bulk packages that submit you to hundreds of directories usually aren’t. Ask any vendor which sites they will submit to, whether you will own the logins, and what happens to the listings if you stop paying."),
            ("Does Yelp affect Google rankings?", "Google doesn’t say it uses Yelp as a ranking factor, but Yelp is a prominent citation, and consistent information there supports your listings. It matters more for AI search: in BrightLocal’s 2026 study, Yelp was the second most cited source across Google’s AI features and appeared in about 80% of ChatGPT’s local answers. A complete, accurate free listing is enough."),
            ("What happens to my listings if I cancel Yext?", "According to Yext’s help center, listings stay live on publisher sites after you opt out, but Yext stops sending them data, publishers can accept data from other sources, and information can drift over time. If you plan to cancel, first claim your Tier 1 listings directly and correct your record with the data aggregators so accurate data keeps flowing."),
            ("Should a home-based business in Spring list its address on directories?", "Not publicly on Google. Google’s guidelines say service-area businesses that work from home should hide their address and set a service area instead. On other directories, use the hide-address option where one exists, or list only your city. Keep the business name and phone number identical everywhere, since those carry most of the consistency signal for a service-area business."),
        ],
        "figures": {
            "research": {
                "type": "stats", "title": "What the citation research says",
                "stats": [["85", "average citations of top-3 local results, 2018 study"], ["#28", "best citation factor in Maps ranking, 2026"], ["#110", "where raw citation quantity ranked"], ["3 of 5", "top AI visibility factors that are citations"]],
                "note": "Sources: BrightLocal SEO Citations Study (2018); Whitespark 2026 Local Search Ranking Factors",
                "alt": "Research statistics on local citation impact for Houston and The Woodlands businesses from BrightLocal and Whitespark",
                "caption": f"Consistency ranks far above quantity in {SRC['ws']}. The 85 figure is from {SRC['blcit']}.",
            },
            "aisources": {
                "type": "bars", "title": "Which listings AI search cites for local businesses",
                "sub": "Share of all citations in Google AI Overviews, AI Mode and ChatGPT",
                "items": [["Google Business Profile", 28.63, "28.6%"], ["Yelp", 9.53, "9.5%"], ["Facebook", 2.23, "2.2%"], ["TripAdvisor", 1.79, "1.8%"], ["OpenTable", 1.18, "1.2%"], ["MapQuest", 0.42, "0.4%"], ["BBB", 0.33, "0.3%"]],
                "highlight": [0, 1],
                "note": "Source: BrightLocal, Top sources and directories for local AI search (2026)",
                "alt": "Bar chart of directory listings most cited by AI search for local businesses, relevant to Houston and The Woodlands",
                "caption": "About 93% of cited domains were individual business websites. Your own site matters as much as any directory.",
            },
            "flow": {
                "type": "funnel", "title": "How one correction spreads",
                "stages": [["Your business record", "1"], ["Data aggregators", "5"], ["Maps and nav apps", "Dozens"], ["Small directories", "Hundreds"]],
                "note": "Aggregator count from BrightLocal; downstream counts are approximate",
                "alt": "Diagram of how business listing data flows from aggregators to apps and directories for Houston and The Woodlands businesses",
                "caption": "Fix the top of this chain and most of the bottom fixes itself, given a few months.",
            },
            "local": {
                "type": "map", "title": "Verified local directories around Houston",
                "sub": "Chamber and association directories by area",
                "highlight": ["The Woodlands", "Houston", "Katy", "Conroe", "Tomball", "Magnolia", "Humble"],
                "alt": "Map of Greater Houston chamber of commerce directories for local citations in The Woodlands, Katy, Conroe, Tomball and Humble",
                "caption": "Join the one where your customers and referral partners are, not every one on the map.",
            },
            "tools": {
                "type": "compare", "title": "Fixing listings by hand vs. a subscription tool", "neutral": True,
                "left": {"title": "By hand", "items": ["No ongoing fee", "You own every login", "Slow: a few hours a quarter", "Corrections stay after you stop", "Best for one or two locations"]},
                "right": {"title": "Subscription tool", "items": ["Annual fee per location", "Fast bulk updates", "Easy hours changes across sites", "Data can drift if you cancel", "Best for multi-location brands"]},
                "alt": "Comparison of manual citation management and listing subscription tools for businesses in Houston and The Woodlands",
                "caption": f"Drift after canceling is described on {SRC['yext']}.",
            },
            "nap": {
                "type": "checklist", "title": "NAP consistency check",
                "sub": "Make every listing match these exactly",
                "items": ["Business name exactly as on your sign, no keywords", "Assumed name on file with the state or county", "Street address in USPS format", "Suite on its own line, written the same way everywhere", "Main local phone number, not a tracking number", "Website URL with the same https and www choice", "Primary category matching Google", "Hours, including holiday and storm closures"],
                "alt": "Checklist for name, address and phone consistency across local citations for Houston and The Woodlands businesses",
                "caption": "Write the master version in one document first. Then copy and paste, don’t retype.",
            },
            "cleanup": {
                "type": "steps", "title": "Citation cleanup in six steps",
                "sub": "For a business that has moved, renamed or changed numbers",
                "steps": [["Write the master NAP", "One document, exact spelling, used for every edit."], ["Search old details", "Old names, addresses and every past phone number."], ["Fix Tier 1 first", "Google, Apple, Bing, Yelp, Facebook, BBB."], ["Update aggregators", "Data Axle, Foursquare, TransUnion and the rest."], ["Merge duplicates", "Request removal or merge on each site."], ["Recheck in 90 days", "Spot listings that reverted or reappeared."]],
                "alt": "Six-step process for cleaning up local citations and duplicate listings for a Houston or The Woodlands business",
                "caption": "Searching old phone numbers turns up more stray listings than searching your name.",
            },
        },
    },
]
