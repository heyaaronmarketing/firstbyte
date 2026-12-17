"""Batch 23 (module w_c): three broad-search guides for small business owners. How to increase website traffic
(diagnosis first, then 15 tactics grouped by traffic source), how to make a website for your business (a step-by-step
checklist from domain to launch day, with decision points), and how to write a business description (fill-in-the-blank
templates with before/after rewrites).

Research, traffic post: Google Analytics Help on the Traffic acquisition report (Reports > Acquisition > Traffic
acquisition) and on default channel groups (19 default channels, including the AI Assistant channel for ChatGPT,
Gemini, Copilot and similar tools; Google AI Overviews and AI Mode count as Organic Search); Search Console Help on the
Performance report (clicks, impressions, CTR, average position; default view is three months); Google Business Profile
Help on performance metrics (searches, calls, website clicks, directions) and on local ranking (relevance, distance,
prominence; no way to pay for better local ranking); Google Search Central SEO starter guide (title guidance; changes
can take hours or several months) and snippet docs (no length limit on meta descriptions, truncated to fit the
device); Ahrefs' 2023 search traffic study (96.55% of 14 billion pages get no Google traffic); StatCounter (U.S.
Sept. 2026: mobile 49.1%, desktop 48.47%, tablet 2.42%); web.dev Core Web Vitals thresholds (LCP 2.5 s, INP 200 ms,
CLS 0.1); Instagram Help (up to 5 links in a profile).

Research, website post: Texas Secretary of State Form 503 instructions ($25 assumed name filing for entities); City of
Houston Office of Business Opportunity (sole proprietors file DBAs with the county; a DBA doesn’t protect the name);
Webhosting.today on Verisign’s .com wholesale price ($10.97 from Nov. 1, 2026); Squarespace, WordPress.com, Wix and
SiteGround pricing pages as checked for batch 18 in late November 2026; Google Workspace pricing (Starter $7, Standard
$14, Plus $22 per user per month); Let’s Encrypt; web.dev Core Web Vitals; DOJ ADA web guidance (March 18, 2022);
Texas State Law Library on the TDPSA (effective July 1, 2024; small businesses generally exempt but need consent to sell
sensitive data); Texas Comptroller on who needs a sales tax permit; Search Console Help on Domain vs URL-prefix
properties; Google Search Central on sitemaps (sites of about 500 pages or fewer may not need one).

Research, description post: Google Business Profile Help (description max 750 characters; no links of any kind; no
focus on promotions or prices; edit path Edit profile > Description; changes usually show in about 10 minutes, up to
30 days); X Help (bio maximum 160 characters); Google Search Central snippet docs (no meta description limit). Instagram,
Facebook, TikTok and LinkedIn don’t publish bio limits on help pages we could load, so the post tells readers to write
to the counter in the edit screen instead of quoting third-party numbers.
"""

A = lambda url, name: f'<a href="{url}" target="_blank" rel="noopener">{name}</a>'  # noqa: E731

SRC = {
    # traffic post
    "ga4ta": A("https://support.google.com/analytics/answer/12923437?hl=en", "Google Analytics Help"),
    "channels": A("https://support.google.com/analytics/answer/9756891", "Google’s channel group definitions"),
    "gsc": A("https://support.google.com/webmasters/answer/7576553", "Search Console Help"),
    "gbpperf": A("https://support.google.com/business/answer/9918094?hl=en", "Google Business Profile Help"),
    "local": A("https://support.google.com/business/answer/7091", "Google’s local ranking page"),
    "starter": A("https://developers.google.com/search/docs/fundamentals/seo-starter-guide", "Google’s SEO starter guide"),
    "snippet": A("https://developers.google.com/search/docs/appearance/snippet", "Google Search Central"),
    "ahrefs": A("https://ahrefs.com/blog/search-traffic-study/", "Ahrefs’ study of 14 billion pages"),
    "statc": A("https://gs.statcounter.com/platform-market-share/desktop-mobile-tablet/united-states-of-america", "StatCounter"),
    "cwv": A("https://web.dev/articles/vitals", "Google’s web.dev"),
    "iglinks": A("https://help.instagram.com/362497417173378", "Instagram Help"),
    # website post
    "sos503": A("https://www.sos.texas.gov/corp/instructions/503.shtml", "the Texas Secretary of State"),
    "cohdba": A("https://www.houstontx.gov/obo/solutionscenter/four_main_business_requirements.html", "the City of Houston’s business office"),
    "verisign": A("https://webhosting.today/2026/05/21/verisign-starts-a-four-year-com-price-cycle-the-first-7-hits-in-november/", "Webhosting.today"),
    "sqs": A("https://www.squarespace.com/pricing", "Squarespace’s pricing page"),
    "wpcom": A("https://wordpress.com/pricing/", "WordPress.com’s pricing page"),
    "wix": A("https://www.wix.com/plans", "Wix’s plans page"),
    "sg": A("https://www.siteground.com/wordpress-hosting.htm", "SiteGround’s WordPress hosting page"),
    "gws": A("https://workspace.google.com/pricing", "Google Workspace’s pricing page"),
    "le": A("https://letsencrypt.org/about/", "Let’s Encrypt"),
    "ada": A("https://www.ada.gov/resources/web-guidance/", "the Justice Department’s web guidance"),
    "tdpsa": A("https://sll.texas.gov/spotlight/2024/07/texas-data-privacy-and-security-act", "the Texas State Law Library"),
    "permit": A("https://comptroller.texas.gov/taxes/permit/", "the Texas Comptroller"),
    "gscprop": A("https://support.google.com/webmasters/answer/34592", "Search Console Help"),
    "sitemap": A("https://developers.google.com/search/docs/crawling-indexing/sitemaps/overview", "Google’s sitemap docs"),
    # description post
    "gbpdesc": A("https://support.google.com/business/answer/3039617?hl=en", "Google’s Business Profile editing guide"),
    "gbprules": A("https://support.google.com/business/answer/3038177", "Google’s Business Profile guidelines"),
    "gbpedit": A("https://support.google.com/business/answer/13682007?hl=en", "Google Business Profile Help"),
    "xbio": A("https://help.x.com/en/managing-your-account/how-to-customize-your-profile", "X’s help center"),
}

L = lambda href, text: f'<a href="{href}">{text}</a>'  # noqa: E731

