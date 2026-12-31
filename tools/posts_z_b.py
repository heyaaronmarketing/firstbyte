"""Batch 26 (module z_b): Google Ads match types explained with one worked keyword, Meta Pixel and Conversions API for
small businesses, and whether Waze ads are worth it for Houston local businesses.

Research, match types post: Google Ads Help on keyword matching options (broad is the default; "It's critical to use
Smart Bidding with broad match"; exact-match priority over broad/phrase/PMax when identical to the search), close
variants (misspellings, singular/plural, stemming, reordered words, function words, implied words, synonyms and
paraphrases, same intent; no opt-out), negative keywords (negatives don't match close variants; add plurals and
synonyms yourself), the broad match campaign setting (only with conversion-based Smart Bidding; converts phrase and
exact to broad), AI Max for Search (search term matching via broad match and keywordless tech, text customization,
final URL expansion; Google's 2025 internal data: 14% more conversions or value at similar CPA/ROAS; brand
inclusions/exclusions, locations of interest, URL exclusions; search term matching can be switched off per ad group),
advanced location options (Presence or interest is the default); PPC Land on exact and phrase match becoming eligible
for ads in AI Overviews and AI Mode for commercial queries (help page rewritten Oct. 28, 2026; confirmed live Dec. 4,
2026).

Research, Meta post: Meta for Developers on Conversions API best practices (send the same events from Pixel and
CAPI; dedupe with identical event_name plus event_id; EMQ scored out of 10, web events only; hashing), verifying
setup (events visible within 20 minutes; Event Deduplication tab; aim for EMQ 6.0+), get-started (Pixel ID, access
token generated in Events Manager), Conversions API Gateway (no-code, self-serve from Events Manager, runs in the
business's own cloud account on AWS or GCP; cost is cloud or partner fees); Search Engine Land on Meta's tiered
health and wellness restrictions (Core Setup, blocked mid/lower-funnel standard events, full restriction); Stape on
data-source categorization (Lead, AddToCart and Purchase can be blocked); Jon Loomer on Core Setup (Events Manager
settings; sensitive industries including healthcare, financial services, insurance); Texas Attorney General on the
Texas Data Privacy and Security Act (effective July 1, 2024; SBA small businesses mostly exempt but need consent to
sell sensitive data).

Research, Waze post: Waze Discuss (June 29, 2023 announcement winding down the Waze Ads product and moving to Google
Ads technology; July 9, 2025 post saying the new ads were live for 100% of U.S. users and integrated with Google
Ads); Waze Ads Help (no ads after Aug. 31, 2023; advertisers pointed to Performance Max for store goals); DeepReach on
the old formats (Branded Pins, Promoted Search, Zero-Speed Takeovers); Google Ads Help on Waze inventory in
Performance Max for store goals (Nov. 6, 2025; Promoted Places in Navigation pins; no extra setup; U.S. first) and on
PMax for store goals (Business Profile or affiliate locations required; Waze pins serve when bidding on local actions
(directions); placements across Maps, Waze, Search, YouTube, Display, Gmail; can't serve on Maps alone); Search
Engine Journal on the November 2025 PMax update and channel reporting; ABC13 on TTI's 2026 congestion list (West Loop
at the Galleria No. 1 again; Harris County holds five of the top six; about 77 hours lost per Houston commuter);
Axios Houston on TomTom (47 hours lost to rush hour per driver in 2024). We found no current stand-alone Waze
self-serve product or minimum spend, so the post says buying now runs through Google Ads; per-campaign budgets are
labeled as our experience.
"""

A = lambda url, name: f'<a href="{url}" target="_blank" rel="noopener">{name}</a>'  # noqa: E731

SRC = {
    # match types post
    "kmo": A("https://support.google.com/google-ads/answer/7478529?hl=en", "Google’s keyword matching options page"),
    "cv": A("https://support.google.com/google-ads/answer/9342105?hl=en", "Google’s close variants page"),
    "neg": A("https://support.google.com/google-ads/answer/2453972?hl=en", "Google’s negative keywords page"),
    "bmset": A("https://support.google.com/google-ads/answer/13389795?hl=en", "Google’s broad match campaign setting page"),
    "aimax": A("https://support.google.com/google-ads/answer/15910366?hl=en", "Google’s AI Max overview"),
    "aimaxhow": A("https://support.google.com/google-ads/answer/15910187?hl=en", "How AI Max for Search campaigns works"),
    "aio": A("https://ppc.land/google-lets-exact-and-phrase-match-ads-into-its-ai-answers/", "PPC Land"),
    "locopt": A("https://support.google.com/google-ads/answer/1722038?hl=en", "Google’s location options page"),
    # meta post
    "capibp": A("https://developers.facebook.com/docs/marketing-api/conversions-api/best-practices", "Meta’s Conversions API best practices"),
    "capiver": A("https://developers.facebook.com/docs/marketing-api/conversions-api/verifying-setup", "Meta’s guide to verifying your setup"),
    "capistart": A("https://developers.facebook.com/documentation/ads-commerce/conversions-api/get-started", "Meta’s Conversions API get-started page"),
    "capig": A("https://developers.facebook.com/documentation/ads-commerce/gateway-products/conversions-api-gateway", "Meta’s Conversions API Gateway documentation"),
    "sel": A("https://searchengineland.com/meta-ads-restrictions-health-wellness-campaigns-453094", "Search Engine Land"),
    "stape": A("https://stape.io/news/meta-data-sharing-restrictions-healthcare", "Stape"),
    "core": A("https://www.jonloomer.com/qvt/what-is-core-setup/", "Jon Loomer"),
    "tdpsa": A("https://www.texasattorneygeneral.gov/consumer-protection/file-consumer-complaint/consumer-privacy-rights/texas-data-privacy-and-security-act", "the Texas Attorney General"),
    # waze post
    "wz23": A("https://www.waze.com/discuss/t/waze-ads-update/305756", "Waze’s June 2023 announcement"),
    "wzhelp": A("https://support.google.com/wazeads", "Waze Ads Help"),
    "wzold": A("https://www.deepreach.com/media/waze-ads-makes-a-sudden-exit", "DeepReach"),
    "wz25": A("https://www.waze.com/discuss/t/waze-ads-are-back-in-the-united-states/386395", "Waze’s July 2025 announcement"),
    "pmaxwz": A("https://support.google.com/google-ads/answer/16710258?hl=en", "Google’s November 2025 announcement"),
    "pmaxsg": A("https://support.google.com/google-ads/answer/12971048?hl=en", "Google’s Performance Max for store goals page"),
    "sej": A("https://www.searchenginejournal.com/google-performance-max-adds-waze-ads-and-channel-reporting/560167/", "Search Engine Journal"),
    "tti": A("https://abc13.com/story/texas-traffic-delays-down-11-despite-more-travel-report-says/20082039/", "ABC13"),
    "tomtom": A("https://www.axios.com/local/houston/2025/01/24/tom-tom-travel-index-texas-traffic-congestion", "Axios Houston"),
}

L = lambda href, text: f'<a href="{href}">{text}</a>'  # noqa: E731

