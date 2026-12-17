"""Batch 23 (module w_b): three beginner explainers for broad searches: what SEO is (one running analogy plus a "how
Google decides" walkthrough), what PPC is (one $1,000 followed through a campaign), and digital marketing for
beginners (glossary meets map: six parts, how they connect, where to start).

Research, SEO post: Google Search Central, "In-depth guide to how Google Search works" (crawling, indexing, serving;
"Google doesn't accept payment to crawl a site more frequently, or rank it higher"); Google's SEO Starter Guide (SEO
is "about helping search engines understand your content"; changes can take "a few hours" to "several months"; the
keywords meta tag isn't used); Google's "Creating helpful, reliable, people-first content" (E-E-A-T, trust most
important); Google's "AI features and your website" (AI Overviews optimization is still SEO; no llms.txt or special
markup needed); Google Business Profile help, "Tips to improve your local ranking" (relevance, distance, prominence;
"no way to request or pay for a better local ranking"); StatCounter US search engine share, November 2026 (Google
84.58%, Bing 10.3%); BrightLocal Local Consumer Review Survey 2026 (97% read reviews for local businesses; 68% want
4+ stars).

Research, PPC post: Google Ads help on Ad Rank (six factors; actual cost "often less" than max bid), actual CPC
(least needed to beat the Ad Rank of the advertiser below, or the reserve price), Quality Score (1-10; three
components; "not an input in the ad auction"), and average daily budgets (up to 2x daily, 30.4x monthly);
WordStream/LocaliQ 2026 Google Ads benchmarks (13,474 US search campaigns, April 2025 to March 2026; all-industry
median CPC $5.42, CTR 6.64%, conversion rate 8.18%, CPL $66.69; Home & Home Improvement CPC $8.33, CVR 8.05%, CPL
$90.92); StatCounter (Bing 10.3% US share, Nov. 2026). The campaign, auction table and sales math are labeled
illustrative; the Ad Rank math is a classroom simplification, since Google doesn't publish the formula.

Research, beginner post: Pew Research Center social media fact sheet (survey Jan. 30 to June 18, 2026: YouTube 84%,
Facebook 70%, Instagram 51%, TikTok 37%, LinkedIn 31%, Nextdoor 18%); Census Bureau Vintage 2025 metro and county
estimates (Houston-Pasadena-The Woodlands 7,904,627 on July 1, 2025, up 126,720, the largest numeric gain of any
metro; Montgomery County 781,194); Google Business Profile help ("at no charge"); FTC CAN-SPAM compliance guide
(opt-outs honored within 10 business days, physical address required); BrightLocal 2026 (97% read reviews). The
CAN-SPAM per-email penalty is adjusted for inflation each year, so it was left out.
"""

A = lambda url, name: f'<a href="{url}" target="_blank" rel="noopener">{name}</a>'  # noqa: E731

SRC = {
    # SEO post
    "how": A("https://developers.google.com/search/docs/fundamentals/how-search-works", "Google’s own guide to how Search works"),
    "starter": A("https://developers.google.com/search/docs/fundamentals/seo-starter-guide", "Google’s SEO Starter Guide"),
    "helpful": A("https://developers.google.com/search/docs/fundamentals/creating-helpful-content", "Google’s guidance on helpful content"),
    "ai": A("https://developers.google.com/search/docs/appearance/ai-features", "Google’s page on AI features and your website"),
    "local": A("https://support.google.com/business/answer/7091", "Google Business Profile help"),
    "statc": A("https://gs.statcounter.com/search-engine-market-share/all/united-states-of-america", "StatCounter"),
    "bl": A("https://www.brightlocal.com/research/local-consumer-review-survey/", "BrightLocal’s 2026 Local Consumer Review Survey"),
    # PPC post
    "adrank": A("https://support.google.com/google-ads/answer/1722122?hl=en", "Google Ads help on Ad Rank"),
    "cpc": A("https://support.google.com/google-ads/answer/6297?hl=en", "Google’s definition of actual CPC"),
    "qs": A("https://support.google.com/google-ads/answer/6167118?hl=en", "Google’s Quality Score page"),
    "neg": A("https://support.google.com/google-ads/answer/2453972?hl=en", "Google’s page on negative keywords"),
    "budget": A("https://support.google.com/google-ads/answer/6385083?hl=en", "Google’s page on average daily budgets"),
    "ws": A("https://www.wordstream.com/blog/2026-google-ads-benchmarks", "WordStream’s 2026 Google Ads benchmarks"),
    # beginner post
    "pew": A("https://www.pewresearch.org/internet/fact-sheet/social-media/", "Pew Research Center"),
    "census": A("https://census.gov/newsroom/press-releases/2026/2025-popest-metro-micro-counties.html", "the Census Bureau"),
    "gbp": A("https://support.google.com/business/answer/3038063?hl=en", "Google"),
    "gbprev": A("https://support.google.com/business/answer/3474122?hl=en", "Google’s review policy"),
    "ftc": A("https://www.ftc.gov/news-events/news/press-releases/2024/08/federal-trade-commission-announces-final-rule-banning-fake-reviews-testimonials", "FTC’s rule on fake reviews"),
    "canspam": A("https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business", "the FTC’s CAN-SPAM guide"),
}

L = lambda href, text: f'<a href="{href}">{text}</a>'  # noqa: E731