POSTS = [
    # ------------------------------------------------------------------ post 1: increase website traffic
    {
        "slug": "how-to-increase-website-traffic",
        "title": "How to Increase Website Traffic: 15 Ways for Small Business Sites",
        "seo_title": "How to Increase Website Traffic: 15 Ways (2026 Guide)",
        "desc": "How to increase website traffic for a small business: find where visitors come from now, then use 15 tactics sorted by source, from Google to email.",
        "category": "Strategy",
        "icons": ["Google Analytics", "Search Console", "Google Business Profile"],
        "art": "b3",
        "hero": "growth",
        "hero_alt": "Illustration of a rising chart for how to increase website traffic for small businesses in Houston and The Woodlands",
        "related": ["blogging-for-local-seo", "why-isnt-my-website-showing-up-on-google", "turn-your-website-into-a-lead-machine"],
        "sections": [
            (None, f"""<p>Where did your last 100 website visitors come from? Not where you assume they came from. Where the data says they came from.</p>
<p>Most owners can’t answer that, which is why so much traffic advice misses. "Post more on social" won’t help a site that gets 70% of its visits from Google. So this guide starts with a ten-minute diagnosis, then gives you 15 ways to grow traffic, sorted by where the traffic comes from.</p>
<p><b>The short answer:</b> to increase website traffic, first find out which sources send visitors now (Google Analytics shows this under Reports, then Acquisition, then Traffic acquisition). Then grow the source closest to your customers. For most local businesses that means a page for every service, a complete Google Business Profile, steady reviews, local links and an email list.</p>
<!--fig:numbers-->
<p>Our examples come from Houston and The Woodlands, because that’s where we work. The steps work in any town.</p>"""),

            ("Where does your website traffic come from now?", f"""<p>Open Google Analytics 4 (GA4, the free version of Google Analytics most sites use). From the left menu choose Reports, then Acquisition, then Traffic acquisition, per {SRC['ga4ta']}. Set the date range to the last 90 days and look at the first column, labeled "Session default channel group."</p>
<p>Two words of jargon. A <i>session</i> is one visit. A <i>channel</i> is GA4's label for where that visit came from. GA4 sorts every visit into one of 19 default channels, per {SRC['channels']}, but a small business site usually sees real volume in only six or seven of them:</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Channel in GA4</th><th>What it means</th><th>A big number usually means</th><th>Tactics below</th></tr></thead>
<tbody>
<tr><td>Organic Search</td><td>Unpaid clicks from Google, Bing and other search engines. Google’s AI Overviews and AI Mode land here too.</td><td>Your pages match what people search</td><td>1 to 5</td></tr>
<tr><td>Direct</td><td>Someone typed your address, used a bookmark, or GA4 couldn’t tell where they came from</td><td>People already know your name</td><td>13</td></tr>
<tr><td>Referral</td><td>Clicks on links from other websites</td><td>Other sites point people to you</td><td>9 and 10</td></tr>
<tr><td>Organic Social</td><td>Unpaid clicks from Facebook, Instagram, TikTok and similar sites</td><td>Your posts earn clicks, not only likes</td><td>11 and 12</td></tr>
<tr><td>Email</td><td>Clicks on links in emails</td><td>You have a list and it reads your emails</td><td>13</td></tr>
<tr><td>Paid Search, Paid Social</td><td>Clicks on ads</td><td>You’re renting traffic</td><td>14</td></tr>
<tr><td>AI Assistant</td><td>Visits from ChatGPT, Gemini, Copilot and similar tools</td><td>AI tools cite your site in answers</td><td>15</td></tr>
</tbody></table></div>
<p>Two more free reports fill in the picture. The Performance report in Google Search Console shows clicks, impressions, click-through rate and average position for the searches your site appears in, with the last three months as the default view, per {SRC['gsc']}. An <i>impression</i> is one time your site showed up in someone’s results, whether they clicked or not. And the Performance tab on your Google Business Profile shows calls, website clicks, direction requests and the search terms people used to find you, per {SRC['gbpperf']}.</p>
<p>One fix before you read anything. Clicks from your Business Profile’s website link get lumped in with other Google traffic. Add a tracking tag (a UTM: a few labels after a question mark) to that link, like <code>?utm_source=google&amp;utm_medium=organic&amp;utm_campaign=gbp</code>, and those visits show up as their own line.</p>"""),

            ("A worked example: reading the numbers", f"""<p>Say you run a dog grooming shop in Spring, a few minutes off the Grand Parkway, and your last 90 days look like this. The numbers are made up, but the shape is one we see often.</p>
<!--fig:mix-->
<p>What we’d take from it:</p>
<ul>
<li><b>Search is the biggest source,</b> so small gains there are worth the most. Next stop: Search Console, to see which searches show the site without earning the click.</li>
<li><b>Direct is strong.</b> People know the name from word of mouth, the sign and repeat visits. Reviews should come easily if the shop asks.</li>
<li><b>Email is 2%.</b> There’s no list, or nobody sends to it. It’s the cheapest traffic this shop isn’t getting.</li>
<li><b>Referral is thin.</b> The vet down the road and the HOA newsletter probably don’t know the site exists.</li>
</ul>
<p>Three other shapes show up a lot, and each one points to a different starting place.</p>
<p><b>Mostly Direct, very little Search.</b> The site works like a business card: people who already know you look you up, and strangers never find it. Start with tactics 1 to 4. If the site barely shows up at all, our post on {L('/blog/why-isnt-my-website-showing-up-on-google/', 'why a website isn’t showing up on Google')} walks through the technical causes first.</p>
<p><b>Mostly Search, nothing else.</b> Healthy, but fragile. One Google update or one new competitor in The Woodlands and the pipe narrows. Add email and referral sources.</p>
<p><b>Mostly Paid.</b> The traffic stops the day the card does. Keep the ads, but start building free sources underneath them now.</p>"""),

            ("Do you need more traffic, or more from the traffic you already have?", f"""<p>Check this before you spend a month chasing visitors. If 1,500 people a month visit a Katy roofing site and four of them call, doubling traffic gets you eight calls. Fixing the page so 1% of visitors call gets you fifteen, with no new traffic at all.</p>
<p>That 1% is the <i>conversion rate</i>: the share of visitors who do the thing you want, like calling, booking or filling out a form. If yours is low, start with the page. Our posts on {L('/blog/turn-your-website-into-a-lead-machine/', 'turning a website into a lead machine')} and {L('/blog/clicks-to-customers-conversion-funnel/', 'turning clicks into customers')} cover it.</p>
<p>The other trap is traffic that isn’t from customers. A post called "Why is Houston so humid?" might pull thousands of visits from people in Ohio. That’s traffic, not business.</p>
<!--fig:quality-->"""),

            ("Search traffic: tactics 1 to 5", f"""<h3>1. Give every service its own page</h3>
<p>A single "Services" page that lists eight things can’t rank for eight different searches. Google matches a search to a page.</p>
<p>Say you’re a plumber in Katy. "Water heater replacement," "slab leak repair" and "drain cleaning" are three separate searches from three different moods: one planned, one panicked, one annoyed. Each deserves its own page: what the job involves, what affects the price, which areas you cover, real photos, and a phone number at the top. Our guide to {L('/blog/power-of-local-landing-pages/', 'local landing pages')} goes further on structure, including when separate pages for Cypress or Sugar Land make sense and when they’re just duplicate filler.</p>

<h3>2. Rewrite titles for the searches you almost win</h3>
<p>This is the fastest search win most sites have. In Search Console, open Performance, click the Queries tab and sort by impressions. Look for searches where your average position is between about 5 and 15 and your click-through rate is low. Google already thinks your page is relevant. People just aren’t choosing it.</p>
<p>The fix is usually the title, the blue headline in the results. Google says a good title is "unique to the page, clear and concise, and accurately describes the contents of the page," per {SRC['starter']}. In practice:</p>
<p><b>Before:</b> Home | Smith Services LLC<br><b>After:</b> Water Heater Repair and Replacement in Katy, TX | Smith Plumbing</p>
<p>The meta description, the gray text under the title, has no fixed length limit, but Google cuts it off to fit the screen, per {SRC['snippet']}. We aim for about 150 characters that say what the page offers and who it’s for.</p>
<!--fig:titlefix-->

<h3>3. Answer the questions customers ask on the phone</h3>
<p>{SRC['ahrefs']} found that 96.55% of pages get no traffic from Google at all. Most of those pages answer questions nobody asked, or answer them worse than ten other pages do.</p>
<p>So pick topics from real questions. The ones your front desk answers every week. The "People also ask" box when you search your own services. The question-style searches in Search Console. A Conroe HVAC company might write "How often should you replace an AC filter in Houston humidity?" A Woodlands med spa might write "How long does Botox take to work?" Answer it in the first two sentences, then add what only someone who does the work would know. Our post on {L('/blog/blogging-for-local-seo/', 'blogging for local SEO')} has more on choosing topics.</p>

<h3>4. Make your pages fast on a phone</h3>
<p>About half of U.S. web traffic is on phones: 49.1% in September 2026, per {SRC['statc']}. Slow pages lose those visitors before they see anything, and Google measures it. Its Core Web Vitals call a page "good" when the main content loads within 2.5 seconds, the page responds to a tap within 200 milliseconds and the layout doesn’t jump around as it loads, per {SRC['cwv']}.</p>
<p>Run your homepage and top service page through Google’s free PageSpeed Insights tool. The usual culprits are giant photos straight off a phone, chat widgets, and old tracking scripts from an agency you fired in 2021. Our guide on {L('/blog/how-fast-should-your-website-load/', 'how fast a website should load')} has the targets and fixes.</p>

<h3>5. Don’t ignore Bing</h3>
<p>Bing is a small slice of search, but it’s the default on a lot of Windows computers in offices around Houston. Setting up Bing Webmaster Tools and submitting your sitemap takes an afternoon.</p>"""),

            ("Maps and local listings: tactics 6 to 8", f"""<h3>6. Finish your Google Business Profile, then tag its link</h3>
<p>For a local business, the Business Profile often sends more website visits than owners expect. Google says local results are based mainly on three things: relevance (how well the profile matches the search), distance (how far the business is from the searcher) and prominence (how well known the business is, including links and reviews), per {SRC['local']}. The same page states plainly that you can’t pay for a better local ranking.</p>
<p>You can’t move your building, so work on the other two. Pick the most specific primary category. Fill in services, hours, service areas and attributes. Add real photos every month. Then tag the website link with the UTM from earlier, so you can see exactly how many visits the profile sends.</p>
<!--fig:map-->
<p>Distance explains a lot of frustration. A shop near Market Street in The Woodlands will show up easily for people searching nearby and much less often for someone in Katy, 40-plus miles away, no matter how good the profile is. Our post on {L('/blog/rank-in-google-map-pack-houston/', 'ranking in the Google map pack')} covers what moves the needle inside your real radius.</p>

<h3>7. Ask for reviews every week</h3>
<p>Reviews feed prominence, and they also decide whether the person who sees your listing clicks it. The trick is a habit, not a campaign: ask every happy customer, the same day, with a direct link. Don’t buy reviews, and don’t only ask the people you know loved you; the FTC’s rule on fake reviews applies to small businesses too. Our {L('/blog/complete-guide-google-reviews/', 'guide to Google reviews')} has the scripts and the link setup.</p>

<h3>8. Claim Apple Maps and Bing Places, and keep your details identical</h3>
<p>Plenty of iPhone owners ask Siri or open Apple Maps instead of Google. If you haven’t claimed your place card in Apple Business Connect, someone else’s data is describing you. Same with Bing Places. Make sure your business name, address and phone number match your website and Google profile exactly, down to "Suite" versus "Ste." Our post on {L('/blog/apple-business-connect-bing-places-houston/', 'Apple Business Connect and Bing Places')} has the steps.</p>"""),

            ("Referral traffic: tactics 9 and 10", f"""<h3>9. Get links from places your customers already visit</h3>
<p>Referral traffic comes from links on other sites. The best ones send visitors and help your search rankings at the same time, because links are part of how Google judges prominence.</p>
<p>The easy wins are boring and real: your chamber directory, the youth soccer league you sponsor in Klein or Cy-Fair, your suppliers’ "where to buy" pages, the HOA vendor list. Each is a page a real Houston-area customer might already be reading. Our guides on {L('/blog/local-link-building-houston/', 'local link building')} and {L('/blog/chambers-networking-groups-the-woodlands-houston/', 'chambers and networking groups')} list where to start.</p>

<h3>10. Give local reporters something worth a link</h3>
<p>Community Impact, the Houston Chronicle and the TV stations all cover local business, and their stories link out. They don’t cover "we’re having a sale." They do cover the first business of its kind in Magnolia, or freeze-prep advice from a plumber the week of a hard freeze. In late May, before hurricane season, reporters need local experts who can explain generators and roofs in plain English. Our post on {L('/blog/get-press-coverage-houston-the-woodlands/', 'getting press coverage in Houston and The Woodlands')} has pitch examples.</p>"""),

            ("Social traffic: tactics 11 and 12", f"""<h3>11. Post things that end on a page</h3>
<p>A post can earn likes all day and send nobody to your site. The posts that send traffic point somewhere specific: the menu, the booking page, the full before-and-after gallery, the price guide. Tell people what’s on the other side of the click.</p>
<p>Put a tagged link in your bio. Instagram lets you add up to five links to a profile, per {SRC['iglinks']}, so link the pages people want most, not only the homepage. Tag each link with a UTM so you know which platform sends real visits rather than guessing from likes.</p>

<h3>12. Turn your answers into short videos</h3>
<p>Each phone question from tactic 3 is also a 30-second video. Answer it in the first five seconds and end with "the full guide is on our site." One answer becomes a page, a Reel, a TikTok and a Business Profile post. Our comparison of {L('/blog/facebook-vs-instagram-vs-tiktok-local-business/', 'Facebook, Instagram and TikTok for local businesses')} helps you pick which platform deserves the effort.</p>"""),

            ("Email and direct traffic: tactic 13", f"""<h3>13. Build an email list and send to it once a month</h3>
<p>Email traffic is traffic you own. Google can change its algorithm and Meta its feed, but nobody can stop you from emailing customers who asked to hear from you.</p>
<p>Start by collecting addresses everywhere you already talk to people: the booking form, the receipt, the checkout counter. Send one useful email a month. A seasonal reminder works well in Houston because the seasons are so predictable: AC tune-ups in April, hurricane prep in late May, freeze prep in December. Every email links to a page on your site. Our {L('/blog/email-marketing-basics/', 'email marketing basics')} post covers tools and what to send.</p>
<p>Direct traffic grows from the offline world: the truck wrap on I-45, the yard sign in a Kingwood front lawn, the business card, the guy at the gym who mentions you. Put a short, easy-to-type web address on all of it, and you’ll see Direct climb.</p>"""),

            ("Paid traffic: tactic 14", f"""<h3>14. Pay only for searches that mean business, and send them to a page that converts</h3>
<p>Ads are the fastest way to add traffic and to waste money. Two rules keep it sane.</p>
<p>First, buy intent, not volume. "Emergency plumber Spring TX" is someone with water on the floor. "How to fix a leaky faucet" is someone who wants to do it themselves. Add negative keywords like <i>diy</i>, <i>free</i>, <i>jobs</i> and <i>salary</i> so your ads skip the searches that never turn into customers. Our {L('/blog/negative-keywords-list-houston-service-businesses/', 'negative keywords list')} has a starting set.</p>
<p>Second, never send paid clicks to a page you haven’t fixed. Paying for traffic to a slow page with no phone number is buying a leak. Our {L('/blog/small-business-guide-google-ads-2026/', 'small business guide to Google Ads')} covers setup, and our {L('/services/search-marketing/', 'search marketing team')} runs these campaigns when owners would rather not.</p>"""),

            ("AI assistants: tactic 15", f"""<h3>15. Be the clearest answer for AI tools to cite</h3>
<p>GA4 now has a channel just for visits from AI tools like ChatGPT, Gemini and Copilot, per {SRC['channels']}. It’s small for most local sites today. Worth knowing: visits from Google’s own AI Overviews and AI Mode don’t go there. They count as Organic Search.</p>
<p>AI tools tend to cite pages that state facts plainly: what you do, where, for whom, roughly what it costs, what customers say. That’s the same work as tactics 1, 3 and 8. A page that says "We repair foundations in Pearland, Friendswood and Clear Lake; most pier jobs take two to three days" is easy for a machine to quote. A page that says "Your trusted partner for all your structural needs" gives it nothing to work with. More in our guide to {L('/blog/show-up-in-chatgpt-ai-search-aeo/', 'showing up in ChatGPT and AI search')}.</p>"""),

            ("How long does it take to increase website traffic?", f"""<p>It depends on the source. Google says that "some changes might take effect in a few hours, others could take several months," per {SRC['starter']}. That matches what we see. Here’s roughly how long each group of tactics takes to show up in the numbers, in our experience:</p>
<!--fig:speed-->
<p>The faster a source responds, the sooner it usually stops. Ads work this week and end when you stop paying. Pages and links take months and keep working for years. Run one fast source and one slow one at the same time.</p>"""),

            ("A one-hour monthly traffic check", f"""<p>Pick a day each month and do the same five things. It’s the habit that keeps everything above from becoming a one-time project you abandon in March.</p>
<!--fig:routine-->
<p>Write down three numbers each month: total visits, visits from your best channel, and leads. After six months you’ll know which tactics paid off for your business. If you want help with the build side, our {L('/services/web-design-seo-pr/', 'web design and SEO team')} does this work for Houston-area businesses.</p>
<p>And if you’d like a senior strategist to look at where your traffic comes from and build a custom plan around your goals, <a href="/contact/">get in touch</a>.</p>"""),
        ],
        "faq": [
            ("Why is my website traffic going down?",
             "Start with GA4’s Traffic acquisition report and compare the last 90 days to the same period last year, so seasons don’t fool you. Find which channel dropped. If Organic Search fell, check Search Console for pages that lost clicks and for indexing errors. If Direct fell, look at offline marketing you stopped. If Paid fell, check your ad budget. A drop usually has a specific cause."),
            ("How many visitors should a small business website get?",
             "There’s no standard number, because a wedding venue and a plumber live in very different search markets. A local service business might do fine with a few hundred visits a month if the right people are visiting. Judge the site by leads per month and conversion rate rather than raw traffic. If leads are flat while traffic climbs, the extra visitors probably aren’t customers."),
            ("Does posting on social media increase website traffic?",
             "Only if the posts give people a reason to click. Most social posts are designed to be enjoyed inside the app, so they earn likes but very few visits. Posts that point to something specific, like a menu, a booking page or a full guide, send more traffic. Add UTM tags to every link so GA4 shows which platform actually sends visitors."),
            ("Is direct traffic good or bad?",
             "Mostly good. Direct traffic usually means people typed your address or used a bookmark, which suggests they already know your business. Some of it is also traffic GA4 couldn’t trace, such as clicks from certain apps or untagged email links. If Direct is unusually high, add UTM tags to your Business Profile, email and social links so fewer visits end up unlabeled."),
            ("Can I increase website traffic without paying for ads?",
             "Yes. Most of the tactics that last are free apart from your time: a page for every service, better titles, answers to real customer questions, a complete Google Business Profile, steady reviews, local links and a monthly email. They take longer than ads, often several months, but they keep working after you stop. Ads are best used alongside them, not instead of them."),
        ],
        "figures": {
            "numbers": {
                "type": "stats",
                "title": "Three numbers behind website traffic",
                "stats": [["19", "Default channels GA4 sorts visits into"], ["96.55%", "Pages with no Google traffic at all"], ["49.1%", "U.S. web traffic on phones, Sept. 2026"]],
                "note": "Sources: Google Analytics Help, Ahrefs (2023), StatCounter",
                "alt": "Website traffic statistics for small businesses in Houston and The Woodlands: GA4 channels, pages with no Google traffic, mobile share",
                "caption": "Most pages get no search traffic, and half of visits happen on a phone.",
            },
            "mix": {
                "type": "columns",
                "title": "Where a grooming shop’s visits came from",
                "sub": "Hypothetical shop in Spring, TX, last 90 days, share of sessions",
                "labels": ["Search", "Direct", "Social", "Referral", "Paid", "AI", "Email"],
                "values": [38, 31, 12, 8, 6, 3, 2],
                "highlight": [0, 6],
                "y_label": "% of sessions",
                "note": "Illustrative example",
                "alt": "Column chart of website traffic sources for a hypothetical dog grooming shop in Spring near Houston and The Woodlands",
                "caption": "Search leads, email barely registers. That gap is the first thing we’d work on.",
            },
            "quality": {
                "type": "compare",
                "title": "Traffic that looks good vs. traffic that pays",
                "left": {"title": "Looks good", "items": ["Viral post read by people in Ohio", "Visitors bounce off the homepage", "Clicks from searches like 'free' or 'DIY'", "Paid clicks to a slow page", "Traffic counted, leads not tracked"]},
                "right": {"title": "Pays", "items": ["Searches from your service area", "Visitors land on a matching service page", "Searches with a job in mind", "Ads sent to a page that converts", "Calls and forms tracked by source"]},
                "alt": "Comparison of low-value and high-value website traffic for small businesses in Houston and The Woodlands",
                "caption": "A smaller number of the right visitors beats a big number of the wrong ones.",
            },
            "titlefix": {
                "type": "checklist",
                "title": "The one-hour title rewrite",
                "sub": "Using Search Console’s Performance report",
                "items": ["Open Performance, then the Queries tab", "Sort by impressions, last 3 months", "Find positions 5 to 15 with low CTR", "Click the query, then the Pages tab", "Rewrite that page’s title to match the search", "Add the town if the search includes one", "Write a meta description of about 150 characters", "Note the date and check again in 4 weeks"],
                "alt": "Checklist for rewriting page titles in Google Search Console to increase website traffic for Houston and The Woodlands businesses",
                "caption": "Google already shows these pages. Better titles earn more of the clicks.",
            },
            "map": {
                "type": "map",
                "title": "Distance limits how far a listing reaches",
                "sub": "A Business Profile near The Woodlands shows up most for nearby searchers",
                "highlight": ["The Woodlands", "Spring", "Conroe", "Shenandoah", "Tomball", "Katy"],
                "alt": "Map of Greater Houston showing how distance from The Woodlands affects Google Business Profile traffic in Spring, Conroe, Tomball and Katy",
                "caption": "Relevance and prominence you can improve. Distance you can only plan around.",
            },
            "speed": {
                "type": "bars",
                "title": "How soon each source moves the numbers",
                "sub": "Typical weeks until a change shows up in GA4",
                "items": [["Paid search and social ads", 1, "Days"], ["Email to an existing list", 1, "Days"], ["Business Profile fixes", 4, "2-6 wks"], ["Title and description rewrites", 5, "3-8 wks"], ["Reviews and local links", 10, "2-4 mo"], ["New service pages and answers", 16, "3-6 mo"]],
                "highlight": [5],
                "note": "Our experience across local accounts, not a benchmark",
                "alt": "Bar chart of how long website traffic tactics take to show results for Houston and The Woodlands small businesses",
                "caption": "Run one fast source and one slow one together.",
            },
            "routine": {
                "type": "steps",
                "title": "The monthly traffic check",
                "sub": "About an hour, same day every month",
                "steps": [["Traffic acquisition", "Compare channels to last month and last year."], ["Search Console", "Find queries with impressions and few clicks."], ["Business Profile", "Check calls, website clicks and search terms."], ["Leads", "Count calls and forms by source."], ["Pick one fix", "Choose a single tactic for next month and do it."]],
                "alt": "Five-step monthly website traffic review for small businesses in Houston and The Woodlands",
                "caption": "One fix a month adds up to twelve a year.",
            },
        },
    },

    # ------------------------------------------------------------------ post 2: make a business website
    {
        "slug": "how-to-start-a-business-website",
        "title": "How to Make a Website for Your Business: A Step-by-Step Guide",
        "seo_title": "How to Make a Website for Your Business (2026 Guide)",
        "desc": "How to make a website for your business, step by step: name, domain, platform, pages, words, photos, tracking, legal pages and a launch day checklist.",
        "category": "Websites",
        "icons": ["Google", "Search Console", "Google Business Profile"],
        "art": "b2",
        "hero": "layout",
        "hero_alt": "Illustration of a website layout for how to make a website for your business in Houston and The Woodlands",
        "related": ["how-much-does-a-website-cost-the-woodlands", "wordpress-vs-wix-vs-squarespace-vs-webflow-small-business", "10-website-mistakes-costing-customers"],
        "sections": [
            (None, f"""<p>Our verdict first. Most small businesses need a site of five to ten pages, built on a platform somebody at the business can update, with a domain the owner controls. Everything else is detail. The detail matters, which is why the rest of this guide exists, but if you remember one sentence, make it that one.</p>
<p><b>The short answer:</b> to make a website for your business, settle your legal name, buy a .com in your own name, choose a builder like Squarespace or Wix (or hire a WordPress pro), plan one page per service, write the words before the design, add real photos, set up tracking, then connect Google Search Console.</p>
<!--fig:roadmap-->
<p>Each step below has a decision point, marked as one, where your answer changes what you do next. We’ve also included what we’d do if it were our money. Examples are from Houston and The Woodlands, where we build sites, but the steps work anywhere in Texas and most of them anywhere at all.</p>"""),

            ("Step 1: Settle your business name (in the eyes of the state)", f"""<p>Before buying anything, make sure the name on the site is a name you’re allowed to use. In Texas the paperwork depends on how the business is set up.</p>
<p>If you’re a sole proprietor or general partnership operating under a name other than your own, you file a DBA ("doing business as") certificate with the county where you do business, per {SRC['cohdba']}. That’s the Harris County Clerk for most of Houston, and the Montgomery County Clerk if you’re in The Woodlands or Conroe. If you’re an LLC or corporation using a name that isn’t your exact legal name, you file an assumed name certificate (Form 503) with the Texas Secretary of State, and the fee is $25, per {SRC['sos503']}.</p>
<p>One thing people get wrong: the city’s own guidance says filing a DBA "does not secure nor protect your business name." It’s a public record of who’s behind the name. Protecting a name is a trademark question for an attorney.</p>
<p><b>Decision point:</b> if a search turns up another business with your name in the same line of work nearby, change the name now. Changing it after you’ve printed trucks and built a site costs far more.</p>"""),

            ("Step 2: Decide what the website has to do", f"""<p>Every site needs one main job. Write it in a sentence before you look at a single template.</p>
<ul>
<li>"Get homeowners in Kingwood and Humble to call for a quote." (Most service businesses.)</li>
<li>"Get people to book an appointment online." (Salons, med spas, dentists, trainers.)</li>
<li>"Sell products and ship them." (Online stores.)</li>
<li>"Make people trust us before a sales meeting." (B2B, law firms, financial advisors.)</li>
</ul>
<p>The job decides the platform, the pages and the button that sits at the top of every page. A site that tries to do all four usually does none of them well.</p>
<p><b>Decision point:</b> if the job is "sell products," you need e-commerce features, and the platform choice in step 4 narrows. If you’ll collect sales tax on items or taxable services sold to Texans, you’ll also need a sales and use tax permit, per {SRC['permit']}.</p>"""),

            ("Step 3: Buy a domain, and make sure it’s yours", f"""<p>Your domain is your web address, like yourbusiness.com. It’s cheap: Verisign, which runs .com, set its wholesale price at $10.97 a year starting Nov. 1, 2026, per {SRC['verisign']}, and registrars add a markup on top. Expect roughly $11 to $25 a year for a .com, and watch for a cheap first year that renews at double.</p>
<p>A few rules we follow:</p>
<ul>
<li>Get a .com if you can. People type it by habit.</li>
<li>Short and easy to say beats clever. Test it by saying it over the phone once. If you have to spell it, keep looking.</li>
<li>Skip hyphens and numbers unless they’re part of your name.</li>
<li>A town in the name, like woodlandsdental.com, is fine if it’s your real market, but it can box you in if you expand to Cypress or Sugar Land later.</li>
</ul>
<p>The most important rule isn’t about the name at all. <b>Register it in your business’s name, with an email address you control, and turn on auto-renew.</b> When a designer registers the domain in their own account, they hold your website and your email. We see the fallout of that every year.</p>
<!--fig:keynums-->
<p><b>Decision point:</b> if someone already owns the .com you want, try a variation with your service or town before paying a domain broker. A clean variation usually beats an expensive exact match.</p>"""),

            ("Step 4: Choose how you’ll build it", f"""<p>This is the biggest decision, and it hinges on one question: who will update the site after launch?</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Route</th><th>Price shown on official pages</th><th>Good fit</th><th>Watch out for</th></tr></thead>
<tbody>
<tr><td>Squarespace</td><td>Basic $19/mo, Core $29/mo billed yearly</td><td>Owners who want to edit it themselves and like clean design</td><td>Basic adds a 2% fee on store sales</td></tr>
<tr><td>Wix</td><td>About $17 to $40/mo billed yearly; varies by location</td><td>DIY owners who want lots of add-ons</td><td>Hard to move off later</td></tr>
<tr><td>WordPress.com</td><td>Personal $4/mo, Business $25/mo billed yearly</td><td>Blogs and content-heavy sites, hosted for you</td><td>Check which plan allows plugins</td></tr>
<tr><td>Self-hosted WordPress</td><td>Hosting from a few dollars a month on promo; SiteGround’s StartUp renews at $17.99/mo</td><td>Sites with many pages, custom features or a pro maintaining them</td><td>Updates and security are on you</td></tr>
<tr><td>Hire a designer or agency</td><td>Quoted per project</td><td>Owners whose time is worth more than the savings</td><td>Who owns the logins and the domain</td></tr>
</tbody></table></div>
<p>Prices from {SRC['sqs']}, {SRC['wix']}, {SRC['wpcom']} and {SRC['sg']}, as checked in late November 2026. They change often, so check before you buy, and always budget from the renewal price, not the promo.</p>
<!--fig:route-->
<p>Our deeper comparison is in {L('/blog/wordpress-vs-wix-vs-squarespace-vs-webflow-small-business/', 'WordPress vs. Wix vs. Squarespace vs. Webflow')}. If you’re leaning toward hiring someone, {L('/blog/how-much-does-a-website-cost-the-woodlands/', 'what a website costs in The Woodlands')} gives realistic project ranges, and {L('/blog/diy-vs-hiring-an-agency/', 'DIY vs. hiring an agency')} covers the trade-off honestly.</p>
<p><b>Decision point:</b> if nobody at the business will log in at least once a month, don’t pick self-hosted WordPress unless someone is paid to maintain it. An abandoned WordPress site is a security problem waiting for a date.</p>"""),

            ("Step 5: Set up business email on your domain", f"""<p>Do this the same day you buy the domain. An address like jane@yourbusiness.com looks more established than yourbusiness@gmail.com, and it stays with the business if an employee leaves.</p>
<p>Google Workspace starts at $7 per user per month, per {SRC['gws']}, and Microsoft 365 is the other common choice. Either one connects to your domain with a few DNS records, which your registrar or builder will walk you through.</p>
<p>While you’re in the DNS settings, keep a note of who can get in. The same login controls your email, your website address and later your Search Console verification. Two people at the business should have it, in a password manager the business owns.</p>"""),

            ("Step 6: Plan your pages", f"""<p>Plan pages on paper before you open a builder. For most service businesses this is plenty:</p>
<!--fig:pages-->
<p>The page that matters most for search is the one most people skip: <b>a separate page for each main service.</b> "Drain cleaning" and "water heater installation" are different searches, and a single Services page can’t rank for both. Each service page gets its own headline, a plain explanation of the work, what affects the price, photos and a call button.</p>
<p><b>Decision point:</b> if you serve a wide area, say from Conroe down I-45 to Spring and over to Tomball and Magnolia, consider pages for your main towns. Only build them if each one can say something specific about that town: jobs you’ve done there, travel times, local rules. Swapping the town name on identical pages doesn’t help anyone and can backfire.</p>
<!--fig:area-->"""),

            ("Step 7: Write the words before anyone designs anything", f"""<p>Designers fill empty space with placeholder text, and placeholder text has a way of surviving to launch day. Write first.</p>
<p>For the homepage, answer four questions in the top section: what you do, where you do it, why someone should pick you, and how to get started. "Same-week foundation repair in Pearland, Friendswood and Clear Lake. Lifetime transferable warranty. Call for a free inspection." That’s a headline, a proof point and a next step in three short lines. Compare "Welcome to our website! We are passionate about excellence," which says nothing a competitor couldn’t say.</p>
<p>Our post on {L('/blog/what-makes-a-homepage-convert/', 'what makes a homepage convert')} goes section by section. And if you need help with the About page and your short business descriptions, we wrote a separate guide on {L('/blog/how-to-write-a-business-description/', 'how to write a business description')}, with fill-in-the-blank templates.</p>
<p>Read every page out loud before it goes live. If a sentence sounds like something you’d never say to a customer, rewrite it.</p>"""),

            ("Step 8: Get real photos", f"""<p>Stock photos of smiling models in hard hats don’t build trust. Photos of your actual team, trucks, shop and finished work do. A phone is fine if you shoot in good light and hold it steady.</p>
<p>In Houston, shoot exteriors in the morning. By early afternoon from May to September, the light is harsh, everyone’s squinting and the shirts have sweat marks. For team photos, a shady spot outside the shop at 9 a.m. beats a dim office every time.</p>
<p>Before uploading, shrink the files. A photo straight off a modern phone is often several megabytes, and a page with ten of them loads slowly on a phone signal along the Grand Parkway. Most builders resize automatically; on WordPress, use an image compression plugin or resize before upload.</p>"""),

            ("Step 9: Build it for phones first, and for everyone", f"""<p>Design the phone version first and let the desktop version follow. The phone is where many of your visitors will see the site, especially the ones looking for your number in a hurry.</p>
<p>Google’s Core Web Vitals give you targets to check after you build: the main content should load within 2.5 seconds, the page should respond to a tap within 200 milliseconds, and the layout should stay stable as it loads, per {SRC['cwv']}. Run your pages through PageSpeed Insights before launch.</p>
<p>Accessibility counts too. The U.S. Justice Department’s position is that businesses open to the public must make what they offer online accessible to people with disabilities, and it points to the WCAG standards as helpful guidance, per {SRC['ada']}. In practice: real text instead of text baked into images, alt text on photos, enough color contrast, forms that work with a keyboard. Our posts on {L('/blog/mobile-first-design-houston-service-businesses/', 'mobile-first design')} and {L('/blog/website-accessibility-matters/', 'website accessibility')} have checklists.</p>"""),

            ("Step 10: Set up forms, calls and tracking", f"""<p>A site that can’t tell you where leads came from will leave you guessing about every marketing dollar later. Set it up now, while the site is empty and easy to test.</p>
<ul>
<li>Make every phone number tappable on mobile.</li>
<li>Send form submissions to two inboxes, so a sick day doesn’t mean a lost lead.</li>
<li>Install Google Analytics 4 and mark form submissions and phone clicks as key events (GA4's name for the actions you care about).</li>
<li>Add a thank-you page or message, so customers know the form went through.</li>
</ul>
<p>Our guide on {L('/blog/track-form-submissions-phone-calls-ga4-google-ads/', 'tracking form submissions and phone calls')} has the step-by-step setup.</p>"""),

            ("Step 11: Add the legal pages and the padlock", f"""<p>You need a privacy policy if the site collects anything from visitors, including contact forms and analytics. Ad platforms ask for one if you run lead forms, too. Texas has its own privacy law, the Texas Data Privacy and Security Act, in effect since July 1, 2024. Small businesses are generally exempt, but they still need consent to sell sensitive personal data, per {SRC['tdpsa']}. Ask your attorney how it applies to you; a template from your website builder is a starting point, not legal advice.</p>
<p>Your site also needs HTTPS, the padlock in the address bar. It should cost nothing: {SRC['le']} issues free certificates, and nearly every builder and host includes them. If someone is charging you yearly for "SSL" on a simple site, ask what you’re getting for it.</p>"""),

            ("Step 12: Connect Google before launch day", f"""<p>Three connections tell Google your site exists and let you see how it’s doing.</p>
<p><b>Google Search Console.</b> Add your site as a Domain property, which covers every version of your address (with and without www, http and https) and is verified with a DNS record, per {SRC['gscprop']}. It’s the only free place that shows which searches bring people to your site.</p>
<p><b>A sitemap.</b> Most builders create one automatically. Google says a site of about 500 pages or fewer might not need one, per {SRC['sitemap']}, but submitting it in Search Console costs nothing and helps new sites get found.</p>
<p><b>Your Google Business Profile.</b> Add the new web address, and use the main service page instead of the homepage if one service is most of your business. Structured data (code that labels your name, address and hours for search engines) is a good extra; our {L('/blog/local-business-schema-markup-guide/', 'local business schema guide')} shows how.</p>"""),

            ("What should you check on launch day?", f"""<p>Launch on a Tuesday or Wednesday morning, not Friday at 5 p.m. If something breaks, you want a full working day to fix it.</p>
<!--fig:launch-->
<p>If you’re replacing an old site rather than starting fresh, there’s one more job: redirect every old page address to its new equivalent. Skip it and the rankings the old site earned disappear. Our guide on {L('/blog/website-redesign-without-losing-seo-rankings/', 'redesigning without losing rankings')} covers it.</p>"""),

            ("How long does it take to make a business website?", f"""<p>A DIY site on Squarespace or Wix can go live in a weekend if the words and photos are ready. That’s the catch: they rarely are. In our experience, writing and gathering photos takes longer than the build for most owners.</p>
<!--fig:timeline-->
<p>A site built by a designer or agency usually takes four to ten weeks, depending on page count and how fast the business sends content and approvals. The fastest projects we see are the ones where the owner did steps 1 through 3 before the first meeting.</p>
<p>After launch, plan on a little time each month: a new photo, an updated price, a new FAQ answer. A site that changes now and then looks alive to customers and to Google. And before you sign off, read our list of {L('/blog/10-website-mistakes-costing-customers/', 'website mistakes that cost customers')} once more with fresh eyes.</p>
<p>If you’d rather hand the whole build to a senior team, tell us about your business and goals and we’ll put together a custom plan. <a href="/contact/">Get in touch</a>.</p>"""),
        ],
        "faq": [
            ("Can I make a business website for free?",
             "You can build one on a free plan from Wix and some other builders, but the address will include the builder’s name and the site may show its ads. For a real business, that looks temporary. The minimum we’d recommend is a paid plan on a builder plus your own .com domain, which together usually cost a few hundred dollars a year. That’s cheaper than one missed customer."),
            ("How much does it cost to make a website for a small business?",
             "Doing it yourself on a builder usually runs a few hundred dollars a year for the plan and domain, plus your time. Hiring a freelancer or agency is a one-time project fee that depends on page count, copywriting, photography and features like booking or e-commerce, plus monthly hosting and maintenance. Get at least two quotes that spell out who owns the domain, the content and the logins."),
            ("Should I use Wix, Squarespace or WordPress for my business website?",
             "Pick based on who will update the site. If you’ll make changes yourself and the site is mostly pages, Squarespace or Wix is simpler because they handle hosting, security and updates. If the site will grow to dozens of pages, needs custom features, or will be maintained by a professional, WordPress gives more control. Whichever you choose, keep the domain in your own account."),
            ("What pages does a small business website need?",
             "Most service businesses need a homepage, a page for each main service, an About page, a contact page with a form and a tappable phone number, a reviews or work examples page, and a privacy policy. Businesses that serve several towns can add area pages if each one says something specific. A short FAQ page helps answer the questions your staff hears every day."),
            ("Do I need a DBA to make a website in Texas?",
             "You don’t need one to build a website, but you may need one to do business under a name that isn’t your legal name. Texas sole proprietors and general partnerships file a DBA with the county clerk where they do business. LLCs and corporations file an assumed name certificate with the Texas Secretary of State for a $25 fee. A DBA does not protect the name; that takes a trademark."),
        ],
        "figures": {
            "roadmap": {
                "type": "steps",
                "title": "From idea to launch in six stages",
                "sub": "The order matters more than the speed",
                "steps": [["Name and job", "Settle the legal name and the site’s one main job."], ["Domain and email", "Buy the .com in your name; set up email on it."], ["Platform", "Pick a builder, WordPress or a pro, by who will update it."], ["Pages and words", "Plan one page per service; write before design."], ["Build and track", "Phone-first build, forms, call tracking, legal pages."], ["Connect and launch", "Search Console, Business Profile, launch checklist."]],
                "alt": "Six-stage roadmap for how to make a business website for small businesses in Houston and The Woodlands",
                "caption": "Each stage has a decision point that changes the next one.",
            },
            "route": {
                "type": "compare",
                "title": "Build it yourself or hire it out?",
                "left": {"title": "DIY on a builder", "items": ["Evenings and weekends go to it", "Stalls until the content is written", "You learn and maintain the editor", "Design limited by the template", "Tracking and SEO setup are on you"]},
                "right": {"title": "Hire a pro", "items": ["Higher upfront cost", "Usually four to ten weeks", "Words and photos planned with you", "Built around your services", "Tracking set up from day one"]},
                "alt": "Comparison of building a business website yourself versus hiring a web designer in Houston and The Woodlands",
                "caption": "Either works. The wrong choice is the one nobody maintains.",
            },
            "pages": {
                "type": "checklist",
                "title": "Pages most service businesses need",
                "sub": "Start here, then add only what earns its place",
                "items": ["Homepage with phone and main button at the top", "One page per main service", "About page with real people and photos", "Reviews or examples of your work", "Contact page with form, map and hours", "Service area pages (only if each is specific)", "FAQ answering what your staff hears daily", "Privacy policy"],
                "alt": "Checklist of website pages a small business in Houston and The Woodlands needs, from homepage to privacy policy",
                "caption": "Five to ten pages covers most local businesses.",
            },
            "area": {
                "type": "map",
                "title": "One possible service area, four town pages",
                "sub": "Hypothetical business based in Conroe working south along I-45 and west",
                "highlight": ["Conroe", "The Woodlands", "Spring", "Tomball", "Magnolia"],
                "note": "Illustrative example",
                "alt": "Map of a hypothetical service area around Conroe, The Woodlands, Spring, Tomball and Magnolia for business website town pages",
                "caption": "Build a town page only when you have something real to say about that town.",
            },
            "launch": {
                "type": "checklist",
                "title": "Launch day checklist",
                "sub": "Do it on a weekday morning",
                "items": ["Submit every form and confirm both inboxes get it", "Tap every phone number on a real phone", "Check each page on a phone and a laptop", "Confirm the padlock shows on every page", "Check GA4 records a visit and a form", "Update the Business Profile website link", "Submit the sitemap in Search Console", "Redirect old page addresses if replacing a site", "Email your customer list the news"],
                "alt": "Launch day checklist for a new small business website in Houston and The Woodlands",
                "caption": "Most launch problems are broken forms. Test them first.",
            },
            "timeline": {
                "type": "bars",
                "title": "Where the time goes on a typical DIY site",
                "sub": "Hours for a seven-page service business site",
                "items": [["Writing the words", 14, "14 hrs"], ["Gathering and editing photos", 8, "8 hrs"], ["Building pages in the editor", 7, "7 hrs"], ["Forms, tracking, legal pages", 3, "3 hrs"], ["Domain, email and DNS", 2, "2 hrs"], ["Testing and launch", 2, "2 hrs"]],
                "highlight": [0],
                "note": "Illustrative example",
                "alt": "Bar chart of hours spent building a do-it-yourself small business website in Houston and The Woodlands",
                "caption": "The build is the quick part. The words take longest.",
            },
            "keynums": {
                "type": "stats",
                "title": "Numbers worth knowing before you start",
                "stats": [["$10.97", ".com wholesale price per year, from Nov. 2026"], ["$25", "Texas assumed name filing for LLCs and corporations"], ["$7", "Google Workspace email, per user per month"], ["2.5 sec", "Google’s target for main content to load"]],
                "note": "Sources: Webhosting.today, Texas SOS, Google Workspace, web.dev",
                "alt": "Key costs and targets for making a small business website in Houston and The Woodlands: domain, assumed name filing, email and load time",
                "caption": "Most of the essentials are cheap. The expensive part is your time.",
            },
        },
    },

    # ------------------------------------------------------------------ post 3: business description
    {
        "slug": "how-to-write-a-business-description",
        "title": "How to Write a Business Description (With Examples and Templates)",
        "seo_title": "How to Write a Business Description: Templates & Examples",
        "desc": "How to write a business description that works: fill-in-the-blank templates and before/after examples for Google Business Profile, About pages and bios.",
        "category": "Websites & branding",
        "icons": ["Google Business Profile", "Instagram", "Facebook"],
        "art": "b1",
        "hero": "speech",
        "hero_alt": "Illustration of a speech bubble for how to write a business description for small businesses in Houston and The Woodlands",
        "related": ["website-copy-that-sells", "brand-voice-sound-like-you", "google-business-profile-number-one-asset"],
        "sections": [
            (None, f"""<p>Picture two lawn care companies in Kingwood, both with good reviews. One describes itself as "a family-owned company committed to quality and customer satisfaction." The other says "Weekly mowing, edging and leaf cleanup in Kingwood, Humble and Atascocita. Same crew every visit. Text us your address for a price."</p>
<p>A homeowner reading both on their phone has no idea what the first company does, where it works or how to start. The second answered all three in three short lines. That gap is what this guide fixes.</p>
<p><b>The short answer:</b> a good business description says what you do, who it’s for, where you do it, why someone should pick you and what to do next, in that order, using the words customers use. Write one core sentence first, then stretch or trim it for each place it appears: Google, your About page, your social bios.</p>
<!--fig:ingredients-->
<p>Below are fill-in-the-blank templates for each place, with before-and-after rewrites. The examples are hypothetical Houston and The Woodlands businesses with invented names, so swap in your own details.</p>"""),

            ("What is a business description, and where does it show up?", f"""<p>A business description is the short text that tells strangers what your business is. You need one in more places than most owners realize: your Google Business Profile, the About page and homepage of your website, the gray text under your site in Google results, every social profile, directory listings like Yelp and Nextdoor, your chamber of commerce listing, and the paragraph you send when someone asks for "a blurb" for a sponsorship or a newsletter.</p>
<p>Each spot has different rules and a different reader. Someone on Google Maps is deciding whether to call. Someone on your About page is deciding whether to trust you. Someone scrolling Instagram is deciding whether to follow. Same business, different job each time.</p>
<p>That’s why we start with one core sentence and adapt it, rather than writing seven descriptions from scratch. If the core is right, the rest is editing.</p>"""),

            ("How long should a business description be?", f"""<p>It depends on where it goes. Here are the limits the platforms publish themselves, plus our working targets where they don’t:</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Where</th><th>Published limit</th><th>What we aim for</th><th>Key rule</th></tr></thead>
<tbody>
<tr><td>Google Business Profile</td><td>750 characters</td><td>400 to 700 characters</td><td>No links, no promotions or prices</td></tr>
<tr><td>Website About page</td><td>None</td><td>300 to 700 words</td><td>Real people, real proof</td></tr>
<tr><td>Meta description (search snippet)</td><td>None; Google truncates to fit the screen</td><td>About 150 characters</td><td>Match the page, include the town</td></tr>
<tr><td>X bio</td><td>160 characters</td><td>Under 160</td><td>Say what you do before anything clever</td></tr>
<tr><td>Instagram, Facebook, TikTok, LinkedIn</td><td>Set in the app and changed often</td><td>Two short lines that make sense if cut off</td><td>Watch the counter in the edit screen</td></tr>
</tbody></table></div>
<p>Sources: {SRC['gbpdesc']} for the 750-character limit, {SRC['snippet']} for meta descriptions and {SRC['xbio']} for the X bio. Instagram, Facebook, TikTok and LinkedIn change their limits more often than they update their help pages, so the safe move is to write to the character counter in each app’s edit screen, and to make sure the first line works on its own, since that’s often all people see before tapping "more."</p>"""),

            ("Template 1: the core sentence", f"""<p>Everything else is built from this. Fill in the blanks:</p>
<p><b>[Business name] [does what] for [who] in [where]. [One reason to pick you]. [What to do next].</b></p>
<p><b>Before:</b> "Bayou City Pet Care is dedicated to providing exceptional care for your furry family members."</p>
<p><b>After:</b> "Bayou City Pet Care runs dog walking and in-home cat sitting for busy owners in the Heights and Montrose. The same sitter every visit, with photo updates. Book a meet-and-greet online."</p>
<p>Why the rewrite works: "dog walking and in-home cat sitting" are the words people search. "The Heights and Montrose" tells someone in Pearland not to bother, which saves you both time. "The same sitter every visit" is a specific promise, and a specific promise is more believable than "exceptional care." And the last sentence tells the reader what to do.</p>
<!--fig:rewrite-->
<p>Two tests before you move on. Could a competitor paste your sentence onto their site without changing a word? If so, it’s too generic. And would a customer use these words out loud? Nobody has ever said "I need a solutions-driven landscaping partner."</p>"""),

            ("Template 2: Google Business Profile description", f"""<p>This is the description most people will actually read, because it sits on your Google listing in Search and Maps. Google sets a few firm rules. The description can’t exceed 750 characters, per {SRC['gbpdesc']}. It can’t include links of any kind, and it can’t focus on special promotions, prices or sales, per {SRC['gbprules']}. Google says to use it for your products and services, plus your mission and history.</p>
<!--fig:gbprules-->
<p>To edit it, open your Business Profile, click Edit profile, then Edit next to Description, and save. Changes usually show within about 10 minutes but can take up to 30 days, per {SRC['gbpedit']}.</p>
<p><b>Template:</b></p>
<p>[Business name] provides [main services, in customer words] for [type of customer] in [main city] and nearby [areas]. [What makes you different: experience, a guarantee, a specialty, licensing]. [How a typical job or visit works]. [History in one sentence: founded when, by whom]. [Hours or response time, if it’s a selling point]. [What to do next: call, book, visit].</p>
<p><b>Before (79 characters):</b> "Best HVAC company in Spring! 20% off tune-ups this month! Visit www.example.com"</p>
<p>That breaks three rules at once (the claim, the promotion and the link) and says almost nothing.</p>
<p><b>After (529 characters):</b> "Cypress Creek Comfort repairs and replaces air conditioners, heat pumps and furnaces for homeowners in Spring, Klein, The Woodlands and Tomball. Our technicians are licensed in Texas and carry common parts on every truck, so most repairs are finished on the first visit. We also handle new system installs, duct repair and twice-a-year maintenance plans. The company was started in 2009 by a Spring native who still answers the phone most mornings. Call for same-day service Monday through Saturday, including summer emergencies."</p>
<p>The business is made up, so swap in your own facts. Notice where the words come from: the services people search, the towns they live in, and one specific reason to choose this company. Keep anything you can’t prove out of it. If you aren’t licensed in a way that matters, don’t imply it. For the rest of the profile, see why the {L('/blog/google-business-profile-number-one-asset/', 'Business Profile is a local business’s most important asset')}.</p>"""),

            ("Template 3: website About page", f"""<p>The About page is where people go to decide if you’re real. On the small business sites we review, it’s often among the most-visited pages and the least edited. It has room to breathe, so use it, but keep the same order: what, who, where, why, next.</p>
<p><b>Template:</b></p>
<ol>
<li><b>Opening line:</b> [We] [do what] for [who] in [where].</li>
<li><b>The origin:</b> [Founder] started [business] in [year] because [the real reason, in one or two sentences].</li>
<li><b>How you work:</b> [Two or three specifics about your process, people or standards that a customer would notice.]</li>
<li><b>Proof:</b> [Licenses, years, number of jobs, a short real review, certifications, associations.]</li>
<li><b>The people:</b> [Names, photos and one human line about each key person.]</li>
<li><b>Next step:</b> [Call, book, visit, with the button right there.]</li>
</ol>
<p><b>Before:</b> "Founded on the principles of integrity and excellence, Lakeside Bookkeeping has grown into a trusted provider of financial solutions. Our team of dedicated professionals is passionate about helping businesses succeed."</p>
<p><b>After:</b> "Lakeside Bookkeeping does monthly bookkeeping, payroll and sales tax filing for small businesses in The Woodlands, Conroe and Montgomery. Maria Torres started the firm in 2015 after ten years in a Houston accounting office, where she watched small clients get passed to whoever was newest. Here, you get the same bookkeeper every month, your books are closed by the 15th, and you can reach us by phone, not a ticket system. We use QuickBooks Online and Xero. Want to see if we’re a fit? Book a 20-minute call."</p>
<p>Again, the business is hypothetical, but the shape isn’t. The rewrite names services, places and a person. It gives a reason the business exists. And it makes promises a reader can hold the firm to.</p>
<p>For the voice side of this, read our guide on {L('/blog/brand-voice-sound-like-you/', 'finding a brand voice that sounds like you')}. For the rest of your site’s copy, {L('/blog/website-copy-that-sells/', 'website copy that sells')} goes page by page.</p>"""),

            ("Template 4: the description Google shows under your site", f"""<p>The meta description is the gray text under your page title in Google results. It’s written in your site’s code or your builder’s SEO settings, usually under something like "Page settings" then "SEO." Google says there’s no limit on how long it can be, but the snippet gets cut to fit the device, per {SRC['snippet']}. We aim for about 150 characters so the important part survives on a phone.</p>
<p><b>Template:</b> [Service] in [town] [and nearby areas]. [One specific reason]. [Next step].</p>
<p><b>Before:</b> "Welcome to our website. We offer a variety of services to meet your needs."</p>
<p><b>After (126 characters):</b> "Teeth whitening and Invisalign in Sugar Land and Missouri City. Evening and Saturday appointments. Book online in two minutes."</p>
<p>Write one for each important page, not one for the whole site. Google may still write its own snippet from your page if it thinks that fits the search better. A clear description on a clear page makes that less likely.</p>"""),

            ("Template 5: social media bios", f"""<p>Bios are short, and they get cut short. The trick is to put the useful part first, since people often see one line before they tap "more." X caps bios at 160 characters, per {SRC['xbio']}; on Instagram, Facebook, TikTok and LinkedIn, watch the counter in the edit screen.</p>
<p><b>Template (two-line version):</b></p>
<p>Line 1: [What you do] in [where].<br>Line 2: [One specific proof or promise]. [Next step + link].</p>
<p><b>Before:</b> "✨ Living our best lives ✨ Good vibes only 🌴 DM for info"</p>
<p><b>After:</b> "Brunch and bottomless mimosas in Old Town Spring. Patio is dog-friendly. Book a table ↓"</p>
<p>A few platform notes:</p>
<ul>
<li><b>Instagram:</b> in our experience the name field matters for in-app search, so add your main service or town after the name if it fits: "Rosa’s Tacos | Tomball."</li>
<li><b>TikTok:</b> lead with what you do, since many people meet you through a video first and tap the profile second.</li>
<li><b>Facebook:</b> fill in the Page’s intro, category, service area and hours. Those fields answer the basic questions before anyone reads your posts.</li>
<li><b>LinkedIn:</b> your company page has a short tagline and a longer overview. The tagline is the core sentence. The overview can borrow from your About page.</li>
<li><b>X:</b> under 160 characters, so the core sentence minus the history.</li>
</ul>
<!--fig:bios-->
<p>Keep the same core message on every platform. A customer who finds you on TikTok and then Google should feel like they found the same business.</p>"""),

            ("Template 6: directories, sponsorships and \"send us a blurb\"", f"""<p>Yelp, Nextdoor, Angi, your chamber listing, the program for the school fundraiser: they all want a paragraph, and most owners write a fresh one each time in five minutes. Write it once, keep it in a shared doc, and paste.</p>
<p><b>Template (about 75 words):</b> [Business name] [does what] for [who] across [area]. [Founded/owned by whom, since when]. [One or two specifics]. [Proof: years, jobs, licenses, ratings]. [Contact line: phone and web address].</p>
<p><b>Example:</b> "North Shore Fence &amp; Gate builds wood and iron fences, gates and pergolas for homes in Kingwood, Atascocita and Humble. Owned by the Delgado family since 2004. Every job gets a written timeline and a cleanup crew on the last day. Licensed and insured, with hundreds of fences built north of Beltway 8. Call [your phone] or visit [your website]."</p>
<p>Then keep the details consistent. The name, address and phone number in your blurb should match your Google profile and website exactly. If you’re weighing whether paid directory placements are worth it, our takes on {L('/blog/is-yelp-advertising-worth-it-small-business/', 'Yelp advertising')} and {L('/blog/is-nextdoor-advertising-worth-it/', 'Nextdoor advertising')} cover the numbers.</p>"""),

            ("How do you make a business description stand out?", f"""<p>Mostly by deleting things. Here are the swaps we make most often when we edit descriptions:</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Instead of</th><th>Write</th></tr></thead>
<tbody>
<tr><td>"Quality service"</td><td>What quality means for you: "same crew every visit," "two-year warranty on labor"</td></tr>
<tr><td>"Serving the Greater Houston area"</td><td>The towns you actually go to: "Cypress, Katy and Fulshear"</td></tr>
<tr><td>"Solutions"</td><td>The actual service: "drain cleaning," "payroll," "lash extensions"</td></tr>
<tr><td>"Years of experience"</td><td>The number: "since 2011," "over 4,000 roofs"</td></tr>
<tr><td>"Customer satisfaction is our priority"</td><td>A short real review, with permission</td></tr>
<tr><td>"Contact us today"</td><td>What happens next: "Text a photo for a price within the hour"</td></tr>
</tbody></table></div>
<p>A good test: underline every phrase a competitor could also say. Then replace as many as you can with facts only you could say. The result will sound less polished and more believable, which is the trade you want.</p>
<!--fig:checks-->
<p>Finally, put the real search words in naturally. If customers search "foundation repair" and your description only says "structural solutions," Google and customers both have to guess. Our {L('/blog/what-is-a-brand-really/', 'guide to what a brand really is')} goes deeper on what makes a business recognizable beyond its description, and our {L('/services/creative-branding/', 'branding and creative team')} handles the bigger rewrites.</p>"""),

            ("A 30-minute rewrite, start to finish", f"""<p>If you only have half an hour, do this, in this order.</p>
<!--fig:process-->
<p>When you’re done, read the Google version on your phone as if you were a stranger in The Woodlands looking for your kind of business. If you’d call, you’re finished.</p>
<!--fig:where-->
<p>If you’d like a senior strategist to rewrite your descriptions as part of a bigger plan for your business, <a href="/contact/">get in touch</a> and tell us what you’re working toward.</p>"""),
        ],
        "faq": [
            ("What should be included in a business description?",
             "Include what you do in the words customers use, who it’s for, where you work, one specific reason to choose you, and what to do next. Add your founding story and proof such as licenses or years in business when there’s room, like on a Google Business Profile or About page. Leave out vague claims like quality and excellence, and anything you can’t back up."),
            ("Can I put keywords in my Google Business Profile description?",
             "You can, and you should use the words customers search for, like your actual services and towns. Google’s guidelines prohibit low-quality or irrelevant content, so write naturally rather than repeating keywords. The description also cannot include links or focus on promotions and prices. A clear description helps customers decide, even if, in our experience, it moves rankings less than categories, reviews and distance."),
            ("How do I write a short business description for a social media bio?",
             "Start with what you do and where, in the first line, because that may be all people see. Add one specific proof or promise and a next step on the second line, with a link if the platform allows it. X caps bios at 160 characters, and other apps show a counter while you type. Keep the core message the same across every platform."),
            ("What is the difference between a business description and a mission statement?",
             "A business description tells strangers what you do, for whom and where, so they can decide whether to contact you. A mission statement explains why the business exists and what it values, mostly for the team and long-term partners. A description can borrow one line from the mission, but customers on Google or Instagram need the practical facts first."),
            ("How often should I update my business description?",
             "Review it at least once a year and any time something real changes: a new service, a new town, a new location, new hours or a new license. Update every platform on the same day so the details match. Google Business Profile edits usually appear within about 10 minutes but can take up to 30 days, so plan changes ahead of busy seasons."),
        ],
        "figures": {
            "ingredients": {
                "type": "funnel",
                "title": "The five parts, in reading order",
                "stages": [["What you do", "In customer words"], ["Who it’s for", "Homeowners, owners..."], ["Where", "Real town names"], ["Why you", "One specific proof"], ["What next", "Call, book, visit"]],
                "alt": "Five parts of a business description in order, for small businesses in Houston and The Woodlands",
                "caption": "Readers drop off as they go, so the order matters.",
            },
            "rewrite": {
                "type": "compare",
                "title": "Same business, two descriptions",
                "left": {"title": "Generic", "items": ["Dedicated to exceptional care", "Your furry family members", "No location", "Nothing to hold them to", "No next step"]},
                "right": {"title": "Specific", "items": ["Dog walking and cat sitting", "Busy owners", "The Heights and Montrose", "Same sitter, photo updates", "Book a meet-and-greet"]},
                "alt": "Before and after business description rewrite for a hypothetical Houston pet care business",
                "caption": "Every line on the right is something a customer could check.",
            },
            "gbprules": {
                "type": "stats",
                "title": "Google Business Profile description rules",
                "stats": [["750", "Maximum characters"], ["0", "Links allowed, of any kind"], ["10 min", "Typical time for edits to appear"], ["30 days", "Longest an edit can take"]],
                "note": "Source: Google Business Profile Help",
                "alt": "Google Business Profile description rules for Houston and The Woodlands businesses: 750 characters, no links, edit timing",
                "caption": "Promotions and prices are also off limits in the description.",
            },
            "bios": {
                "type": "bars",
                "title": "How much room each description gets",
                "sub": "Characters, published limit or our working target",
                "items": [["Google Business Profile (limit)", 750, "750"], ["Our Business Profile target", 600, "400-700"], ["X bio (limit)", 160, "160"], ["Meta description (our target)", 150, "~150"], ["First line of a social bio", 60, "~60"]],
                "highlight": [0],
                "note": "Limits from Google and X help pages; targets are ours",
                "alt": "Bar chart of business description lengths for Google Business Profile, X bios and meta descriptions for Houston and The Woodlands businesses",
                "caption": "Write the long version once, then trim it down.",
            },
            "process": {
                "type": "steps",
                "title": "The 30-minute description rewrite",
                "sub": "One core sentence, then adapt it",
                "steps": [["List the facts", "Services, towns, founding year, licenses, one great review."], ["Write the core", "What, who, where, why, next. One or two sentences."], ["Google version", "Stretch to 400-700 characters. No links or offers."], ["Bio versions", "Trim to two lines. Useful part first."], ["Paste and match", "Update every platform the same day."]],
                "alt": "Five-step process for writing a business description for small businesses in Houston and The Woodlands",
                "caption": "Start with facts. Adjectives come last, if at all.",
            },
            "where": {
                "type": "map",
                "title": "Name the towns you actually serve",
                "sub": "Hypothetical fence company in Kingwood: three towns beat 'Greater Houston'",
                "highlight": ["Kingwood", "Atascocita", "Humble"],
                "note": "Illustrative example",
                "alt": "Map of Kingwood, Atascocita and Humble for writing a local business description in the Houston area",
                "caption": "Specific towns tell searchers, and Google, exactly where you work.",
            },
            "checks": {
                "type": "checklist",
                "title": "Before you hit save",
                "sub": "Run every description through these",
                "items": ["Says what you do in customer words", "Names real towns or neighborhoods", "Has one fact a competitor can’t copy", "Ends with a clear next step", "No links or offers in the Google version", "Same name, address and phone everywhere", "Sounds right read out loud"],
                "alt": "Checklist for reviewing a business description before publishing, for Houston and The Woodlands small businesses",
                "caption": "If it passes all seven, publish it.",
            },
        },
    },
]