POSTS = [
    # ------------------------------------------------------------------ post 1: match types
    {
        "slug": "google-ads-match-types-explained",
        "title": "Google Ads Match Types Explained (Broad, Phrase, Exact) for 2027",
        "seo_title": "Google Ads Match Types Explained: Broad, Phrase, Exact",
        "desc": "One Houston keyword run through broad, phrase and exact match: which searches trigger it, how close variants and AI Max work now, and what to use by budget.",
        "category": "Paid ads",
        "icons": ["Google Ads", "Google", "Google Analytics"],
        "art": "b2",
        "hero": "search",
        "hero_alt": "Illustration of a search bar for Google Ads match types explained for Houston and The Woodlands businesses",
        "related": ["negative-keywords-list-houston-service-businesses", "performance-max-vs-search-campaigns-local", "google-ads-quality-score-lower-cost-per-click"],
        "sections": [
            (None, f"""<p>Two words: <i>ac repair</i>. Put them in a Google Ads campaign without any punctuation, with quotation marks, or in square brackets, and you get three very different campaigns. One will show up when someone in Spring types “ac not blowing cold air.” Another will show up for “ac repair cost.” The third waits for people who want, more or less, exactly that.</p>
<p><b>Short answer:</b> broad match shows your ad on searches related to your keyword, even ones that don’t contain its words. Phrase match needs the search to include your keyword’s meaning, with extra words allowed. Exact match needs the same meaning or intent. Broad belongs with Smart Bidding and solid conversion data. Most small accounts should start with phrase and exact.</p>
<!--fig:reach-->
<p>The rest of this page runs one keyword through all three match types for a hypothetical AC company in The Woodlands, shows which searches each one catches, and explains what changed in 2026 with close variants, AI Max and ads inside AI Overviews. Then it tells you what we’d set up at your budget.</p>"""),

            ("What are the three Google Ads match types?", f"""<p>Google lists three keyword matching options, and the punctuation you type decides which one you get, per {SRC['kmo']}. Broad match is the default. If you paste a list of keywords into a new ad group and don’t add anything, every one of them is broad.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Match type</th><th>How you type it</th><th>What Google says it matches</th><th>Control</th></tr></thead>
<tbody>
<tr><td>Broad</td><td>ac repair</td><td>Searches related to the keyword, including ones without its words</td><td>Least</td></tr>
<tr><td>Phrase</td><td>"ac repair"</td><td>Searches that include the meaning of the keyword, which can be more specific</td><td>Middle</td></tr>
<tr><td>Exact</td><td>[ac repair]</td><td>Searches with the same meaning or intent as the keyword</td><td>Most</td></tr>
</tbody></table></div>
<p>Notice the word “meaning” in two of those rows. Ten years ago phrase match meant the words in that order, and exact meant those words and nothing else. Neither is true anymore. Google matches on what it thinks the searcher meant, which is why your search terms report is full of queries you never typed.</p>
<p>Google also says reordered duplicates, like “red car” and “car red,” are treated as the same keyword, so there’s no point loading every word order into an ad group.</p>"""),

            ("One keyword, ten searches: the worked example", f"""<p>Say you run a residential HVAC company in The Woodlands. You serve Spring, Conroe, Magnolia and Tomball, and July is your Super Bowl. You add <i>ac repair</i> three ways. The table shows how ten real-world searches are likely to treat each version.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Someone searches</th><th>ac repair (broad)</th><th>"ac repair" (phrase)</th><th>[ac repair] (exact)</th></tr></thead>
<tbody>
<tr><td>ac repair</td><td>Yes</td><td>Yes</td><td>Yes</td></tr>
<tr><td>ac repairs</td><td>Yes</td><td>Yes</td><td>Yes (plural)</td></tr>
<tr><td>ac repair the woodlands</td><td>Yes</td><td>Yes</td><td>Sometimes</td></tr>
<tr><td>air conditioner repair near me</td><td>Yes</td><td>Likely (synonym)</td><td>Sometimes</td></tr>
<tr><td>ac repair cost spring tx</td><td>Yes</td><td>Yes</td><td>Unlikely</td></tr>
<tr><td>emergency ac repair 24 hour</td><td>Yes</td><td>Yes</td><td>Unlikely</td></tr>
<tr><td>ac not blowing cold air</td><td>Likely</td><td>No</td><td>No</td></tr>
<tr><td>how to repair ac myself</td><td>Likely</td><td>Possible</td><td>No</td></tr>
<tr><td>car ac repair conroe</td><td>Possible</td><td>Yes</td><td>No</td></tr>
<tr><td>hvac technician jobs houston</td><td>Possible</td><td>No</td><td>No</td></tr>
</tbody></table></div>
<p>This is an illustration built from Google’s own definitions, not a guarantee. Google makes the call search by search, and the same query can match one day and not the next. But the pattern holds up in the accounts we run.</p>
<p>Read the table by column. <b>Exact</b> catches the bullseye plus plurals, misspellings and some same-intent rewrites. It misses “emergency ac repair 24 hour,” which is a shame, because that’s a great search. <b>Phrase</b> catches nearly every commercial search with “ac repair” in it, and also the car AC shop in Conroe and a fair number of do-it-yourselfers. <b>Broad</b> catches everything phrase does, plus the symptom searches (“ac not blowing cold air”), which can be gold for a repair company, plus job seekers, which are pure waste.</p>
<p>That last point is the whole debate. Broad finds searches you didn’t think of. Some are better than your keyword list, and some are people who will never pay you. Whether broad makes money depends on whether Google can tell the two apart, and that depends on your conversion data.</p>"""),

            ("What counts as a close variant in Google Ads now?", f"""<p>Close variants let a keyword match searches that are similar but not identical, and every match type gets them. You can’t opt out, per {SRC['cv']}. For exact and phrase match, Google lists six kinds:</p>
<ul>
<li>Misspellings, singular or plural forms and stemming (“repairs,” “repairing”)</li>
<li>Reordered words with the same meaning</li>
<li>Added or removed function words, like “for” or “in”</li>
<li>Implied words, where the search leaves out something your keyword spells out</li>
<li>Synonyms and paraphrases (Google’s example: “bathing suits” matching “swimming suits”)</li>
<li>Searches with the same intent</li>
</ul>
<!--fig:variants-->
<p>Two consequences matter for a small budget. First, an exact match keyword is a starting point, so you still need to read the search terms. Second, the expansion only runs one way. Negative keywords don’t match close variants, per {SRC['neg']}. If you add <i>job</i> as a negative, you still need <i>jobs</i>, <i>hiring</i> and <i>career</i>. Google handles casing and misspellings on negatives, but plurals and synonyms are your problem.</p>"""),

            ("Broad match in 2027: Smart Bidding, AI Max and AI Overviews", f"""<p>Google’s position is blunt. Its help page says it’s “critical to use Smart Bidding with broad match,” because each search is different and bids should reflect the signals at auction time, per {SRC['kmo']}. Broad match with manual CPC is the worst of both worlds: wide matching and no system deciding which of those matches deserve money.</p>
<p>Three newer pieces change how broad match behaves:</p>
<p><b>The broad match campaign setting.</b> Turn it on and every keyword in the campaign becomes broad, including your phrase and exact keywords and anything you add later. It’s only available with conversion-based Smart Bidding, per {SRC['bmset']}. We don’t switch it on for small local accounts. Flipping one ad group is a test. Flipping the setting is a bet.</p>
<p><b>AI Max for Search.</b> AI Max is a bundle of settings on a Search campaign: search term matching (broad match plus keywordless matching), text customization that writes headline and description variations from your site and ads, and final URL expansion that can send clicks to whichever page Google thinks fits, per {SRC['aimax']}. Google says advertisers who turned it on typically saw 14% more conversions or conversion value at a similar CPA or ROAS, based on its own 2025 data. Treat that as Google’s number. The controls matter more to a local business: brand inclusions and exclusions, “locations of interest” at the ad group level, URL exclusions, and the option to switch search term matching off per ad group under Ad groups &gt; Settings &gt; AI Max, per {SRC['aimaxhow']}. Negative keywords still apply.</p>
<p><b>Ads in AI Overviews and AI Mode.</b> Until late 2026, an ad could only appear inside an AI Overview through broad match or keywordless targeting. Google rewrote its help page on Oct. 28, 2026, and confirmed in December that exact and phrase match keywords are now eligible when the search shows direct commercial intent, per {SRC['aio']}. Long, exploratory questions still go to broad and keywordless. For a plumber in Kingwood, that means “water heater replacement kingwood” can reach those placements on phrase match, and “why does my water heater make a popping noise” probably can’t.</p>
<!--fig:sides-->
<p>One more rule worth knowing. If a search is identical to one of your exact match keywords, that keyword wins over broad, phrase and Performance Max, per {SRC['kmo']}. So exact match keywords for your best searches act as a safety net under any broad or PMax experiment. If you run both campaign types, our {L('/blog/performance-max-vs-search-campaigns-local/', 'Performance Max vs. Search comparison')} covers how they split traffic.</p>"""),

            ("The negative keyword list that makes broad match safe to test", f"""<p>Every match type needs negatives. Broad needs more of them, sooner. Before any broad match keyword goes live in a Houston service account, we want a shared negative list attached that covers at least the basics below. Our full {L('/blog/negative-keywords-list-houston-service-businesses/', 'negative keyword list for Houston service businesses')} has a few hundred more, sorted by trade.</p>
<!--fig:negs-->
<p>Houston adds its own quirks. “Spring” is a town and a season, so “spring ac tune up” is fine but a broad keyword can also wander into unrelated spring-cleaning searches. “Katy” is a city and a first name. Big employers mean a lot of job searches; “hvac jobs houston” and “plumber apprentice houston” show up in almost every trade account we open. And if you serve only north of Beltway 8, a broad keyword can happily spend money on someone in Clear Lake or League City unless your location targeting stops it.</p>
<p>Location targeting deserves a look in campaign settings. Google’s default option, “Presence or interest,” includes people who have shown interest in your area, not only people in it, per {SRC['locopt']}. For a service-area business that can’t drive to Galveston, “Presence” is often the safer pick. AI Max adds “locations of interest” at the ad group level, which is another reason to check settings after you turn it on.</p>
<!--fig:map-->"""),

            ("Which match type should a small business use?", f"""<p>It depends less on philosophy than on two numbers: monthly budget and monthly conversions. The starting point we use is below. It’s our experience, not a Google rule, and it assumes calls and form fills are tracked properly. If they aren’t, fix that first with our guide to {L('/blog/track-form-submissions-phone-calls-ga4-google-ads/', 'tracking form submissions and phone calls in GA4 and Google Ads')}. Smart Bidding fed bad conversion data is broad match’s favorite way to lose money.</p>
<!--fig:budget-->
<p><b>Under about $1,500 a month.</b> Phrase and exact only. Tight ad groups by service, a shared negative list, and Maximize Conversions once tracking is solid (Maximize Clicks with a bid cap until then). You can’t afford to pay for Google’s learning at this budget, and at Houston click prices for trades, often $10 to $40 in our accounts, a few bad days eat the month. Our {L('/blog/google-ads-cost-per-click-houston-benchmarks/', 'Houston cost-per-click benchmarks')} break those prices down by industry.</p>
<p><b>About $1,500 to $5,000 a month.</b> Keep phrase and exact as the core. Once the account records roughly 30 or more real conversions a month, test broad in one ad group, usually your main service, with a target CPA and the exact match versions left in place. Run it as a Google Ads experiment if you can, so you get a fair comparison.</p>
<p><b>Over about $5,000 a month.</b> Broad match with Smart Bidding, or AI Max, usually earns a place. Keep exact match on your top ten searches, keep brand exclusions on, and read the search terms weekly for the first two months.</p>
<!--fig:decide-->"""),

            ("How to read the search terms report without losing an afternoon", f"""<p>The search terms report shows what people actually typed before they clicked. Find it in Google Ads under Campaigns &gt; Insights and reports &gt; Search terms. A newer account needs a weekly look. A stable one can go to every two weeks.</p>
<p>Sort by cost, not clicks. Then for each of the top 30 or so search terms, ask one question: would we be happy to get this call? If yes and it isn’t a keyword yet, add it as exact. If no, add the word that makes it wrong as a negative at the campaign or list level. Skip the long tail of one-click searches unless a pattern repeats.</p>
<p>The “Match type” column in that report tells you which version of the keyword caught the search. If almost everything junk came through one broad keyword, you have your answer about that keyword. If calls are fine but nobody books, the problem is probably past the click, and our post on {L('/blog/google-ads-not-converting-clicks-no-calls/', 'Google Ads clicks that don’t turn into calls')} picks up from there. For building the keyword list in the first place, start with our {L('/blog/keyword-research-for-small-business/', 'keyword research guide for small businesses')}.</p>
<p>Match types are one of the few settings in Google Ads where a small account can still out-think a big one. A Houston or The Woodlands business that picks match types to fit its budget and reads the search terms every week will spend less per lead than a competitor who left everything on broad and walked away. Our {L('/services/search-marketing/', 'search marketing team')} sets these up and checks them every week.</p>
<p>If your search terms report reads like a list of things you don’t sell, <a href="/contact/">get in touch</a>. Tell us your service area and monthly budget, and a senior strategist will lay out how we’d rebuild the keywords and match types.</p>"""),
        ],
        "faq": [
            ("Is phrase match better than exact match for a small budget?",
             "For most small local accounts we use both. Exact match keywords cover the searches you know are valuable and get priority when a search is identical to them. Phrase match catches longer searches like emergency, cost and town-name versions that exact often misses. Phrase brings in more junk, so it needs a negative keyword list and a weekly look at search terms, but it usually finds more good leads than exact alone."),
            ("Why is my exact match keyword showing for searches I didn’t add?",
             "Because exact match includes close variants, and you can’t turn them off. Google lets exact match keywords show for misspellings, plurals, reordered words, implied words, synonyms and searches it judges to have the same intent. That is why a keyword in brackets can still show for a differently worded search. Check the search terms report and add negatives for anything that doesn’t fit."),
            ("Do negative keywords match close variants in Google Ads?",
             "No. Google says negative keywords won’t match close variants or other expansions. If you add job as a negative keyword, the ad can still show for jobs, hiring or careers unless you add those too. Google does handle capitalization and misspellings for negatives, but singular, plural and synonym versions have to be added by hand, ideally to a shared negative keyword list."),
            ("Should I turn on AI Max for my Google Ads Search campaign?",
             "Only if conversion tracking is accurate and the campaign already gets steady conversions, usually 30 or more a month in our experience. AI Max expands matching beyond your keywords and can rewrite ad text and pick landing pages. Turn it on as an experiment, set brand exclusions and URL exclusions first, keep negatives in place, and switch search term matching off for any ad group where it brings in poor leads."),
            ("Can phrase match ads show in Google AI Overviews?",
             "Yes, since late 2026. Google updated its help page on October 28, 2026, and confirmed in December that exact and phrase match keywords can show ads in AI Overviews and AI Mode when the search has clear commercial intent. Longer, research-style questions still need broad match or keywordless targeting such as AI Max or Performance Max to be eligible for those placements."),
        ],
        "figures": {
            "reach": {
                "type": "columns",
                "title": "How far each match type reaches",
                "sub": "Share of related searches one keyword might show for",
                "labels": ["Exact", "Phrase", "Broad"],
                "values": [20, 50, 100],
                "highlight": [1],
                "y_label": "Relative reach",
                "note": "Illustrative example",
                "alt": "Column chart comparing reach of exact, phrase and broad match keywords for Google Ads in Houston and The Woodlands",
                "caption": "More reach means more chances to find good searches and more chances to pay for bad ones.",
            },
            "variants": {
                "type": "stats",
                "title": "Close variants in four numbers",
                "stats": [["6", "kinds of close variant exact match can show for"], ["0", "ways to opt out of close variants"], ["0", "close variants negative keywords will match"], ["Oct 28", "2026 help page change letting exact and phrase into AI Overviews"]],
                "note": "Sources: Google Ads Help, PPC Land",
                "alt": "Stats on Google Ads close variants and negative keywords for Houston and The Woodlands advertisers",
                "caption": "Matching got looser and negatives didn’t. Your negative list has to do the work.",
            },
            "sides": {
                "type": "compare",
                "neutral": True,
                "title": "Two sensible ways to build a campaign",
                "left": {"title": "Phrase and exact", "items": ["Works on small budgets", "You choose every search theme", "Misses some searches you never thought of", "Weekly search term review still needed", "Works with Maximize Clicks or Conversions"]},
                "right": {"title": "Broad with Smart Bidding", "items": ["Needs steady conversion volume", "Finds new searches on its own", "Wastes money if tracking is wrong", "Needs a strong negative keyword list", "Keep exact keywords as a safety net"]},
                "alt": "Comparison of phrase and exact match campaigns versus broad match with Smart Bidding for Google Ads in Houston and The Woodlands",
                "caption": "Both work. The deciding factor is how many conversions the account can feed the bidding.",
            },
            "negs": {
                "type": "checklist",
                "title": "Negatives to load before broad match goes live",
                "sub": "Starter list for a Houston home service account",
                "items": ["job, jobs, hiring, career, salary", "school, training, certification, apprentice", "diy, how to, youtube, manual", "free, cheap, used, parts (if you don’t sell parts)", "car, auto, truck for home trades", "Competitor names, if you don’t bid on them", "Towns you don’t serve, like Galveston or League City", "Commercial, industrial if you only do residential"],
                "alt": "Checklist of negative keywords for broad match Google Ads campaigns for home service businesses in Houston and The Woodlands",
                "caption": "Add plurals and synonyms yourself. Negatives don’t get close variants.",
            },
            "map": {
                "type": "map",
                "title": "A service area broad match can leak out of",
                "sub": "A Woodlands HVAC company serving the north side",
                "highlight": ["The Woodlands", "Spring", "Conroe", "Magnolia", "Tomball", "Shenandoah"],
                "note": "Illustrative example",
                "alt": "Map of a Google Ads service area around The Woodlands, Spring, Conroe, Magnolia and Tomball north of Houston",
                "caption": "Set location targeting to the area you can reach by truck, then check where clicks actually came from.",
            },
            "budget": {
                "type": "bars",
                "title": "How much of the budget we’d put on broad",
                "sub": "Starting point by monthly Google Ads spend",
                "items": [["Under $1,500 a month", 2, "0%"], ["$1,500 to $5,000, under 30 conversions", 2, "0%"], ["$1,500 to $5,000, 30+ conversions", 25, "~25%"], ["Over $5,000, 30+ conversions", 60, "~60%"]],
                "highlight": [2, 3],
                "note": "Our experience, not a Google benchmark",
                "alt": "Bar chart of recommended share of Google Ads budget on broad match by monthly spend for Houston and The Woodlands businesses",
                "caption": "Conversions decide it more than dollars. A big budget with broken tracking still gets 0%.",
            },
            "decide": {
                "type": "steps",
                "title": "Picking match types, in order",
                "sub": "The questions we ask before building an ad group",
                "steps": [["Is conversion tracking right?", "If calls and forms aren’t tracked, stay on phrase and exact. Fix tracking first."], ["30+ conversions a month?", "If not, broad match has too little data to learn from. Phrase and exact."], ["Shared negatives attached?", "Jobs, DIY, wrong towns, wrong services. Then consider a broad test."], ["Exact keywords on your best searches?", "They take priority over broad and PMax when identical, so add them first."], ["Run broad as an experiment", "Split traffic, compare cost per lead for four to six weeks, then decide."]],
                "alt": "Decision steps for choosing Google Ads match types for small businesses in Houston and The Woodlands",
                "caption": "Most small accounts stop at step two. That’s a fine place to stop.",
            },
        },
    },
    # ------------------------------------------------------------------ post 2: pixel + CAPI
    {
        "slug": "meta-pixel-conversions-api-explained",
        "title": "Meta Pixel and Conversions API Explained for Small Businesses",
        "seo_title": "Meta Pixel and Conversions API Explained (Small Business)",
        "desc": "What the Meta Pixel and Conversions API each do, the three ways to set them up, what Event Match Quality means, health-category limits and how to test it all.",
        "category": "Paid social",
        "icons": ["Meta", "Facebook", "Instagram"],
        "art": "b3",
        "hero": "browser",
        "hero_alt": "Illustration of a browser window for the Meta Pixel and Conversions API explained for Houston and The Woodlands small businesses",
        "related": ["why-facebook-ads-stopped-working", "facebook-lead-ads-bad-leads-fix-quality", "track-form-submissions-phone-calls-ga4-google-ads"],
        "sections": [
            (None, f"""<p>There’s a story going around Houston business owners that the Meta Pixel “stopped working” after Apple’s privacy changes, so Facebook ads can’t be tracked anymore. It’s half right. The pixel still works. It just misses more than it used to, because it lives in the visitor’s browser, and browsers, phones and ad blockers now get in its way.</p>
<p><b>Short answer:</b> the Meta Pixel is code on your website that reports actions, like a form fill or purchase, from the visitor’s browser to Meta. The Conversions API sends the same events from your server or website platform directly to Meta. Meta recommends running both, with matching event IDs so nothing is counted twice.</p>
<p>This page explains how the two fit together with a handful of diagrams, the three realistic ways to set them up, what the Event Match Quality score in Events Manager is telling you, where privacy rules limit what you can send, and how to test it before you trust it.</p>
<!--fig:flow-->"""),

            ("What’s the difference between the Meta Pixel and the Conversions API?", f"""<p>Think of them as two messengers carrying the same note. The pixel runs in the browser. It sees the page load, reads Meta’s browser cookies and fires when the visitor clicks submit. The Conversions API, which most people shorten to CAPI, runs on a server you or your platform control. It doesn’t care whether the visitor uses Safari with tracking protection or has an ad blocker, because the browser isn’t involved in sending it.</p>
<!--fig:sides-->
<p>Neither one is complete on its own. The pixel knows a lot about the browsing session but gets blocked. The server knows exactly what happened (the form really came in, the order really went through) but only knows who the person is if you send identifiers like a hashed email or phone number. Meta’s own guidance is to send the same events through both and let Meta stitch them together, per {SRC['capibp']}.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th></th><th>Meta Pixel</th><th>Conversions API</th></tr></thead>
<tbody>
<tr><td>Where it runs</td><td>Visitor’s browser</td><td>Your server, platform or cloud gateway</td></tr>
<tr><td>Blocked by ad blockers?</td><td>Often</td><td>No</td></tr>
<tr><td>Knows who the visitor is</td><td>Through Meta cookies when available</td><td>Through hashed email, phone and other data you send</td></tr>
<tr><td>Can send offline events</td><td>No</td><td>Yes, such as a lead that became a booked job</td></tr>
<tr><td>Setup effort</td><td>Low</td><td>Low to high, depending on the path</td></tr>
</tbody></table></div>
<p>If you’ve watched your Facebook results slide and wondered whether tracking is the cause, our post on {L('/blog/why-facebook-ads-stopped-working/', 'why Facebook ads stopped working')} covers the other usual suspects too.</p>"""),

            ("How one lead travels from your website to Meta", f"""<p>Picture a roofing company in Katy running a Meta campaign after a hailstorm. A homeowner taps the ad on Instagram, lands on the quote page and fills out the form. In the next few seconds, a healthy setup does the following.</p>
<p>The pixel fires a <b>Lead</b> event from the browser with an event ID, say <i>lead-48213</i>. At the same moment, the website (or its plugin, or a gateway) sends a <b>Lead</b> event to the Conversions API with the same event name, the same event ID, and the customer details from the form, hashed. Meta receives both, sees the identical name and ID, keeps one, and uses the combined information to match the lead to the person’s Facebook or Instagram account. That match is what lets the campaign learn which kind of person fills out forms.</p>
<p>Meta’s documentation says deduplication needs an identical <i>event_name</i> plus either an <i>event_id</i> or a combination of <i>external_id</i> and <i>fbp</i>, per {SRC['capibp']}. Get that wrong and every lead counts twice, which makes your cost per lead look wonderful and your optimization worse.</p>
<p>Now the leaky version, which is what we see in a lot of accounts we inherit.</p>
<!--fig:lost-->
<p>Every step down that funnel is a lead Meta never learns from. The campaign doesn’t only report fewer conversions. It optimizes toward the smaller, skewed group it can see. For most Houston advertisers, that’s why CAPI is worth the setup.</p>"""),

            ("Which Conversions API setup path fits your business?", f"""<p>Everything starts in Meta Events Manager, inside Business Suite. Your pixel may show up there as a “dataset,” which is Meta’s newer name for the same thing. To use CAPI you need the pixel ID and an access token, and Meta recommends generating the token in Events Manager, per {SRC['capistart']}. From there you have three realistic paths.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Path</th><th>Who it fits</th><th>What it takes</th><th>Ongoing cost</th></tr></thead>
<tbody>
<tr><td>Partner integration</td><td>Shopify, Wix and other platforms with a built-in Meta connection</td><td>Connect the platform’s Meta app or plugin and pick the data-sharing level</td><td>Usually none beyond the platform</td></tr>
<tr><td>Conversions API Gateway</td><td>Custom sites where no one wants to write code</td><td>Set up from Events Manager, hosted in your own AWS or Google Cloud account</td><td>Cloud hosting or partner fees</td></tr>
<tr><td>Direct or server-side tagging</td><td>Custom forms, CRMs, booking systems, multiple sites</td><td>A developer, or server-side Google Tag Manager</td><td>Developer time plus hosting</td></tr>
</tbody></table></div>
<p><b>Partner integration</b> is where we start whenever the site platform supports it. In Events Manager you choose to connect a data source and pick your platform, or you install the platform’s own Meta app. The trap is that partner integrations often only send ecommerce events. A Wix site for a dental office may send PageView and Purchase cleanly and send nothing at all when the appointment form is submitted. Check which events actually arrive.</p>
<p><b>Conversions API Gateway</b> is Meta’s no-code option. Meta says it can be set up without developer resources and runs in a cloud account the business owns, on AWS or Google Cloud, and that the only cost is the cloud resource or partner fees, per {SRC['capig']}. It mirrors your pixel events to the server side automatically. It’s a solid middle path for a custom WordPress site. Note who owns the cloud account, because whoever pays that bill controls your tracking.</p>
<p><b>Direct integration</b> means your developer sends events from your site’s back end or from server-side Tag Manager. It’s the most work and the most flexible. It’s also the only path that can easily send what happens after the form: the lead that turned into a booked appointment, the quote that closed. If your CRM tracks that, sending it back to Meta is the biggest upgrade most lead-gen accounts can make. Our post on {L('/blog/facebook-lead-ads-bad-leads-fix-quality/', 'fixing bad Facebook leads')} explains why optimizing on qualified leads beats optimizing on raw form fills.</p>
<!--fig:effort-->
<p>A word on Meta’s own lead forms, the instant forms that open inside Facebook or Instagram. Those submissions happen on Meta, so Meta sees them without any pixel. That’s why some owners assume they can skip all of this. Two problems. Your website traffic from every other campaign still needs tracking, and lead form campaigns tend to produce cheap, low-intent leads unless Meta knows which ones turned into customers. Meta can optimize lead form campaigns toward those better leads, but only if you send lead status back from your CRM. Same principle as the website: the more of the outcome you show Meta, the better it targets.</p>
<p>Whichever path you pick, write down where the setup lives, whose login controls it and which events it sends. When a Houston business switches web developers or agencies, tracking is the thing that silently breaks, because nobody knew the old plugin was doing it.</p>"""),

            ("What is Event Match Quality, and what’s a good score?", f"""<p>Event Match Quality, or EMQ, is a score from 1 to 10 that Meta gives each server event. It estimates how well the customer information you send can be matched to a Meta account, per {SRC['capibp']}. It’s currently available for web events only. You’ll find it on the dataset’s Overview page in Events Manager, next to each event, and Meta suggests aiming for 6.0 or higher, per {SRC['capiver']}.</p>
<!--fig:emq-->
<p>The score goes up when you send more, and better, identifiers with each event. Meta lists email, phone, first and last name and IP address among the high-quality parameters, and recommends sending the <i>fbp</i> and <i>fbc</i> browser IDs and an <i>external_id</i> when you have them, per {SRC['capibp']}. Personal details like email and phone have to be hashed before they’re sent; Meta’s Business SDK does that for you, and partner integrations and the Gateway handle it too.</p>
<p>The fastest EMQ win for a lead form is usually boring: make phone and email required fields and make sure the integration passes them along. The second is getting <i>fbc</i> through, which carries the click ID from the ad. A score of 4 on your Lead event usually means one of those is missing.</p>"""),

            ("What can’t you send? Health categories, Core Setup and Texas privacy law", f"""<p>Not every business gets the full toolkit. Meta sorts websites and apps that send events into categories, and health and wellness is one of them, per {SRC['stape']}. Since early 2025, advertisers in that category can face tiered limits, per {SRC['sel']}:</p>
<ul>
<li><b>Core Setup:</b> custom parameters and the parts of URLs after the domain are stripped, and automatic advanced matching is off.</li>
<li><b>Restricted standard events:</b> you can’t optimize campaigns for mid- and lower-funnel events such as add to cart and purchase. Stape reports Lead can be blocked too.</li>
<li><b>Full restriction:</b> no events shared from the site or app at all, in some or all regions.</li>
</ul>
<p>Core Setup can also apply to banking, lending, insurance and pharmaceutical sites, to accounts with repeated data-sharing warnings, or by choice, per {SRC['core']}. You’ll see it in Events Manager under the dataset’s settings.</p>
<p>In Greater Houston that touches a lot of advertisers: dental offices in Spring, med spas and IV therapy studios in The Woodlands, chiropractors in Sugar Land, the medical practices around the Texas Medical Center. If you’re in that group, don’t try to sneak health details through custom events. Send only what you’re allowed to send, consider Meta lead forms (which keep the conversion inside Meta), and measure booked appointments in your own systems. Our guides to {L('/blog/hipaa-compliant-marketing-healthcare-houston/', 'HIPAA-compliant marketing in Houston')} and {L('/blog/medical-practice-marketing-houston/', 'medical practice marketing')} cover the rest.</p>
<p>Texas adds its own layer. The Texas Data Privacy and Security Act took effect July 1, 2024. Most businesses that meet the SBA definition of small are exempt, but even they need a consumer’s consent before selling sensitive data, per {SRC['tdpsa']}. Your lawyer decides what that means for your tracking. Our job is to make sure the setup sends only what you’ve approved.</p>
<!--fig:never-->"""),

            ("How do you test that the pixel and Conversions API are working?", f"""<p>Don’t trust a green dot. Submit a real test, then check that Meta received it from both sources, once. Events Manager shows new server events within about 20 minutes, and each event’s details page has an Event Deduplication tab showing how much overlap Meta found between browser and server events, per {SRC['capiver']}.</p>
<!--fig:test-->
<p>Run this test after any website change, plugin update or form rebuild. A form plugin update is the most common reason a Lead event quietly stops in the accounts we take over. We also compare Meta’s Lead count against the form inbox once a month. They’ll never match exactly, but if Meta shows 40 leads and the inbox shows 90, something upstream is broken. For a full cross-check with Google’s side, see our guide to {L('/blog/track-form-submissions-phone-calls-ga4-google-ads/', 'tracking form submissions and phone calls')}.</p>
<p>Good tracking also makes {L('/blog/retargeting-explained/', 'retargeting')} work, since your audiences are built from the same events. And if your ad account gets flagged for sending data it shouldn’t, our post on a {L('/blog/meta-ad-account-disabled-restricted-fix/', 'disabled or restricted Meta ad account')} is the next stop.</p>
<p>The pixel and CAPI aren’t the exciting part of Facebook and Instagram advertising. They decide whether everything else works. For most Houston and The Woodlands businesses, setup is a few hours, and the payoff is a campaign that learns from the leads you actually got. Our {L('/services/paid-social-advertising/', 'paid social team')} builds and tests this before any campaign spends a dollar.</p>
<p>If Meta’s lead count and your inbox disagree and you can’t tell why, <a href="/contact/">get in touch</a>. Tell us what platform your site runs on and what counts as a good lead, and a senior strategist will map out the tracking setup that fits.</p>"""),
        ],
        "faq": [
            ("Do I still need the Meta Pixel if I set up the Conversions API?",
             "Yes, in almost every case. Meta recommends sending the same events from both the pixel and the Conversions API, with matching event names and event IDs so Meta can remove duplicates. The pixel captures browser details like Meta cookies and click IDs that improve matching, and the Conversions API fills in events the browser misses because of ad blockers or privacy settings. Together they give Meta a more complete picture."),
            ("Why are my Meta leads being counted twice?",
             "Usually because the pixel and the Conversions API are both sending the Lead event without a matching event ID, so Meta can’t tell they describe the same form fill. Make sure both send the identical event name and the same event ID for each submission. Then check the Event Deduplication tab in Events Manager to confirm Meta is now merging them instead of counting each one separately."),
            ("How much does the Meta Conversions API Gateway cost?",
             "Meta doesn’t charge for the Gateway itself. It runs in a cloud account your business owns on Amazon Web Services or Google Cloud, or through a hosting partner, and you pay that provider’s hosting fees. The amount depends on traffic and setup. Make sure the cloud account is in your company’s name, since whoever controls that account controls your tracking."),
            ("Why does Meta say my website is in the health and wellness category?",
             "Meta categorizes websites and apps that send events through its business tools, and it may place businesses like dental offices, med spas, clinics, supplement brands and telehealth services in health and wellness. That category can strip URL details and custom parameters or block optimizing for lower-funnel events. You can review the category in Events Manager. If it looks wrong, ask Meta for a review rather than trying to work around it."),
            ("Can I set up the Meta Conversions API on WordPress without a developer?",
             "Often, yes. Meta’s Conversions API Gateway is designed to be set up from Events Manager without code, and several WordPress plugins offer Conversions API connections. The catch is that many plugins only send ecommerce events, not contact or quote form submissions. After setup, submit a test form and confirm in Events Manager that the Lead event arrives from both the browser and the server."),
        ],
        "figures": {
            "flow": {
                "type": "steps",
                "title": "One form fill, two messengers",
                "sub": "What a healthy pixel and Conversions API setup sends to Meta",
                "steps": [["Visitor submits your form", "A homeowner in Katy fills out the quote form after tapping your ad."], ["Pixel fires from the browser", "Lead event with event ID lead-48213, plus Meta’s browser cookies."], ["Server sends the same event", "Lead event, same event ID, with hashed email and phone from the form."], ["Meta deduplicates", "Same name and ID, so it keeps one event and merges the details."], ["Meta matches and learns", "The lead is tied to an account, and the campaign learns who converts."]],
                "alt": "Diagram of how the Meta Pixel and Conversions API send a lead event for a Houston and The Woodlands small business website",
                "caption": "If either messenger gets blocked, the other one still delivers the note.",
            },
            "sides": {
                "type": "compare",
                "neutral": True,
                "title": "What each one is good at",
                "left": {"title": "Meta Pixel", "items": ["Runs in the visitor’s browser", "Reads Meta cookies and click IDs", "Easy to install", "Blocked by some browsers and ad blockers", "Can’t see what happens after the visit"]},
                "right": {"title": "Conversions API", "items": ["Runs on a server or platform", "Not affected by ad blockers", "Needs hashed customer data to match", "Can send offline and CRM events", "Setup ranges from easy to developer work"]},
                "alt": "Comparison of the Meta Pixel and the Conversions API for small business tracking in Houston and The Woodlands",
                "caption": "Two halves of the same picture. Meta asks for both.",
            },
            "lost": {
                "type": "funnel",
                "title": "Where pixel-only leads go missing",
                "stages": [["Forms submitted", "100"], ["Pixel loaded and fired", "82"], ["Not blocked by browser", "70"], ["Matched to a Meta account", "55"], ["Credited to the right ad", "48"]],
                "note": "Illustrative example",
                "alt": "Funnel showing how Meta Pixel lead events get lost before reaching Meta for Houston and The Woodlands advertisers",
                "caption": "The campaign optimizes toward the 48 it can see. The other 52 still paid you.",
            },
            "effort": {
                "type": "bars",
                "title": "Setup time by path",
                "sub": "Hours for a typical small business site, including testing",
                "items": [["Partner integration", 2, "1-3 hrs"], ["Conversions API Gateway", 5, "3-6 hrs"], ["Direct or server-side tagging", 20, "10-30 hrs"]],
                "highlight": [0],
                "note": "Our experience, not a Meta estimate",
                "alt": "Bar chart of setup time for Meta Conversions API paths for small businesses in Houston and The Woodlands",
                "caption": "Start with the shortest path that sends the events you actually need.",
            },
            "emq": {
                "type": "stats",
                "title": "Event Match Quality basics",
                "stats": [["1-10", "EMQ scale for each server event"], ["6.0+", "the score Meta suggests aiming for"], ["20 min", "how soon test events show in Events Manager"], ["Web", "the only events EMQ currently scores"]],
                "note": "Source: Meta for Developers",
                "alt": "Stats on Meta Event Match Quality scores for Conversions API setups at Houston and The Woodlands businesses",
                "caption": "Low scores almost always trace back to missing email, phone or click ID.",
            },
            "never": {
                "type": "checklist",
                "title": "Keep these out of Meta events",
                "sub": "Especially for health, legal and financial businesses",
                "items": ["Diagnoses, treatments or procedure names in URLs", "Form answers about symptoms or conditions", "Insurance or account numbers", "Unhashed email or phone numbers", "Custom parameters that reveal a service category", "Event names that describe a medical service", "Data from people who haven’t agreed to your privacy policy"],
                "alt": "Checklist of data Houston and The Woodlands health and financial businesses should never send to the Meta Pixel or Conversions API",
                "caption": "If you wouldn’t print it on a postcard, don’t put it in an event.",
            },
            "test": {
                "type": "steps",
                "title": "A 15-minute test",
                "sub": "Do this after every site or form change",
                "steps": [["Open Events Manager", "Pick the dataset, then the Test events tab."], ["Submit a real test", "Use your own phone, off Wi-Fi, through the actual form."], ["Look for two sources", "The Lead should arrive once from the browser and once from the server."], ["Check deduplication", "In the event’s details, the Event Deduplication tab should show overlap."], ["Check EMQ next day", "Aim for 6.0 or better on Lead. Lower means missing data."]],
                "alt": "Steps to test the Meta Pixel and Conversions API on a Houston or The Woodlands small business website",
                "caption": "Then compare Meta’s lead count with your inbox once a month.",
            },
        },
    },
    # ------------------------------------------------------------------ post 3: waze ads
    {
        "slug": "waze-ads-local-business",
        "title": "Waze Ads for Local Businesses: Are They Worth It in Houston?",
        "seo_title": "Waze Ads for Local Businesses: Worth It in Houston?",
        "desc": "Our verdict on Waze ads for Houston businesses: how buying works now through Google Performance Max, who it fits, what it costs and the commute angle.",
        "category": "Paid ads",
        "icons": ["Google Ads", "Google Business Profile", "Google"],
        "art": "b4",
        "hero": "car",
        "hero_alt": "Illustration of a car for Waze ads for local businesses in Houston and The Woodlands",
        "related": ["geo-fencing-ads-target-customers-nearby", "performance-max-vs-search-campaigns-local", "rank-in-google-map-pack-houston"],
        "sections": [
            (None, f"""<p><b>Our verdict:</b> Waze ads are worth it for a Houston business people drive to on impulse, like a coffee shop, drive-thru, car wash, quick lube or tire shop near a busy road. They aren’t worth chasing for service-area businesses like plumbers or roofers. And you can’t buy Waze on its own anymore. It comes inside a Google Performance Max campaign.</p>
<p>That last part trips up most owners who search for this. Plenty of pages still describe a Waze Ads dashboard with its own minimum spend and pin formats. That product was wound down in 2023. Today, Waze placements are one channel inside Google Ads, and you get them by running Performance Max for store goals with your Google Business Profile locations linked.</p>
<!--fig:verdict-->
<p>Below: what happened to the old platform, how the current version works, which kinds of Houston and The Woodlands businesses it suits, why our commute makes it more interesting here than in most cities, and how to tell whether it paid off.</p>"""),

            ("Can you still buy Waze ads on your own?", f"""<p>Not as a stand-alone product, as far as we can find. The short history:</p>
<!--fig:timeline-->
<p>Waze announced in June 2023 that it would move its advertising to Google Ads technology and wind down the existing Waze Ads product, per {SRC['wz23']}. Waze’s help center says it stopped providing Waze Ads after Aug. 31, 2023, including for orders booked to run past that date, and pointed advertisers to Performance Max for store goals in the meantime, per {SRC['wzhelp']}. The old product had Branded Pins, Promoted Search and Zero-Speed Takeovers (the full-screen ad that showed when a car stopped), per {SRC['wzold']}.</p>
<p>In July 2025 Waze said its new ad experience was live for all U.S. users and “fully integrated with the Google Ads campaign platform,” per {SRC['wz25']}. On Nov. 6, 2025, Google added Waze inventory to Performance Max campaigns with store goals in the U.S., showing businesses as “Promoted Places in Navigation” pins, with no extra setup required, per {SRC['pmaxwz']}.</p>
<p>So if a vendor quotes you a Waze-only package with a fixed monthly minimum, ask exactly what they’re buying. It may be a Performance Max campaign with a markup, or an old price sheet. Either way, you should be able to see the campaign in a Google Ads account your business owns.</p>"""),

            ("How do Waze ads work now?", f"""<p>Your business shows up as a branded square pin on a driver’s route, inviting them to stop by. Tapping it shows business details such as the location and directions, per {SRC['pmaxsg']}. Waze’s own announcement adds that drivers can start a drive to the place or add it as a stop.</p>
<p>The rules that matter, from {SRC['pmaxsg']}:</p>
<ul>
<li>You need store locations in the campaign, by linking your Google Business Profile or choosing affiliate locations.</li>
<li>Waze pins are available when the campaign bids on local actions (directions), either alone or along with store visits or store sales.</li>
<li>The same campaign also runs on Google Maps, Search, YouTube, Display, Business Profiles and Gmail. You can’t limit it to Maps alone, and there’s no Waze-only switch.</li>
<li>Google uses your existing assets, so there’s no separate Waze creative to make.</li>
</ul>
<!--fig:oldnew-->
<div class="tbl bp-tbl"><table>
<thead><tr><th></th><th>Old Waze Ads (to Aug. 2023)</th><th>Waze inside Performance Max (now)</th></tr></thead>
<tbody>
<tr><td>Where you buy</td><td>Waze’s own platform or sales team</td><td>Google Ads, Performance Max for store goals</td></tr>
<tr><td>Formats</td><td>Branded Pins, Promoted Search, Zero-Speed Takeovers</td><td>Promoted Places pins on the route</td></tr>
<tr><td>Waze-only budget</td><td>Yes</td><td>No, shared across Google channels</td></tr>
<tr><td>Location source</td><td>Waze venue data</td><td>Google Business Profile or affiliate locations</td></tr>
<tr><td>Goal</td><td>Impressions and navigations</td><td>Directions, store visits or store sales</td></tr>
</tbody></table></div>
<p>This changes the question. You’re no longer deciding whether to buy Waze. You’re deciding whether a Performance Max for store goals campaign makes sense for your location, with Waze as one of the places it shows. If you’re weighing that against regular Search, our post on {L('/blog/performance-max-vs-search-campaigns-local/', 'Performance Max vs. Search for local businesses')} goes deeper.</p>"""),

            ("Who are Waze ads a good fit for in Houston?", f"""<p>The pin works when a driver can see it, decide in a few seconds and pull in within a few minutes. That rules a lot of businesses in and a lot out.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Business</th><th>Fit</th><th>Why</th></tr></thead>
<tbody>
<tr><td>Coffee, breakfast, drive-thru food</td><td>Strong</td><td>Impulse stops on the morning and evening commute</td></tr>
<tr><td>Car wash, quick lube, tires, auto parts</td><td>Strong</td><td>The customer is already in the car</td></tr>
<tr><td>Gas station, convenience, liquor store</td><td>Strong</td><td>Route-based, low-consideration purchase</td></tr>
<tr><td>Retail with a storefront, garden centers</td><td>Moderate</td><td>Works for weekend errands and promotions</td></tr>
<tr><td>Restaurants (sit-down)</td><td>Moderate</td><td>Dinner-time decisions on the drive home</td></tr>
<tr><td>Urgent care, pharmacies</td><td>Moderate</td><td>Real need near the route, but few impulse visits</td></tr>
<tr><td>Dentists, lawyers, med spas</td><td>Weak</td><td>Appointments are booked ahead, not on the road</td></tr>
<tr><td>Plumbers, roofers, HVAC, pest control</td><td>Skip</td><td>You go to the customer; nobody drives to you</td></tr>
</tbody></table></div>
<!--fig:fit-->
<p>A useful test: would a stranger stop at your place today if they saw it from the highway? If yes, Waze can help. If they’d need to read reviews, compare quotes or book a time, put the budget into search and your Google Business Profile first. Our guide to {L('/blog/rank-in-google-map-pack-houston/', 'ranking in the Google Map Pack in Houston')} covers the free side of that, and {L('/blog/get-found-near-me-google/', 'getting found for “near me” searches')} covers the rest.</p>
<p>Multi-location brands get more out of it than single shops. A franchise with eight drive-thrus between Conroe and Pearland can run one store goals campaign across all of them, and Google shifts budget toward the locations and hours that produce visits. A single location gets the same tools with far less data to learn from, so its test needs more patience. If you run several locations, our guide to {L('/blog/multi-location-local-seo-houston-franchises/', 'local SEO for multi-location businesses')} covers the listing side.</p>"""),

            ("Why drive time makes Waze more interesting in Houston", f"""<p>Houston drivers spend a lot of time in the car looking at a screen that isn’t their phone’s home screen. The Galleria stretch of the West Loop topped the state’s list of the 100 most congested road segments again in 2026, Harris County held five of the top six, and the average Houston commuter lost about 77 hours to traffic in 2024 data versus a national average of 63, per {SRC['tti']}. TomTom put Houston’s rush-hour loss at 47 hours per driver in 2024, per {SRC['tomtom']}. Different methods, same message: our drivers are on the road a long time.</p>
<!--fig:hours-->
<p>That’s more pin impressions per driver, and more drives where the route passes your door twice a day. The corridors where we’d think hardest about Waze are the commuter spines: I-45 between The Woodlands and downtown, 290 through Cypress, I-10 through Katy, 59/69 through Kingwood and Humble and down to Sugar Land, and the Grand Parkway that ties the suburbs together.</p>
<!--fig:map-->
<p>Picture a coffee shop just off I-45 at Research Forest in The Woodlands. Its customers are northbound in the afternoon and southbound at 6:45 a.m., heading to downtown or the Medical Center. A pin on that route at the right time is close to a free sample of the shop’s best location advantage. Now picture a law firm in a Galleria office tower. The pin shows up to the same traffic jam, but nobody in it is going to pull over for a consultation.</p>
<p>Weather matters too. When a freeze is forecast or a storm is heading in, Houstonians drive to buy things: faucet covers, generators, batteries, ice, gas. Hardware stores and auto parts shops near major roads see their best Waze days in exactly the weeks most businesses go quiet.</p>"""),

            ("How we’d set up a first Waze test", f"""<p>Say you own a car wash on 290 in Cypress and a second one off the Grand Parkway in Katy. This is roughly how we’d get you onto Waze without wasting the first month.</p>
<p><b>1. Fix the listings first.</b> Both locations need verified Google Business Profiles with the right address, pin placement, hours and category. The Waze pin pulls from them. If the map pin sits on the wrong side of the feeder road, drivers will miss the turn, and you’ll pay for directions that end in a U-turn. Our post on {L('/blog/google-business-profile-number-one-asset/', 'why your Google Business Profile is your top asset')} covers the cleanup.</p>
<p><b>2. Link the profiles to Google Ads.</b> The Business Profile has to be linked to the ad account so the campaign can use your locations. If you have several locations under one owner, use a Business Profile group so new locations don’t need separate setup.</p>
<p><b>3. Build a Performance Max campaign with store goals.</b> Bid on local actions (directions), alone or along with store visits. That’s what makes the campaign eligible for Waze pins, per {SRC['pmaxsg']}. Leave website conversions out of this campaign so Google isn’t pulled toward online leads.</p>
<p><b>4. Give it real assets.</b> Photos of the actual building from the road, the logo, short headlines that say what you are and why to stop (“Express wash, 5 minutes, off 290”), and a promotion if you have one. The same assets feed Maps, YouTube and Display, so don’t skimp because Waze is your main interest.</p>
<p><b>5. Set the radius by drive time, not miles.</b> Google can set the radius automatically based on travel distance, population density and nearby competitors, per {SRC['pmaxsg']}. That’s usually a sensible start. In Houston, 3 miles along I-10 and 3 miles across side streets in Cypress are very different drives, so check where actions come from after the first month.</p>
<p><b>6. Ask the right questions if someone else runs it.</b> Whose Google Ads account is it in? Can you see channel performance? What’s the goal, and what did the store’s sales do? An agency that can’t answer those is selling you a pin, not a result.</p>
<p>Nothing here is Waze-specific, and that’s the point. A good store goals campaign wins on Maps and Waze for the same reasons: accurate locations, a reason to stop and honest measurement.</p>"""),

            ("What do Waze ads cost, and how do you know if they worked?", f"""<p>There’s no Waze-specific minimum in Google Ads. You set a Performance Max campaign budget, and Google decides how much of it goes to Waze versus Maps, Search, YouTube and the rest. In our experience, a single-location Houston business needs roughly $1,000 to $3,000 a month in a store goals campaign to give it enough data to learn, and multi-location brands scale from there. That’s a starting range, not a price list.</p>
<p>Measurement follows the goal you choose. Direction clicks are the simplest. Store visits are modeled by Google and need enough foot traffic and data before they report. Store sales need offline sales data. Google also rolled out channel performance reporting in Performance Max in November 2025, which shows how results split across channels, per {SRC['sej']}.</p>
<!--fig:path-->
<p>What we’d track, every month:</p>
<ul>
<li>Direction clicks and calls from the campaign, by location</li>
<li>Store visits, once Google reports them</li>
<li>Channel performance, to see how much the campaign is leaning on Maps and Waze versus YouTube and Display</li>
<li>Your own numbers: transactions per day, and a simple “how did you hear about us” at the register for a few weeks</li>
</ul>
<p>Run it at least eight weeks before judging. Performance Max spends the first few weeks learning, and Houston has a lot of seasonal noise, from rodeo traffic in March to back-to-school in August.</p>
<p>If Waze isn’t a fit, other ways to reach people near your location include {L('/blog/geo-fencing-ads-target-customers-nearby/', 'geo-fencing ads')}, {L('/blog/billboard-advertising-cost-houston/', 'billboards along the same corridors')} and a well-kept {L('/blog/google-business-profile-number-one-asset/', 'Google Business Profile')}. Apple Maps users are reached through {L('/blog/apple-business-connect-bing-places-houston/', 'Apple Business Connect')}, not Waze.</p>
<p>For the right business in Houston or The Woodlands, a pin on the commute is cheap reach that turns into real visits. For the wrong one, it’s a line item that looks busy. Our {L('/services/search-marketing/', 'search marketing team')} builds store goals campaigns, and our {L('/services/ctv-ooh-streaming-radio/', 'streaming, radio and billboard team')} handles the rest of the drive.</p>
<p>If you have a storefront near a busy Houston road and want to know whether Waze and Maps would earn their budget, <a href="/contact/">get in touch</a>. Tell us your locations and what a typical visit is worth, and a senior strategist will put together a plan.</p>"""),
        ],
        "faq": [
            ("Does Waze still have its own ads manager?",
             "Not that we can find. Waze wound down its original Waze Ads product after August 31, 2023, and moved advertising to Google Ads technology. Since November 2025, U.S. businesses reach Waze drivers through Google’s Performance Max campaigns with store goals, where the business appears as a branded pin on the driver’s route. You manage it in Google Ads, not in a separate Waze dashboard."),
            ("What is the minimum budget for Waze ads?",
             "There is no separate Waze minimum. Waze placements come inside a Performance Max for store goals campaign in Google Ads, and you set one budget that Google spreads across Waze, Google Maps, Search, YouTube and other channels. In our experience, a single Houston location needs roughly one to three thousand dollars a month in that campaign for it to learn properly, though results vary by business."),
            ("How do I get my business pin to show up on Waze?",
             "Link your Google Business Profile to Google Ads, then create a Performance Max campaign with store goals that bids on local actions such as directions, alone or with store visits or store sales. Waze promoted pins are only available with that bidding setup. Make sure your Business Profile address, hours and category are accurate first, since the pin pulls from your location details."),
            ("Are Waze ads good for home service businesses like plumbers?",
             "Usually not. Waze pins work best when a driver can decide to stop at your location in a few minutes, like a coffee shop, car wash or tire store. Plumbers, roofers, HVAC and pest control companies travel to the customer, so a pin on someone’s commute rarely turns into a job. Search ads, Local Services Ads and a strong Google Business Profile are better uses of that budget."),
            ("Can I advertise only on Waze and not on other Google channels?",
             "No. Performance Max for store goals runs across Google Maps, Waze, Search, YouTube, Display, Business Profiles and Gmail, and Google says you can’t serve ads exclusively on Maps. There is no Waze-only setting either. You can influence the mix with your goals, assets and location targeting, and the channel performance report shows how results split across those placements."),
        ],
        "figures": {
            "verdict": {
                "type": "stats",
                "title": "Waze ads in four facts",
                "stats": [["Aug 31", "2023: last day of the old Waze Ads product"], ["Nov 6", "2025: Waze added to Performance Max store goals"], ["$0", "separate Waze minimum; one Google Ads budget"], ["77 hrs", "lost to traffic per Houston commuter a year"]],
                "note": "Sources: Waze, Google Ads Help, Texas A&M Transportation Institute via ABC13",
                "alt": "Key facts about Waze ads for local businesses in Houston and The Woodlands, from the old platform to Performance Max",
                "caption": "The product changed. Houston traffic didn’t.",
            },
            "timeline": {
                "type": "steps",
                "title": "What happened to Waze Ads",
                "sub": "From its own platform to a channel inside Google Ads",
                "steps": [["June 2023", "Waze announces it will move ads to Google Ads technology."], ["Aug. 31, 2023", "The old Waze Ads product stops serving, including booked orders."], ["2023 to 2025", "Waze points advertisers to Performance Max for store goals."], ["July 2025", "New Waze ads live for all U.S. users, integrated with Google Ads."], ["Nov. 6, 2025", "Waze pins added to Performance Max store goals campaigns."]],
                "alt": "Timeline of Waze Ads changes from 2023 to 2025 for local businesses in Houston and The Woodlands",
                "caption": "Any price sheet older than 2023 describes a product that no longer exists.",
            },
            "oldnew": {
                "type": "compare",
                "title": "Old Waze Ads vs. Waze today",
                "neutral": True,
                "left": {"title": "Old Waze Ads platform", "items": ["Retired after Aug. 31, 2023", "Separate dashboard and budget", "Pins, search ads and takeovers", "Waze venue data for locations", "Reported impressions and navigations"]},
                "right": {"title": "Waze in Performance Max", "items": ["Live in the U.S. since Nov. 2025", "Bought in Google Ads", "Promoted pins on the driver’s route", "Uses your Google Business Profile", "Optimizes for directions and visits"]},
                "alt": "Comparison of the retired Waze Ads platform and Waze ads in Google Performance Max for Houston and The Woodlands businesses",
                "caption": "The right side is the only one you can actually buy.",
            },
            "fit": {
                "type": "checklist",
                "title": "Waze is worth testing if",
                "sub": "Check most of these before spending",
                "items": ["People drive to your location, not the other way around", "You’re within a few minutes of a major road", "A visit can be decided in seconds, not days", "Your Google Business Profile is verified and accurate", "Your hours cover commute times", "You can track visits or sales per location", "You can fund a Performance Max campaign for 8+ weeks"],
                "alt": "Checklist for whether Waze ads fit a local business in Houston and The Woodlands",
                "caption": "Miss the first two and the rest don’t matter.",
            },
            "hours": {
                "type": "columns",
                "title": "Hours lost to traffic per commuter, per year",
                "sub": "Texas A&M Transportation Institute, 2024 data",
                "labels": ["Houston", "U.S. average"],
                "values": [77, 63],
                "highlight": [0],
                "y_label": "Hours",
                "note": "Source: Urban Mobility Report via ABC13",
                "alt": "Column chart comparing hours lost to traffic for Houston commuters and the U.S. average, relevant to Waze ads in Houston and The Woodlands",
                "caption": "Fourteen more hours a year in the car is fourteen more hours on a map.",
            },
            "map": {
                "type": "map",
                "title": "Commuter corridors to think about",
                "sub": "Where a pin on the route reaches the most daily drivers",
                "highlight": ["The Woodlands", "Spring", "Cypress", "Katy", "Kingwood", "Humble", "Sugar Land", "Galleria"],
                "alt": "Map of Houston commuter corridors including I-45, 290, I-10, 59/69 and the Grand Parkway for Waze ads near The Woodlands",
                "caption": "Pick locations by the road outside, not the zip code.",
            },
            "path": {
                "type": "funnel",
                "title": "From pin to purchase",
                "stages": [["Pin shown on a route", "10,000"], ["Pin tapped", "150"], ["Directions or stop added", "60"], ["Visit to the location", "35"], ["Purchase", "25"]],
                "note": "Illustrative example",
                "alt": "Funnel from Waze ad pin impression to store visit and purchase for a Houston or The Woodlands business",
                "caption": "Measure the bottom two rows. The top one only tells you the pin ran.",
            },
        },
    },
]