POSTS = [
    # ------------------------------------------------------------------ post 1: what is SEO
    {
        "slug": "what-is-seo-small-business",
        "title": "What Is SEO? A Plain-English Guide for Small Business Owners",
        "seo_title": "What Is SEO? A Plain-English Guide for Small Businesses",
        "desc": "What SEO is, how Google decides who ranks, and what a small business owner can do this week, explained with one simple analogy and no jargon left undefined.",
        "category": "SEO & AI search",
        "icons": ["Google", "Search Console", "Google Business Profile"],
        "art": "b2",
        "hero": "search",
        "hero_alt": "Illustration of a search bar for a plain-English guide to what SEO is for small businesses in Houston and The Woodlands",
        "related": ["how-long-does-seo-take-houston-the-woodlands", "local-seo-checklist-the-woodlands", "why-isnt-my-website-showing-up-on-google"],
        "sections": [
            (None, f"""<p>Who does Google recommend when someone types “dentist near me” into their phone at a red light on Woodlands Parkway? And why is it so rarely you?</p>
<p>That question is the whole subject of SEO. Everything else is detail.</p>
<p><b>The short answer:</b> SEO (search engine optimization) is the work of making your website and business listings easy for Google to find, understand and trust, so you show up in the free results when people search for what you sell. You don’t pay Google for it. You earn it with useful pages, accurate listings and a good reputation.</p>
<p>Google’s own definition is shorter. {SRC['starter']} says SEO “is about helping search engines understand your content.” That’s accurate, and it undersells the second half of the job, which is getting a human to pick you once they see you.</p>
<p>This guide explains it with one analogy we’ll keep coming back to, then walks through how Google actually decides, step by step. No prior marketing knowledge needed.</p>"""),

            ("The analogy: Google is the hotel concierge", f"""<p>Picture the concierge desk at a busy hotel near Market Street in The Woodlands. All day, guests walk up and ask questions. “Where can I get good Tex-Mex that’s not a chain?” “Is there a dry cleaner that can turn a suit around by tomorrow?” “My kid chipped a tooth. Who’s open on Saturday?”</p>
<p>A good concierge doesn’t recommend the business that paid them the most. (A bad one might, and guests stop trusting them.) A good concierge recommends the place they know exists, know what it does, believe is good, and can get the guest to without a 40-minute drive down I-45.</p>
<p>Google is that concierge, at enormous scale. It wants to give each person the best answer so they keep coming back to ask. Your job, in SEO, is to make sure the concierge:</p>
<ul>
<li><b>Knows you exist.</b> If the concierge has never walked past your door, you’ll never be recommended.</li>
<li><b>Knows what you do.</b> “Smith &amp; Co.” tells nobody anything. “Smith &amp; Co. Family Dentistry, Saturday hours, Spring TX” does.</li>
<li><b>Trusts you.</b> Other guests came back happy. Other locals mention you. You’ve been around.</li>
<li><b>Thinks you’re a good fit for this guest.</b> Close enough, open now, the right kind of place.</li>
</ul>
<p>Hold onto that picture. Each part of SEO is just one of those four jobs.</p>
<p>One more thing the analogy gets right: the concierge can’t be bribed. {SRC['how']} states it plainly: “Google doesn’t accept payment to crawl a site more frequently, or rank it higher.” The paid listings you see at the top of results are ads, which are a separate system with a label on them. (If you want to know how those work, read our companion piece, {L('/blog/what-is-ppc-pay-per-click-advertising/', 'what PPC advertising is and how it works')}.)</p>"""),

            ("How does Google decide what to show? A walkthrough", f"""<p>Google describes its process in three stages, and they line up neatly with the concierge’s day.</p>
<!--fig:stages-->
<p><b>Stage 1: Crawling (walking the neighborhood).</b> Google runs automated programs, called crawlers, that move from link to link around the web. In Google’s words, it “downloads text, images, and videos from pages it found on the internet.” If no other page links to your site and you’ve never told Google about it, the crawler may simply never come by. This is why a brand-new site can sit invisible for weeks.</p>
<p><b>Stage 2: Indexing (writing it in the notebook).</b> Once Google has a page, it reads it and files it in its index, which is a giant database of pages it knows about. It also picks one “canonical” version when it finds near-duplicates. The part owners don’t expect: per {SRC['how']}, indexing isn’t guaranteed. Thin pages, duplicate pages and pages that tell Google not to index them can all be left out. If your service pages are missing from the notebook, nothing else on this list matters. Our post on {L('/blog/why-isnt-my-website-showing-up-on-google/', 'why a website isn’t showing up on Google')} goes through every common cause.</p>
<p><b>Stage 3: Serving (making the recommendation).</b> When someone searches, Google pulls the pages from its index that match and orders them by what it judges most relevant and highest quality. That judgment also depends on the searcher’s location, language and device. A search for “AC repair” from a phone in Katy and the same search from a laptop in Kingwood will get different answers.</p>
<p>How does it judge quality? Google says its ranking systems are designed to “prioritize helpful, reliable information that’s created to benefit people,” per {SRC['helpful']}. It uses the shorthand E-E-A-T for what it looks for: experience, expertise, authoritativeness and trustworthiness, with trust counted as the most important. In concierge terms: has this place actually done the thing, do they know what they’re talking about, do others vouch for them, and can I send a guest there without worrying.</p>"""),

            ("Two different lists: the map and the regular results", f"""<p>A local search usually shows two separate sets of free results, and they’re ranked by different rules. Most confusion about SEO comes from mixing them up.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>What you see</th><th>What it is</th><th>What drives it</th><th>Do you pay?</th></tr></thead>
<tbody>
<tr><td>“Sponsored” results at the top</td><td>Google Ads</td><td>Your bid, ad quality and relevance</td><td>Yes, per click</td></tr>
<tr><td>AI Overview (on some searches)</td><td>A written summary with links</td><td>The same signals as regular results</td><td>No</td></tr>
<tr><td>The map with three businesses (the “map pack”)</td><td>Google Business Profiles</td><td>Relevance, distance, prominence</td><td>No</td></tr>
<tr><td>The blue links below</td><td>Website pages (“organic” results)</td><td>Page content, links, site quality</td><td>No</td></tr>
</tbody></table></div>
<p>For the map, Google tells you exactly what it weighs. {SRC['local']} lists three things:</p>
<ul>
<li><b>Relevance:</b> “how well a Business Profile matches what someone is searching for.” Your categories, services and description matter here.</li>
<li><b>Distance:</b> “how far each business is from the customer who’s searching.” You can’t change where you are.</li>
<li><b>Prominence:</b> how well known the business is, including how many reviews it has and how many websites link to it.</li>
</ul>
<p>The same page also says “there’s no way to request or pay for a better local ranking on Google.” Same concierge, same rule.</p>
<!--fig:distance-->
<p>Distance is the one that surprises people in Houston, because the metro is so spread out. A Conroe plumber is unlikely to show in the map for someone searching in Pearland, however good the reviews are. That’s fine. It’s the concierge doing its job. The fix is to win the map where your customers actually are, and use your website (the blue links) or ads to reach farther. If you serve several towns, our guide to {L('/blog/the-woodlands-spring-conroe-address-local-seo/', 'how your address affects local SEO in The Woodlands, Spring and Conroe')} covers the trade-offs.</p>"""),

            ("What are the main types of SEO?", f"""<p>You’ll hear SEO chopped into four types. Each one maps back to a concierge job.</p>
<p><b>Technical SEO: can the concierge get in the door?</b> This covers whether Google can crawl and index your pages, whether the site loads fast on a phone, whether it uses HTTPS, and whether pages link to each other sensibly. It’s mostly invisible to customers until it breaks. A site that takes eight seconds to load on a 5G connection outside NRG is a technical SEO problem.</p>
<p><b>On-page SEO: does the concierge know what you do?</b> This is the words on your pages. One clear page per main service, with a title that says what it is and where. Google’s guide says a good title “is unique to the page, clear and concise, and accurately describes the contents of the page.” Not “Home | Welcome!” but “Water Heater Repair in Cypress and Tomball | Smith Plumbing.”</p>
<p><b>Local SEO: is your listing at the front desk?</b> Your Google Business Profile, your categories, your hours, your photos and, above all, your reviews. For most Houston service businesses this is where the first calls come from. Our {L('/blog/local-seo-checklist-the-woodlands/', 'local SEO checklist')} lists every field worth filling in.</p>
<p><b>Off-page SEO: do other people vouch for you?</b> Links from other websites, mentions in local news, listings in chamber directories, sponsorships. To Google, a link from the Katy Chamber or a Community Impact article is a sign someone real knows you. Buying links in bulk is the opposite, and Google treats it as spam. Our post on {L('/blog/local-link-building-houston/', 'local link building in Houston')} has ways to earn them honestly.</p>
<p>Content (blog posts, guides, FAQs) cuts across all four. A good answer to a question your customers ask gives Google something to understand, something to rank, and something other sites might link to. We wrote about how that works for local businesses in {L('/blog/blogging-for-local-seo/', 'blogging for local SEO')}.</p>"""),

            ("What SEO is not", f"""<p>A lot of what gets sold as SEO is either outdated or never worked. This is how the common claims hold up against what Google actually publishes.</p>
<!--fig:myths-->
<p>Two in particular. The “keywords” meta tag, a hidden list of words some web designers still stuff into pages, is ignored; {SRC['starter']} says Google Search doesn’t use it. And the new wave of “AI SEO” packages: Google’s {SRC['ai']} says showing up in AI Overviews and AI Mode is still SEO, and that you don’t need special files like llms.txt, special markup, or content rewritten for AI. Same concierge, new way of talking. We cover what does change in {L('/blog/ai-overviews-local-search-houston/', 'AI Overviews and local search')}.</p>
<p>And the biggest one: nobody can promise you the #1 spot. Not us, not the caller with a Florida area code who says they work with Google. Google decides, and it changes how it decides all the time. An honest SEO firm promises work and reporting, then shows you the trend.</p>"""),

            ("Why does SEO matter for a small business?", f"""<p>Because that’s where people look. In the US, Google handled 84.58% of search engine use in November 2026, per {SRC['statc']}, with Bing a distant second at 10.3%. When someone in Sugar Land needs a roofer after a hailstorm, the first thing they do is search.</p>
<!--fig:numbers-->
<p>And once they find you, they check you out. {SRC['bl']} found 97% of consumers read reviews for local businesses, and 68% want at least four stars before they’ll use one. So SEO isn’t only about being found. The listing has to make someone pick you over the two names next to it.</p>
<p>The other reason is cost over time. Ads stop the day you stop paying. A service page that ranks keeps working at night, on weekends and in the months you’re too busy to market. That’s the trade: SEO is slow to start and cheap to keep. Ads are fast to start and cost the same every month. Most growing businesses use both, and our comparison of {L('/blog/seo-vs-paid-ads-woodlands-business/', 'SEO vs. paid ads')} helps you choose the mix.</p>"""),

            ("How long does SEO take, and what does it cost?", f"""<p>Google’s own guide says some changes “might take effect in a few hours, others could take several months.” In our experience, a local business fixing its Business Profile and reviews often sees map movement within weeks, while new website pages in a competitive Houston category take months. We wrote a whole post on {L('/blog/how-long-does-seo-take-houston-the-woodlands/', 'how long SEO takes in Houston and The Woodlands')}, with a month-by-month timeline and the Search Console numbers that move first.</p>
<p>Cost runs from your own time (free, and plenty of the basics are DIY) to a monthly retainer with an agency. We broke down what Houston-area firms charge, and what you should get for each price, in {L('/blog/seo-cost-houston-the-woodlands/', 'how much SEO costs in Houston')}. We won’t repeat it here.</p>"""),

            ("What you can do this week, with no budget", f"""<p>You can do every item on this list yourself in an afternoon or two. They’re the four concierge jobs, made concrete.</p>
<!--fig:week-->
<p>If you only do one: claim and complete your Google Business Profile, then ask your last 20 happy customers for a review with a direct link. Our {L('/blog/complete-guide-google-reviews/', 'complete guide to Google reviews')} has the wording and the rules on what you can and can’t offer in return.</p>
<p>Then set up Google Search Console. It’s free, and it’s the only place Google tells you, in its own numbers, how your site performs in search.</p>"""),

            ("How do you know if SEO is working?", f"""<p>Search Console shows four numbers per page and per search phrase: impressions (how often you appeared), clicks, click-through rate (clicks divided by impressions) and average position. Watch them in this order, because they move in this order.</p>
<!--fig:sc-->
<p>Impressions go up first, because Google starts showing you for more searches, usually low on the page. Clicks follow as you climb. Calls and form fills follow clicks, and you need tracking set up to see those at all. Our guide to {L('/blog/track-form-submissions-phone-calls-ga4-google-ads/', 'tracking calls and form fills in GA4')} covers the setup.</p>
<p>Say you run a pet groomer in Tomball. A healthy first six months might look like impressions doubling, clicks rising more slowly, and “dog grooming Tomball” moving from page three to the bottom of page one. That’s progress, even before the phone rings more. If impressions are flat after six months of real work, something’s wrong, and it’s usually stage 1 or 2: Google can’t reach or isn’t filing the pages.</p>
<p>If you’d rather have a senior strategist look at where you stand and build a plan around your business and goals, <a href="/contact/">get in touch</a>.</p>"""),
        ],
        "faq": [
            ("Can I do SEO myself for my small business?",
             "Yes, a lot of it. Completing your Google Business Profile, asking customers for reviews, writing one clear page per service and setting up Google Search Console are all do-it-yourself jobs that cost nothing but time. Where owners usually need help is technical problems, competitive keywords and keeping the work going month after month. Start with the basics, watch Search Console for three months, then decide whether to hire."),
            ("What is the difference between SEO and SEM?",
             "SEO is earning free, unpaid placement in search results through your website and listings. SEM, search engine marketing, is an umbrella term that people use in two ways: sometimes it means paid search ads only, and sometimes it means paid search plus SEO together. If someone quotes you for SEM, ask whether ad spend is included and whether any organic SEO work is part of it."),
            ("Do I need a blog for SEO?",
             "Not necessarily. A local service business usually gets more from strong service pages, a complete Google Business Profile and steady reviews than from a blog. A blog helps when you answer real questions customers ask before they buy, such as costs, timelines or how to choose. Ten useful posts beat a hundred thin ones. If you can’t write well or often, put the effort into service pages first."),
            ("Does Google charge to rank higher in search results?",
             "No. Google says it does not accept payment to crawl a site more often or to rank it higher, and its Business Profile help says there is no way to pay for a better local ranking. The results marked Sponsored are ads, bought through Google Ads, and they are a separate system. Anyone claiming they can buy you a better organic ranking from Google is misleading you."),
            ("What is a good SEO keyword for a small business?",
             "A good keyword is a phrase your customers actually type, with clear buying intent, that you have a realistic chance of ranking for. For local businesses that usually means a service plus a place, such as “water heater repair Spring TX” or “family dentist Kingwood,” rather than a broad word like “plumbing.” Google Search Console shows which phrases already bring you impressions, which is the best place to start."),
        ],
        "figures": {
            "stages": {
                "type": "steps",
                "title": "How Google decides, in three stages",
                "sub": "Crawl, index, serve, in Google’s own terms",
                "steps": [["Crawl", "Automated crawlers follow links and download your pages, images and videos."], ["Index", "Google reads each page, picks one version of duplicates and files it. Not guaranteed."], ["Serve", "For each search, Google pulls matching pages and orders them by relevance and quality."], ["Adjust", "Location, language and device change the answer. Katy and Kingwood see different results."]],
                "note": "Source: Google Search Central",
                "alt": "Three-stage diagram of how Google Search works, crawling, indexing and serving, explained for small businesses in Houston and The Woodlands",
                "caption": "If a page fails stage 1 or 2, nothing in stage 3 can save it.",
            },
            "distance": {
                "type": "map",
                "title": "Distance is one of Google’s three map factors",
                "sub": "A business in The Woodlands competes for nearby searches, not the whole metro",
                "highlight": ["The Woodlands", "Spring", "Shenandoah", "Conroe", "Tomball"],
                "note": "Illustrative example of a realistic map-pack reach for one location",
                "alt": "Map of Greater Houston showing realistic local SEO map-pack reach for a business in The Woodlands, Spring, Shenandoah, Conroe and Tomball",
                "caption": "Win the map close to home. Use your website and ads to reach Katy, Pearland or Clear Lake.",
            },
            "myths": {
                "type": "compare",
                "title": "SEO claims vs. what Google says",
                "left": {"title": "What gets sold", "items": ["Pay Google to rank higher", "Stuff the keywords meta tag", "Guaranteed #1 in 30 days", "Special files to rank in AI", "Buy 500 backlinks for $99"]},
                "right": {"title": "What Google publishes", "items": ["Google doesn’t accept payment to rank", "Google ignores the keywords meta tag", "No one controls Google’s rankings", "AI Overviews use the same SEO basics", "Bought links count as spam"]},
                "note": "Sources: Google Search Central and Business Profile help",
                "alt": "Comparison of common SEO myths and what Google says, for small business owners in Houston and The Woodlands",
                "caption": "If a pitch contradicts Google’s own documentation, believe Google.",
            },
            "numbers": {
                "type": "stats",
                "title": "Why search and reviews matter",
                "stats": [["84.6%", "Google’s share of US search, Nov. 2026"], ["10.3%", "Bing’s share, the distant second"], ["97%", "of consumers read reviews for local businesses"], ["68%", "want at least 4 stars before choosing"]],
                "note": "Sources: StatCounter; BrightLocal Local Consumer Review Survey 2026",
                "alt": "Statistics on Google search share and online review reading that explain why SEO matters for small businesses in Houston and The Woodlands",
                "caption": "Being found is half the job. The listing has to win the click too.",
            },
            "week": {
                "type": "checklist",
                "title": "This week’s SEO list, no budget required",
                "sub": "One task for each of the concierge’s four questions",
                "items": ["Claim and complete your Google Business Profile", "Pick the most accurate primary category", "Ask your last 20 happy customers for a review", "One page per main service, with a clear title", "Put your city and service area in plain words", "Check your site on your own phone for speed", "Set up Google Search Console and add a sitemap", "Get listed with your local chamber of commerce"],
                "alt": "Checklist of free SEO tasks a small business owner in Houston or The Woodlands can finish in one week",
                "caption": "Free, and most owners still haven’t finished all eight.",
            },
            "sc": {
                "type": "funnel",
                "title": "Read Search Console from top to bottom",
                "stages": [["Impressions", "4,000 a month"], ["Clicks", "160"], ["Calls and form fills", "12"]],
                "note": "Illustrative example",
                "alt": "Funnel showing Search Console impressions, clicks and leads for a hypothetical small business website in the Houston area",
                "caption": "Impressions move first, calls move last. Judge SEO in that order.",
            },
        },
    },

    # ------------------------------------------------------------------ post 2: what is PPC
    {
        "slug": "what-is-ppc-pay-per-click-advertising",
        "title": "What Is PPC (Pay-Per-Click) Advertising and How Does It Work?",
        "seo_title": "What Is PPC Advertising and How Does It Work? (2026 Guide)",
        "desc": "What PPC (pay-per-click) advertising is and how it works, explained by following one $1,000 budget through the ad auction, the clicks, the leads and sales.",
        "category": "Paid ads",
        "icons": ["Google Ads", "Microsoft Ads", "Google Analytics"],
        "art": "b1",
        "hero": "receipt",
        "hero_alt": "Illustration of a receipt for a guide to what PPC pay-per-click advertising is, with a Houston-area example",
        "related": ["small-business-guide-google-ads-2026", "google-ads-cost-per-click-houston-benchmarks", "understanding-cost-per-lead"],
        "sections": [
            (None, f"""<p>$1,000. That’s the budget we’ll follow through this whole post, one dollar at a time, from the moment it goes into an ad account to the moment (some of) it comes back as sales.</p>
<p><b>The short answer:</b> PPC, or pay-per-click, is online advertising where you pay only when someone clicks your ad. On Google, you choose the searches you want to appear for, set a budget, and compete in an instant auction every time someone searches. The winner isn’t simply the highest bidder: ad quality counts too.</p>
<p>Definitions only get you so far, so let’s spend the money.</p>"""),

            ("Meet the hypothetical business", f"""<p>Say you own a small plumbing company in Spring, just off I-45 and the Grand Parkway. Two trucks, good reviews, mostly word of mouth. You want more water heater and leak calls from Spring, The Woodlands and Klein, and you’ve set aside $1,000 for one month of Google Ads to see what happens.</p>
<p>Everything below is an illustrative example. The prices and rates come from published benchmarks where we say so, and the rest are round numbers chosen to make the math easy to follow. Your own numbers will be different, and the point is to show where each dollar goes.</p>
<!--fig:journey-->
<p>Most of PPC is understanding why each step in that picture is smaller than the one before, and which levers make the next step bigger.</p>"""),

            ("Step 1: The $1,000 becomes a daily budget", f"""<p>Google Ads doesn’t take a monthly budget. You set an <i>average daily budget</i>, and Google works from that. So $1,000 a month becomes about $32.89 a day ($1,000 divided by 30.4, the average number of days in a month).</p>
<p>The part that confuses people: Google doesn’t spend exactly $32.89 every day. Per {SRC['budget']}, on any one day it can spend up to two times your average daily budget, and in a month it won’t charge you more than 30.4 times it. Busy days get more, quiet days get less, and the month still comes out at or under $1,000.</p>
<!--fig:daily-->
<p>For a plumber that flexibility is good. The day after a hard freeze in Houston, searches for burst pipes spike, and you want the system to spend more that day. It’s just disorienting the first time you see a $60 day on a “$33 a day” budget.</p>"""),

            ("Step 2: The money is assigned to searches (keywords)", f"""<p>Your ads don’t show to “people in Spring.” They show to people in Spring who search for certain things. Those things are your <b>keywords</b>. For our plumber, a starter list might be:</p>
<ul>
<li>water heater repair spring tx</li>
<li>water heater replacement</li>
<li>emergency plumber near me</li>
<li>slab leak repair</li>
<li>plumber the woodlands</li>
</ul>
<p>Just as important are <b>negative keywords</b>: words that stop your ad from showing. Without them, $1,000 leaks into searches that will never become a job. A plumber’s negative list usually starts with:</p>
<ul>
<li><b>jobs, salary, hiring, apprentice</b> (people looking for work, not a plumber)</li>
<li><b>diy, how to, youtube</b> (people fixing it themselves)</li>
<li><b>home depot, lowes</b> (people shopping for parts)</li>
<li><b>school, license, course</b> (people training to be plumbers)</li>
</ul>
<p>One catch worth knowing early. Per {SRC['neg']}, negative keywords don’t match close variants the way regular keywords do. Excluding “job” won’t automatically exclude “jobs,” so a good list includes the plurals and misspellings too. Negatives also come in match types: a phrase match negative like “how to” blocks any search containing those words in that order, with anything before or after.</p>
<p>You also set <b>location targeting</b> (say, a radius around Spring, or a list of ZIP codes) and an <b>ad schedule</b> if you don’t want calls at 2 a.m. We cover the settings that matter in Houston, like excluding areas you don’t serve, in our {L('/blog/small-business-guide-google-ads-2026/', 'small business guide to Google Ads')}.</p>
<p>At the end of the month, this is where our hypothetical $1,000 ended up, by group of keywords.</p>
<!--fig:where-->
<p>That last bar is the cost of learning. Even with a good negative list, some money goes to searches you didn’t anticipate, like “plumber salary texas.” You find them in the <i>search terms report</i> (Google Ads: Campaigns, then Insights and reports, then Search terms) and add them as negatives. In accounts we’ve run, the first month always has some of this. The second month should have much less.</p>"""),

            ("Step 3: How does the PPC ad auction work?", f"""<p>Every time someone in Spring searches “water heater repair,” Google runs an auction among every advertiser who wants that search. It happens in a fraction of a second, before the page loads. The result is called <b>Ad Rank</b>, and per {SRC['adrank']}, it depends on six things:</p>
<!--fig:auction-->
<p>The second factor is where small businesses can beat bigger budgets. Google rates the quality of your ads with a <b>Quality Score</b> from 1 to 10, built from three parts: expected click-through rate, ad relevance and landing page experience, per {SRC['qs']}. One subtlety: Google says Quality Score itself “is not an input in the ad auction.” It’s a diagnostic, a report card that reflects the same quality signals the auction does use.</p>
<p>Google doesn’t publish the exact formula. So we’ll use a classroom simplification, multiplying bid by a quality grade, to show why quality matters. Three plumbers want the same search:</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Advertiser</th><th>Max bid</th><th>Quality (1-10)</th><th>Simplified Ad Rank</th><th>Result</th></tr></thead>
<tbody>
<tr><td>You (Spring plumber)</td><td>$9.00</td><td>8</td><td>72</td><td>Top ad, pays about $6.01</td></tr>
<tr><td>Big regional company</td><td>$12.00</td><td>4</td><td>48</td><td>Second, pays about $10.51</td></tr>
<tr><td>Another local shop</td><td>$7.00</td><td>6</td><td>42</td><td>Third</td></tr>
</tbody></table></div>
<p class="small">Illustrative example. Real Ad Rank uses more factors than this.</p>
<p>Two things happen in that table that surprise most owners. First, you beat a higher bid with a better ad. Second, you don’t pay your bid. Per {SRC['cpc']}, your actual cost per click is the least you need to beat the Ad Rank of the advertiser just below you (or a reserve price if there isn’t one). The big company, with the worse ad and the higher bid, ends up paying more per click for a lower spot. Our post on {L('/blog/google-ads-quality-score-lower-cost-per-click/', 'Quality Score and lower cost per click')} shows how to raise those grades.</p>"""),

            ("Step 4: The clicks", f"""<p>What does a click actually cost? For a broad picture, {SRC['ws']}, built from 13,474 US search campaigns between April 2025 and March 2026, put the median cost per click at $5.42 across all industries. For its Home &amp; Home Improvement category it was $8.33.</p>
<!--fig:bench-->
<p>Use $8.33 for our plumber, and $1,000 buys about 120 clicks. Some of those people call straight from the ad (Google can count those calls). Most land on your website first, which is why the page they land on matters as much as the ad. Houston-specific CPC ranges by industry are in our {L('/blog/google-ads-cost-per-click-houston-benchmarks/', 'Houston cost-per-click benchmarks')}.</p>
<p>A sample ad for the water heater group, written to match the search:</p>
<p><b>Headline:</b> Water Heater Repair in Spring TX | Same-Day Service | Upfront Pricing<br>
<b>Description:</b> Licensed local plumbers serving Spring, Klein and The Woodlands. No water? Call now and talk to a person, not a call center.</p>
<p>Notice the ad repeats the search words and the town. That lifts expected click-through rate and ad relevance, two of the three Quality Score parts. The third, landing page experience, depends on sending the click to a water heater page, not your homepage.</p>"""),

            ("Step 5: Clicks become leads", f"""<p>A <b>lead</b> (or conversion) is a click that turns into a phone call or a form. WordStream’s median conversion rate for Home &amp; Home Improvement was 8.05%. Apply that to our 120 clicks and you get about 10 leads, or roughly $100 per lead. (WordStream’s published median cost per lead for that category was $90.92; medians don’t multiply neatly, so we land close but not exactly on it.)</p>
<p>Not every lead is real. Some are wrong numbers, spam, a vendor selling you something, or someone outside your area. Say 7 of the 10 are genuine people who need a plumber. This is why tracking matters: if you can’t see which calls came from ads, you can’t tell a $100 lead from a $300 one. Our guide to {L('/blog/call-tracking-which-ads-make-phone-ring/', 'call tracking')} covers how to set that up, and {L('/blog/understanding-cost-per-lead/', 'understanding cost per lead')} explains what a good number looks like for your type of business.</p>"""),

            ("Step 6: Leads become sales (and the math gets honest)", f"""<p>Of the 7 real leads, say your office books 4 jobs. Say your average water heater or leak job brings in $425 (use [your price] when you run these numbers for your own business). That’s $1,700 in revenue from $1,000 in ad spend.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Stage</th><th>Month 1</th><th>Month 3, after fixes</th></tr></thead>
<tbody>
<tr><td>Ad spend</td><td>$1,000</td><td>$1,000</td></tr>
<tr><td>Clicks</td><td>120</td><td>120</td></tr>
<tr><td>Leads (calls and forms)</td><td>10</td><td>15</td></tr>
<tr><td>Real leads</td><td>7</td><td>12</td></tr>
<tr><td>Jobs booked</td><td>4</td><td>7</td></tr>
<tr><td>Revenue at $425 a job</td><td>$1,700</td><td>$2,975</td></tr>
</tbody></table></div>
<p class="small">Illustrative example.</p>
<p>Is $1,700 good? It depends on your margins. If half of each job is parts, labor and truck costs, month one made $850 in gross profit on $1,000 of ads. On paper that’s a loss. Two things change the verdict.</p>
<p>First, month three. The fixes in the right-hand column are ordinary: more negatives, a better landing page, answering calls faster, and moving budget toward the keyword groups that produced jobs. Nothing about the auction changed. The business got better at catching what it paid for.</p>
<p>Second, lifetime value. A homeowner in The Woodlands who liked your water heater install calls you again for the next leak and tells a neighbor. A customer worth $425 today might be worth several times that over a few years. If you’d rather measure that than guess, it’s the strongest argument for tracking. When ads get clicks and no calls, our post on {L('/blog/google-ads-not-converting-clicks-no-calls/', 'Google Ads not converting')} is the troubleshooting list.</p>"""),

            ("What do the numbers in the Google Ads dashboard mean?", f"""<p>After a month, the campaign screen is a wall of columns. Only a handful matter at the start, and each one lines up with a step of the journey above.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Column</th><th>Plain English</th><th>Which step it describes</th></tr></thead>
<tbody>
<tr><td>Impressions</td><td>How many times your ad was shown</td><td>The auction (step 3)</td></tr>
<tr><td>Clicks and CTR</td><td>How many clicked, and clicks divided by impressions</td><td>The clicks (step 4)</td></tr>
<tr><td>Avg. CPC</td><td>What you actually paid per click, on average</td><td>The auction (step 3)</td></tr>
<tr><td>Conversions</td><td>Calls and forms you told Google to count</td><td>The leads (step 5)</td></tr>
<tr><td>Cost / conv.</td><td>Spend divided by conversions; your cost per lead</td><td>The leads (step 5)</td></tr>
<tr><td>Search impr. share</td><td>Of the searches you could have shown for, the share you did</td><td>The budget (step 1)</td></tr>
</tbody></table></div>
<p>Notice what’s missing: sales. Google can’t see which calls became jobs unless you tell it, either by importing results from your booking system or by keeping your own tally. Plenty of Houston businesses run for years judging ads on clicks and conversions alone, and some of those “conversions” were 12-second hang-ups. A shared spreadsheet that lists each lead, its source and whether it became a job is unglamorous, and it’s the most useful report you’ll ever have.</p>"""),

    ("Is PPC worth it for a small business?", f"""<p>Often, yes, with conditions. PPC works best when people already search for what you sell, when one customer is worth well more than a click, and when you can answer the phone. It struggles when nobody searches for your product (a new invention, say), when your average sale is tiny, or when leads land in a voicemail box that nobody checks until Monday.</p>
<!--fig:vs-->
<p>PPC also isn’t only Google. Microsoft Advertising runs the same kind of auction on Bing, which had 10.3% of US search in November 2026 per {SRC['statc']}, often at lower prices. Facebook and Instagram ads are paid advertising too, though they target people by interests and location instead of searches, and they usually aren’t billed per click by default. For home services, Google’s Local Services Ads charge per lead instead of per click; we compared them in {L('/blog/local-services-ads-vs-google-ads-home-services/', 'Local Services Ads vs. Google Ads')}.</p>"""),

            ("Before you spend your first $1,000", f"""<p>Every item below protects a part of the journey we just walked through. Skip one and some of the money disappears in that step.</p>
<!--fig:before-->
<p>The ownership point matters more than it looks. Set the account up under your own Google login and add any agency as a user. If you ever change firms, you keep the history and the data. Our post on {L('/blog/who-owns-google-ads-account-switch-agencies/', 'who owns your Google Ads account')} explains why.</p>
<p>Our {L('/services/search-marketing/', 'search marketing team')} runs Google and Microsoft campaigns for businesses across Houston and The Woodlands. If you want a senior strategist to map out what your first $1,000 should look like for your business and goals, <a href="/contact/">get in touch</a>.</p>"""),
        ],
        "faq": [
            ("How much does PPC cost for a small business?",
             "You set the budget, so it can start low, but the budget has to buy enough clicks to learn anything. WordStream’s 2026 benchmarks put the median cost per click at $5.42 across all industries and $8.33 for home services. At those prices, a few hundred dollars buys only a few dozen clicks. Many local businesses start around $1,000 to $3,000 a month in ad spend, plus management if they hire help."),
            ("Do you pay for PPC if no one clicks your ad?",
             "On standard Google search campaigns, no. You’re charged when someone clicks, not when your ad is shown, which is where the name pay-per-click comes from. Some other campaign types and platforms bill differently. Many Facebook and Instagram campaigns charge for impressions by default, and Google’s Local Services Ads charge per lead. Check the billing setting before launching any campaign."),
            ("What is a good click-through rate for Google Ads?",
             "WordStream’s 2026 benchmark report put the median click-through rate for Google search ads at 6.64% across industries. A good rate for you depends on the search: your own brand name should do far better, and broad research searches will do worse. Watch the trend in your own account and compare ad groups against each other. A falling rate usually means the ad no longer matches the searches it shows for."),
            ("Is PPC better than SEO?",
             "Neither is better in general. PPC works within days and stops the day you stop paying. SEO takes months to build and keeps working without paying per click. Most small businesses use PPC to get calls now and to learn which searches turn into customers, then put that learning into SEO pages that bring in leads for free over time. The right split depends on your budget and how quickly you need work."),
            ("Can I run Google Ads myself?",
             "Yes. Google Ads is self-serve, and a small business can launch a basic search campaign in an afternoon. The risk is in the defaults: broad matching, no negative keywords, missing conversion tracking and location settings that include people outside your area. If you run it yourself, check the search terms report every week, add negatives and make sure every call and form is tracked. If that’s more time than you have, hire help."),
        ],
        "figures": {
            "journey": {
                "type": "funnel",
                "title": "Following $1,000 through a PPC campaign",
                "stages": [["Ad spend", "$1,000"], ["Clicks", "120"], ["Leads", "10"], ["Real leads", "7"], ["Jobs booked", "4"]],
                "note": "Illustrative example; click cost from WordStream’s 2026 Home & Home Improvement median",
                "alt": "Funnel following a hypothetical $1,000 Google Ads budget for a plumber in Spring near The Woodlands from clicks to leads to booked jobs",
                "caption": "Every step shrinks. PPC is the work of making each one shrink less.",
            },
            "daily": {
                "type": "columns",
                "title": "One week of spend on a $32.89 daily budget",
                "sub": "Google may spend up to twice the daily budget on a busy day",
                "labels": ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
                "values": [30, 62, 50, 88, 46, 18, 38],
                "highlight": [3],
                "y_label": "Daily spend",
                "note": "Illustrative example. Full bar = $65.78, the two-times daily limit",
                "alt": "Column chart of daily Google Ads spend varying around an average daily budget for a hypothetical Houston-area plumber",
                "caption": "A $60 Thursday is normal. The month still lands at or under 30.4 times the daily budget.",
            },
            "where": {
                "type": "bars",
                "title": "Where the $1,000 went, by keyword group",
                "sub": "Month one, before cleaning up search terms",
                "items": [["Emergency plumber searches", 380, "$380"], ["Water heater repair", 270, "$270"], ["Leak and slab leak", 190, "$190"], ["Wasted: jobs, DIY, parts", 120, "$120"], ["Your company name", 40, "$40"]],
                "highlight": [3],
                "note": "Illustrative example",
                "alt": "Bar chart of how a hypothetical $1,000 PPC budget for a plumber in Spring and The Woodlands split across keyword groups",
                "caption": "The wasted bar is normal in month one. It should be much smaller in month two.",
            },
            "auction": {
                "type": "steps",
                "title": "What goes into Ad Rank",
                "sub": "Google weighs six things every time an auction runs",
                "steps": [["Your bid", "The most you’re willing to pay for a click."], ["Ad and landing page quality", "Summarized in your Quality Score, 1 to 10."], ["Ad Rank thresholds", "The minimum quality an ad needs to show at all."], ["Competition", "How close the other advertisers are to you."], ["Search context", "The words, location, device and time of the search."], ["Assets", "Expected impact of extras like call buttons and sitelinks."]],
                "note": "Source: Google Ads help, About Ad Rank",
                "alt": "Six factors in the Google Ads auction Ad Rank explained for small businesses advertising in Houston and The Woodlands",
                "caption": "Only one of the six is money. Two more are about quality.",
            },
            "bench": {
                "type": "stats",
                "title": "Google search ad benchmarks, 2026",
                "stats": [["$5.42", "Median cost per click, all industries"], ["$8.33", "Median CPC, home and home improvement"], ["8.18%", "Median conversion rate, all industries"], ["$66.69", "Median cost per lead, all industries"]],
                "note": "Source: WordStream, 13,474 US search campaigns, April 2025 to March 2026",
                "alt": "2026 Google Ads benchmark statistics for cost per click, conversion rate and cost per lead, useful for Houston and The Woodlands advertisers",
                "caption": "A starting point. Houston legal, medical and home-service searches often run higher.",
            },
            "vs": {
                "type": "compare",
                "title": "Why PPC is the faster test",
                "left": {"title": "SEO alone", "items": ["Months before calls come in", "Hard to test an offer quickly", "Can't switch on for a weekend sale", "Rankings move with updates", "Needs steady content and reviews"]},
                "right": {"title": "PPC", "items": ["Pay for each click", "Live within days", "Stops when you stop paying", "Test an offer in a week", "Shows exactly which searches pay"]},
                "alt": "Comparison of PPC and SEO for small businesses in Houston and The Woodlands, covering cost, speed and testing",
                "caption": "Use PPC to learn what sells, and SEO to keep selling it for less.",
            },
            "before": {
                "type": "checklist",
                "title": "Before you spend the first dollar",
                "sub": "Each item protects one step of the journey",
                "items": ["Account under your own Google login", "Conversion tracking for calls and forms", "Location set to people in your area", "A negative keyword list loaded", "A landing page for each service", "Ads that repeat the search words", "Someone answering the phone", "A weekly look at search terms"],
                "alt": "Checklist for small businesses in Houston and The Woodlands to complete before launching a PPC campaign",
                "caption": "Missing tracking is the most expensive item on the list to skip.",
            },
        },
    },

    # ------------------------------------------------------------------ post 3: digital marketing for beginners
    {
        "slug": "digital-marketing-for-beginners",
        "title": "Digital Marketing for Beginners: What It Is and Where to Start",
        "seo_title": "Digital Marketing for Beginners: Where to Start (2026)",
        "desc": "Digital marketing for beginners: the six parts (website, search, ads, social, email, reviews), how they connect, what each term means and where to start.",
        "category": "Strategy",
        "icons": ["Google Business Profile", "Meta", "Google Analytics"],
        "art": "b6",
        "hero": "pins",
        "hero_alt": "Illustration of map pins for a beginner’s guide to digital marketing for small businesses in Houston and The Woodlands",
        "related": ["digital-marketing-glossary-houston-business-owners", "set-a-marketing-budget-small-business", "email-marketing-basics"],
        "sections": [
            (None, f"""<p>The most common myth about digital marketing is that it means posting on Instagram. For most small businesses, social media is one of six parts, and rarely the one that brings in the first customers.</p>
<p><b>The short answer:</b> digital marketing is any marketing that reaches people through screens: your website, Google search and maps, paid ads, social media, email and text, and online reviews. For a beginner, start with the parts people already use to find you (your Google Business Profile, reviews and a simple website), then add ads and email once those work.</p>
<p>This guide is part glossary, part map. We’ll define each of the six parts in plain English, show how they hand customers to each other, and tell you which to build first. If you run into a term we don’t define here, our {L('/blog/digital-marketing-glossary-houston-business-owners/', 'digital marketing glossary')} has over a hundred more.</p>"""),

            ("What is digital marketing, really?", f"""<p>Think of it like Houston’s freeway system. Your business is a destination. Digital marketing is the set of roads that bring people to it. Some roads you own (your website, your email list). Some you rent (ads, social platforms). Some are public and anyone can build an on-ramp (Google’s free results and maps).</p>
<p>No one road gets everybody there. A customer in Cypress might find you on Google, check your reviews, visit your website, leave, see your ad on Instagram two days later, and finally call. That’s four roads for one customer. The reason beginners get confused is that each road has its own vocabulary and its own salespeople telling you theirs is the important one.</p>
<p>The market is worth fighting for. The Houston-Pasadena-The Woodlands metro grew by 126,720 people between July 2024 and July 2025, the largest numeric gain of any US metro, per {SRC['census']}.</p>
<!--fig:market-->"""),

            ("The map: the six parts of digital marketing", f"""<p>Here are the six parts on one page. The rest of the guide takes them one at a time.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Part</th><th>What it is, in one line</th><th>Own or rent?</th><th>How fast it works</th></tr></thead>
<tbody>
<tr><td>1. Website</td><td>Your home base; where every other road leads</td><td>Own</td><td>Supports everything else</td></tr>
<tr><td>2. Search and maps (SEO)</td><td>Showing up free when people Google what you sell</td><td>Public road</td><td>Weeks to months</td></tr>
<tr><td>3. Reviews and reputation</td><td>What strangers say about you online</td><td>Public road</td><td>Builds steadily</td></tr>
<tr><td>4. Paid ads</td><td>Paying Google, Meta and others to show you</td><td>Rent</td><td>Days</td></tr>
<tr><td>5. Social media</td><td>Your accounts on Facebook, Instagram, TikTok and others</td><td>Rent</td><td>Slow, unless paid</td></tr>
<tr><td>6. Email and text</td><td>Messages to people who gave you permission</td><td>Own</td><td>Fast, once you have a list</td></tr>
</tbody></table></div>
<p>The wiring underneath all six is <b>measurement</b>: knowing which road each customer took. Without it, you’ll keep paying for roads nobody uses.</p>"""),

            ("Part 1: Your website (the home base)", f"""<p>Every other part sends people here, so it has one job: turn a visitor into a call, a form, a booking or a sale.</p>
<p><b>Terms to know.</b> <i>Domain</i>: your address, like yourbusiness.com. <i>Hosting</i>: the rented computer your site lives on. <i>Landing page</i>: a page built for one purpose, often where an ad sends people. <i>Conversion</i>: the action you want, such as a call or form fill. <i>Call to action</i>: the button or line that asks for it (“Book a cleaning”).</p>
<p>A beginner’s website doesn’t need twenty pages. It needs a clear headline saying what you do and where, one page per main service, your phone number tappable on a phone, real photos, and reviews. Our post on {L('/blog/turn-your-website-into-a-lead-machine/', 'turning a website into a lead machine')} covers the details, and {L('/blog/how-much-does-a-website-cost-the-woodlands/', 'what a website costs in The Woodlands')} covers the budget.</p>"""),

            ("Part 2: Search and maps (SEO and local SEO)", f"""<p>This is showing up in Google’s free results, both the regular blue links and the map. For local businesses, the map listing comes from your <b>Google Business Profile</b>, which {SRC['gbp']} lets you set up and manage “at no charge.” It’s the single best free asset most small businesses have, and many leave it half-finished.</p>
<p><b>Terms to know.</b> <i>SEO</i>: search engine optimization, making your site and listings easy for Google to find and trust. <i>Keyword</i>: the phrase someone types, like “pediatric dentist Pearland.” <i>Map pack</i>: the three businesses shown on the map in results. <i>Organic</i>: unpaid. <i>Ranking</i>: where you appear.</p>
<p>Geography matters a lot here. Google ranks map results partly by how close you are to the person searching, so a bakery in Kingwood competes for Kingwood searches, not the whole metro.</p>
<!--fig:near-->
<p>Our plain-English explainer on {L('/blog/what-is-seo-small-business/', 'what SEO is')} goes deeper with a walkthrough of how Google decides, and the {L('/blog/local-seo-checklist-the-woodlands/', 'local SEO checklist')} is the to-do list.</p>"""),

            ("Part 3: Reviews and reputation", f"""<p>Reviews sit between search and the sale. They decide whether someone who found you actually picks you. {SRC['bl']} found 97% of consumers read reviews for local businesses.</p>
<p><b>Terms to know.</b> <i>Star rating</i>: your average out of five. <i>Review velocity</i>: how steadily new reviews arrive (a burst of twenty in one week, then nothing, looks odd). <i>Owner response</i>: your public reply, which future customers read as closely as the review.</p>
<p>The beginner’s move is a habit, not a campaign: ask every happy customer, with a direct link, within a day of the job. Reply to every review, good or bad, briefly and politely. Never pay for reviews or offer a discount in exchange for one. {SRC['gbprev']} treats any reward for a review as fake content, good or bad, and the {SRC['ftc']} bans incentives that depend on the review being positive or negative. Our {L('/blog/complete-guide-google-reviews/', 'complete guide to Google reviews')} has the wording.</p>"""),

            ("Part 4: Paid ads", f"""<p>Paid ads are renting attention. You pay Google, Meta (Facebook and Instagram), TikTok, Microsoft or Nextdoor to put your message in front of people now, instead of waiting to earn it.</p>
<p><b>Terms to know.</b> <i>PPC</i>: pay-per-click, where you pay when someone clicks. <i>CPC</i>: cost per click. <i>CPM</i>: cost per thousand impressions (views). <i>CPL</i>: cost per lead. <i>Targeting</i>: who sees the ad. <i>Retargeting</i>: showing ads to people who already visited your site.</p>
<p>The big split is between <b>search ads</b>, which show to people actively looking (“roof repair Katy”), and <b>social ads</b>, which show to people who match a profile but weren’t looking (homeowners within ten miles of Katy). Search catches demand. Social creates it. For most local service businesses, search ads pay back first. We followed a single budget through a campaign in {L('/blog/what-is-ppc-pay-per-click-advertising/', 'what PPC is and how it works')}, and the full setup is in our {L('/blog/small-business-guide-google-ads-2026/', 'small business guide to Google Ads')}.</p>"""),

            ("Part 5: Social media", f"""<p>Social media is where people spend time, not where they usually go to hire someone. That’s the key to using it well. It’s for staying familiar, showing your work and personality, and giving people a reason to remember you when they need you.</p>
<!--fig:platforms-->
<p>The numbers explain why Facebook still matters for local businesses even though it feels old. Per {SRC['pew']}, 70% of US adults use Facebook, 51% use Instagram and 37% use TikTok, and YouTube tops the list at 84%. Nextdoor is far smaller at 18%, but in a neighborhood like Kingwood or Cinco Ranch the people on it are exactly the homeowners a local contractor wants.</p>
<p><b>Terms to know.</b> <i>Organic post</i>: free content on your own account. <i>Reach</i>: how many people saw it. <i>Engagement</i>: likes, comments, shares and saves. <i>Algorithm</i>: the system that decides who sees which post. <i>Boost</i>: paying to show a post to more people, a basic form of social advertising.</p>
<p>Pick one or two platforms where your customers already are and do them well. A restaurant in the Heights probably belongs on Instagram. A roofer in Magnolia probably gets more from Facebook and Nextdoor. Our comparison of {L('/blog/facebook-vs-instagram-vs-tiktok-local-business/', 'Facebook vs. Instagram vs. TikTok for local businesses')} helps you choose.</p>"""),

            ("Part 6: Email and text", f"""<p>Email and text are the roads you own. Nobody can change an algorithm and cut you off from your own list, and a message to past customers costs almost nothing to send. That makes them the cheapest way to get repeat business.</p>
<p><b>Terms to know.</b> <i>List</i>: the people who agreed to hear from you. <i>Open rate</i> and <i>click rate</i>: how many opened and clicked. <i>Automation</i> (or a flow): a message that sends itself, like a thank-you the day after a visit. <i>Opt-out</i>: the unsubscribe.</p>
<p>There are rules. Under federal CAN-SPAM rules, marketing emails need a valid physical postal address and a working way to opt out, and you have to honor opt-outs within 10 business days, per {SRC['canspam']}. Texting has stricter consent rules still, so get written permission before you send marketing texts. Our post on {L('/blog/email-marketing-basics/', 'email marketing basics')} covers the first list and the first messages.</p>"""),

            ("How the six parts connect", f"""<p>Follow one customer’s path, written as a hypothetical. Say a family moves to Cypress and their dog needs a groomer. Watch how many parts touch one sale.</p>
<!--fig:path-->
<p>No single part did the job. Search got them in the door, reviews made the decision, the website captured the booking, the ad brought them back after they wandered off, and email turned one visit into a regular. Take any part away and the path breaks somewhere.</p>
<p>This is also why tracking matters. Ask most owners where a customer came from and they’ll say “Google” or “word of mouth.” Both are true and incomplete. Free tools like Google Analytics and the call and website-click reports inside your Business Profile tell you more than you’d expect.</p>
<!--fig:ownrent-->"""),

            ("What should a beginner measure?", f"""<p>You don’t need a dashboard with forty charts. You need to answer one question every month: which roads brought paying customers, and what did each cost? Four free or cheap sources cover most of it.</p>
<ul>
<li><b>Your Google Business Profile performance report.</b> Calls, direction requests and website clicks from your map listing, plus the searches people used to find you. It’s inside your profile on Google Search or Maps.</li>
<li><b>Google Analytics.</b> Free. Shows where website visitors came from (search, ads, social, email) and what they did once they arrived.</li>
<li><b>Call tracking.</b> A different phone number for each source, so a call from a Google ad isn’t confused with a call from your truck wrap. Our post on {L('/blog/call-tracking-which-ads-make-phone-ring/', 'call tracking')} explains how it works.</li>
<li><b>Asking.</b> “How did you hear about us?” on every form and at every first visit. It’s imperfect, and it still catches things software misses, like a neighbor’s recommendation on Nextdoor.</li>
</ul>
<p>Put the totals in one spreadsheet each month: leads by source, customers by source, money spent by source. After three months you’ll know more about your own marketing than most businesses twice your size.</p>"""),

    ("Where should a beginner start with digital marketing?", f"""<p>Build in order of “closest to the sale” first. The parts that catch people already looking for you pay back fastest, and they make every later part work better.</p>
<!--fig:order-->
<p>Two notes on that order. First, a new business with no reviews and no search history may need ads earlier, simply to get the first customers through the door. Second, social media is last on purpose: it’s valuable, but it’s the slowest road to a first sale and the easiest one to spend hours on.</p>
<p>How much should you spend? It depends on your margins, your goals and how fast you need growth. We wrote a whole post on {L('/blog/set-a-marketing-budget-small-business/', 'how to set a marketing budget for a small business')}, and another on {L('/blog/digital-marketing-cost-the-woodlands-houston/', 'what digital marketing costs in The Woodlands and Houston')} if you’re pricing out help.</p>
<p>Do it yourself or hire? Plenty of owners handle the first three parts on their own. When you get to paid ads and want someone to own the whole map, our {L('/blog/diy-vs-hiring-an-agency/', 'DIY vs. hiring an agency')} post lays out the trade-offs honestly. And if you’d like a senior strategist to build a plan around your business and goals, <a href="/contact/">get in touch</a>.</p>"""),
        ],
        "faq": [
            ("What are the main types of digital marketing?",
             "The main types for a small business are your website, search engine optimization and local search, online reviews, paid advertising on platforms like Google and Meta, organic social media, and email and text marketing. Some guides add content marketing, video and influencer marketing as separate types. For a local business, those usually fit inside the six above, since a video is just a piece of content you use on social, ads or your website."),
            ("How do I start digital marketing with no experience?",
             "Start with what customers already use to find you. Claim and fill in your Google Business Profile, ask recent customers for reviews, and make sure your website clearly says what you do, where, and how to contact you. Then add one paid channel, usually Google search ads, with call and form tracking set up. Learn one part well before adding the next, and keep notes on what brings in customers."),
            ("Can I learn digital marketing on my own?",
             "Yes. Google offers free training through Skillshop for Google Ads and Analytics, Meta has free courses through Blueprint, and the help centers for every platform explain their settings in detail. The fastest way to learn is to run something small for your own business and look at the results every week. Most owners learn enough to manage their Business Profile, reviews and email themselves."),
            ("Is digital marketing worth it for a small local business?",
             "For most local businesses, yes, because that’s where customers look before they buy. Almost everyone reads online reviews for local businesses, and most searches for services happen on Google. The parts that cost nothing, like a Business Profile and reviews, are worth doing for any business. Paid ads are worth it when one customer is worth well more than what it costs to get one, which you need tracking to know."),
            ("What is the difference between digital marketing and social media marketing?",
             "Social media marketing is one part of digital marketing. Digital marketing covers every online channel: your website, search engines, reviews, paid ads, social media, email and text. Social media marketing covers only the platforms like Facebook, Instagram and TikTok, whether through free posts or paid ads. A business can do a lot of digital marketing well without being very active on social media."),
        ],
        "figures": {
            "market": {
                "type": "stats",
                "title": "A big, growing market to reach",
                "stats": [["7.9M", "people in the Houston metro, July 2025"], ["126,720", "added in one year, most of any US metro"], ["781,194", "people in Montgomery County alone"]],
                "note": "Source: US Census Bureau, Vintage 2025 estimates",
                "alt": "Census statistics on population growth in the Houston-Pasadena-The Woodlands metro and Montgomery County relevant to digital marketing for beginners",
                "caption": "New residents don’t have a plumber, dentist or favorite taco place yet. They search for one.",
            },
            "near": {
                "type": "map",
                "title": "Search and maps are local",
                "sub": "A Kingwood business mostly competes for nearby searches",
                "highlight": ["Kingwood", "Humble", "Atascocita", "Porter", "New Caney"],
                "note": "Illustrative example",
                "alt": "Map of Greater Houston showing realistic local search reach for a Kingwood business across Humble, Atascocita, Porter and New Caney",
                "caption": "Free map listings work close to home. Ads and your website can reach farther.",
            },
            "platforms": {
                "type": "bars",
                "title": "Share of US adults who use each platform",
                "sub": "Pew Research Center survey, January to June 2026",
                "items": [["YouTube", 84, "84%"], ["Facebook", 70, "70%"], ["Instagram", 51, "51%"], ["TikTok", 37, "37%"], ["LinkedIn", 31, "31%"], ["Nextdoor", 18, "18%"]],
                "highlight": [1],
                "note": "Source: Pew Research Center social media fact sheet",
                "alt": "Bar chart of US adult usage of YouTube, Facebook, Instagram, TikTok, LinkedIn and Nextdoor for small businesses in Houston and The Woodlands choosing platforms",
                "caption": "Facebook is still where most adults are. The right platform depends on who your customers are.",
            },
            "path": {
                "type": "funnel",
                "title": "One customer, five parts of digital marketing",
                "stages": [["Googles “groomer Cypress”", "Search"], ["Reads the reviews", "Reputation"], ["Visits site, leaves", "Website"], ["Sees an Instagram ad", "Paid ads"], ["Books; gets reminders", "Email and text"]],
                "note": "Illustrative example",
                "alt": "Funnel of one hypothetical customer path in Cypress from Google search to reviews, website, ad and email for a local business",
                "caption": "Remove any one step and this customer probably books somewhere else.",
            },
            "ownrent": {
                "type": "compare",
                "title": "Roads you rent vs. roads you own",
                "left": {"title": "Rented", "items": ["Paid ads on Google and Meta", "Your social media followers", "Third-party listing sites", "Rules can change overnight", "Stops when you stop paying"]},
                "right": {"title": "Owned", "items": ["Your website and domain", "Your email list", "Your text list, with consent", "You set the rules", "Keeps value as it grows"]},
                "alt": "Comparison of rented and owned digital marketing channels for small businesses in Houston and The Woodlands",
                "caption": "Use rented roads to fill the owned ones.",
            },
            "order": {
                "type": "steps",
                "title": "Where a beginner should start",
                "sub": "Closest to the sale first",
                "steps": [["Google Business Profile", "Complete every field, add photos and hours. Free."], ["Reviews", "Ask every happy customer. Reply to every review."], ["A simple website", "What you do, where, and a tappable phone number."], ["Tracking", "Know which calls and forms come from where."], ["Search ads and email", "Catch people looking now; bring past customers back."], ["Social media", "Stay familiar with one or two platforms done well."]],
                "alt": "Six-step order of where to start with digital marketing for beginners running a small business in Houston or The Woodlands",
                "caption": "Each step makes the next one cheaper.",
            },
        },
    },
]
