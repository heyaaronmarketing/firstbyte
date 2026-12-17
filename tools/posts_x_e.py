"""Batch 24 (module x_e): a hands-on keyword research walkthrough for small businesses (free Google tools, a made-up
foundation repair company in Spring, intent buckets and a finished sample list) and a comparison and setup guide to
CRMs for small service businesses (categories, official prices, a lead pipeline, connecting forms and calls, what to
track).

Research, keyword post: Google Search Help on how autocomplete predictions work (reflect real searches; language,
location, trending interest and past searches; personalized when signed in); Google Ads Help on using Keyword Planner
(in the Tools menu; billing information required for basic features; Discover new keywords vs. Get search volume and
forecasts) and on Keyword Planner forecasts and historical metrics (average monthly searches over 12 months by
default; competition = number of advertisers relative to all keywords; top-of-page bid low range ~20th percentile,
high range ~80th percentile; bid ranges cover the last 30 days); Search Engine Land (Aug. 2016) on Google limiting
Keyword Planner data to ranges (0, 1-100, 100-1K, 1K-10K...) for lower-spending accounts; Search Console Help on the
Performance report (clicks, impressions, CTR, average position; queries dimension) and on Search Console data
(privacy filtering, data usually available in 2-3 days); Google Business Profile Help on performance (Searches = the
search terms people used; updated at the start of each month, up to 5 days; verified profiles only; Performance menu
path); Google Ads Help on keyword match types (broad, "phrase", [exact]); Click2Houston (Sept. 18, 2026) on Houston
clay soil, drought and foundation watering (repairs $3,000 to 20-plus thousand, up to $40,000-$50,000 in severe
cases). The foundation repair company, its search terms and all volumes are hypothetical and labeled as such.

Research, CRM post: official pricing pages checked Dec. 17, 2026: HubSpot (Free for up to 2 users; Starter normally
$20/seat/month with new-customer promos of $7 annual upfront or $10 month-to-month); Jobber (Core $29/mo annual or
$49 monthly, Connect $99/$139, Grow $149/$199, 1 user included, extra users $29/mo; automated quote and invoice
follow-ups start at Connect); Housecall Pro (Basic $59/$79 with 1 user, Essentials $149/$189 with 5 users, Max
$299/$329 with 8 users); Pipedrive (Lite $14, Growth $39, Premium $59, Ultimate $79 per seat/month billed annually);
Zoho CRM (free forever for 3 users; paid edition prices did not render, so they are left out); ServiceTitan (no
public prices, per-technician quotes from sales); HighLevel (Starter $97/month). HubSpot Knowledge Base on collecting
non-HubSpot forms (tracking code required, hidden fields not collected, no iframes). Google Ads Help on enhanced
conversions for leads (upgraded offline conversion import using hashed user-provided data; supported in Data Manager,
Google Ads API and Zapier; uploads move to the Data Manager API starting June 15, 2026). Texas Tribune on Hurricane
Beryl (about 2.26 million CenterPoint outages at peak). Pipeline counts, setup timing and Monday numbers are
illustrative or labeled as our experience.
"""

A = lambda url, name: f'<a href="{url}" target="_blank" rel="noopener">{name}</a>'  # noqa: E731

SRC = {
    # keyword research post
    "autoc": A("https://support.google.com/websearch/answer/7368877?hl=en", "Google’s autocomplete help page"),
    "kp": A("https://support.google.com/google-ads/answer/7337243?hl=en", "Google Ads Help"),
    "kpmetrics": A("https://support.google.com/google-ads/answer/3022575?hl=en", "Google’s Keyword Planner metrics page"),
    "kpranges": A("https://searchengineland.com/google-officially-throttling-keyword-planner-data-low-spending-adwords-accounts-255795", "Search Engine Land"),
    "gscperf": A("https://support.google.com/webmasters/answer/7576553?hl=en", "Search Console Help"),
    "gscdata": A("https://support.google.com/webmasters/answer/96568?hl=en", "Google’s notes on Search Console data"),
    "gbpperf": A("https://support.google.com/business/answer/9918094?hl=en", "Google Business Profile Help"),
    "match": A("https://support.google.com/google-ads/answer/7478529?hl=en", "Google’s match type guide"),
    "clay": A("https://www.click2houston.com/news/local/2026/09/18/should-you-water-your-foundation-houston-experts-explain-why-it-may-save-you-thousands/", "Click2Houston"),
    # CRM post
    "hubspot": A("https://www.hubspot.com/pricing/crm", "HubSpot’s pricing page"),
    "jobber": A("https://www.getjobber.com/pricing/", "Jobber’s pricing page"),
    "hcp": A("https://www.housecallpro.com/pricing/", "Housecall Pro’s pricing page"),
    "pipedrive": A("https://www.pipedrive.com/en/pricing", "Pipedrive’s pricing page"),
    "zoho": A("https://www.zoho.com/crm/zohocrm-pricing.html", "Zoho’s pricing page"),
    "st": A("https://www.servicetitan.com/pricing", "ServiceTitan’s pricing page"),
    "ghl": A("https://www.gohighlevel.com/pricing", "HighLevel’s pricing page"),
    "hsforms": A("https://knowledge.hubspot.com/forms/use-non-hubspot-forms", "HubSpot’s help article on outside forms"),
    "ecl": A("https://support.google.com/google-ads/answer/15713840?hl=en", "Google Ads Help"),
    "beryl": A("https://www.texastribune.org/2024/07/08/hurricane-beryl-texas-damage-updates-rain/", "the Texas Tribune"),
}

L = lambda href, text: f'<a href="{href}">{text}</a>'  # noqa: E731

POSTS = [
    # ------------------------------------------------------------------ post 1: keyword research walkthrough
    {
        "slug": "keyword-research-for-small-business",
        "title": "Keyword Research for Small Businesses: How to Find What Customers Search",
        "seo_title": "Keyword Research for Small Business: A Free Walkthrough",
        "desc": "A hands-on keyword research walkthrough for small businesses using free Google tools, with intent buckets and a finished sample list for a Houston company.",
        "category": "SEO & AI search",
        "icons": ["Google", "Search Console", "Google Business Profile"],
        "art": "b2",
        "hero": "search",
        "hero_alt": "Illustration of a search bar for keyword research for small businesses in Houston and The Woodlands",
        "related": ["plumbing-seo-keywords-houston", "negative-keywords-list-houston-service-businesses", "what-is-seo-small-business"],
        "sections": [
            (None, f"""<p>Say you own a foundation repair company in Spring. We’ll call it Cypress Creek Foundation Co. It’s made up, and so is every number attached to it below. You have a five-page website, a Google Business Profile with 40-some reviews, and a vague sense that people “search for foundation repair.” That’s where most keyword lists start, and it’s why most of them are thin.</p>
<p><b>The short answer:</b> keyword research for a small business means collecting the exact phrases your customers type, from free sources like Google autocomplete, People also ask, Keyword Planner, Search Console and your Business Profile’s search terms, then sorting them by intent and assigning each one to a page, an ad group or a negative list.</p>
<p>That last part is the one people skip. A list that doesn’t say where each phrase goes is a list nobody uses.</p>
<p>So we’re going to build one from nothing, for the made-up Spring company, in the order we’d actually work. Six free sources, about three hours, and a finished table at the end you can copy for your own business in Houston, The Woodlands or anywhere else.</p>
<!--fig:workflow-->"""),

            ("Step 1: Write the seed list before you open any tool", f"""<p>Tools only expand what you feed them. Feed them “foundation repair” and you’ll get a thousand variations of “foundation repair.” So spend fifteen minutes with a notepad first, and write down three kinds of words.</p>
<p><b>What you sell, in the customer’s words.</b> Owners say “slab stabilization” and “pressed concrete piling.” Homeowners say “my house is sinking.” Write both, but notice which one sounds like a person with a problem. For our Spring company: foundation repair, slab foundation repair, pier and beam leveling, foundation inspection, house leveling, drainage, root barrier.</p>
<p><b>What the customer notices before they know what they need.</b> This is the column most lists are missing. Nobody wakes up wanting a root barrier. They wake up to a door that won’t latch. Seeds: cracks in drywall, doors sticking, gap between baseboard and floor, cracked brick, uneven floors.</p>
<p><b>Where the customer is.</b> The towns you actually serve, not the ones you’d drive to for a big enough job. Our company covers Spring, The Woodlands, Klein, Tomball, Cypress, Kingwood and Conroe. Write those down too.</p>
<!--fig:area-->
<p>Ask whoever answers your phone what callers say in the first ten seconds. That one conversation often beats an hour of tools, because it gives you the words that come before the search.</p>"""),

            ("Step 2: Mine Google autocomplete, letter by letter", f"""<p>Open a private browser window, go to Google and type a seed slowly. Don’t press enter. The suggestions that drop down are the cheapest keyword data on earth.</p>
<p>According to {SRC['autoc']}, autocomplete predictions reflect real searches that have been done on Google, and they take into account the language of the query, the location it comes from, trending interest and your own past searches. That’s why we use a private window: it trims the personal part. The location part is a feature, though. Searching from Spring means you’ll see what people around Spring type.</p>
<p>The trick is to add one letter at a time after the seed. “foundation repair a” suggests things like “foundation repair after drought.” Work through the alphabet, then try question starters in front of the seed: how, why, cost, is, can, should. For our company that turns up phrases like:</p>
<ul>
<li>foundation repair spring tx</li>
<li>foundation repair cost slab</li>
<li>doors sticking foundation problem</li>
<li>should i water my foundation</li>
<li>pier and beam foundation repair near me</li>
</ul>
<p>Write every one that a real customer could type, even the odd ones. Don’t judge yet. Twenty minutes in, you’ll have fifty or sixty phrases, and you haven’t opened a single tool that needs a login.</p>"""),

            ("Step 3: Click through People also ask for the questions", f"""<p>Now press enter on a few of those searches and scroll to the box labeled People also ask. Each question you click opens an answer and adds two or three new questions to the bottom of the box. Keep clicking. After a dozen clicks it starts to wander off topic, which is your sign to stop.</p>
<p>These questions are gold for two reasons. They tell you what a page has to answer before someone trusts it, and they’re phrased the way people ask AI assistants too. Our post on {L('/blog/show-up-in-chatgpt-ai-search-aeo/', 'showing up in ChatGPT and AI search')} gets into why plain question-and-answer pages tend to get quoted.</p>
<p>For foundation repair in Houston, the box turns up questions like these:</p>
<ul>
<li>How much does foundation repair cost in Houston?</li>
<li>How do I know if my foundation is failing?</li>
<li>Is a crack in my slab normal?</li>
<li>Does homeowners insurance cover foundation repair?</li>
<li>Is pier and beam better than slab in Texas?</li>
</ul>
<p>Copy them word for word into a separate column labeled “questions.” They’ll become FAQ sections, blog posts and sometimes whole pages. Don’t paraphrase them. The phrasing is the data.</p>"""),

            ("How do you use Google Keyword Planner for free?", f"""<p>Keyword Planner lives inside Google Ads. You’ll find it under Tools, then Planning, then Keyword Planner. Google’s own {SRC['kp']} says you need to finish account setup, including billing information, before you can use the basic features, but you don’t have to keep a campaign running. If the setup flow pushes you into building a campaign, build it, then pause it before it spends a cent.</p>
<p>There are two doors. <b>Discover new keywords</b> takes words or a website and returns ideas. <b>Get search volume and forecasts</b> takes a list you already have and estimates how often each phrase is searched. Use the first one with your seeds. Use the second one with the autocomplete phrases from Step 2.</p>
<p>Before you read a single number, change the location from the United States to the area you serve. You can pick Houston, a county like Montgomery or Harris, or individual cities. National numbers are useless to a company that won’t drive past Conroe.</p>
<p>Then read the columns with the right expectations:</p>
<ul>
<li><b>Avg. monthly searches</b> is an average over 12 months by default, per {SRC['kpmetrics']}. If the account doesn’t spend much, you’ll likely see ranges like 100-1K or 1K-10K instead of exact numbers. Google confirmed that limit for lower-spending accounts back in 2016, according to {SRC['kpranges']}. Ranges are fine for this job. You’re sorting, not forecasting.</li>
<li><b>Competition</b> measures how many advertisers showed on a keyword compared with all keywords. It has nothing to do with how hard it is to rank organically. People confuse the two constantly.</li>
<li><b>Top of page bid</b> comes as a low range (roughly the 20th percentile of what advertisers paid) and a high range (roughly the 80th). It’s the best free clue to what a click is worth to the businesses already bidding.</li>
</ul>
<!--fig:volumes-->
<p>A high top-of-page bid on a term with modest volume usually means it brings in paying jobs. Advertisers don’t keep paying $40 a click for fun. If you want a sense of what clicks cost across Houston trades, our {L('/blog/google-ads-cost-per-click-houston-benchmarks/', 'Houston cost-per-click benchmarks')} are a useful check.</p>"""),

            ("Step 5: Search Console shows what you already rank for", f"""<p>If your site has been live for a few months and you’ve verified it in Google Search Console, it already holds the most honest keyword data you’ll get: real searches that showed your site, with real clicks.</p>
<p>Go to Performance, then Search results, and open the Queries tab under the chart. {SRC['gscperf']} describes the four numbers you’ll see: clicks, impressions, click-through rate and average position. Set the date range to the last 12 months so seasonal terms show up.</p>
<p>Then look for three things:</p>
<ul>
<li><b>Queries with an average position between about 8 and 20.</b> Google already thinks you’re relevant. A better page, a clearer title or a few more paragraphs can move these onto page one. They’re the cheapest wins on the whole list.</li>
<li><b>Queries you didn’t expect.</b> Picture our Spring company finding “foundation inspection before buying a house” with a few hundred impressions and almost no clicks. That’s a service it offers and never wrote a page for.</li>
<li><b>Place names.</b> Add a filter for queries containing a town, like “woodlands” or “tomball,” and see which suburbs Google already pairs you with.</li>
</ul>
<p>One caution. {SRC['gscdata']} says the report doesn’t show all data, to protect user privacy, so rare long phrases often never appear. Treat Search Console as the floor of what people search, not the ceiling.</p>"""),

            ("Step 6: Your Business Profile’s search terms are the local layer", f"""<p>For a local business, a lot of the searches that matter never touch your website. They happen in Google Maps and the local results. Your Business Profile records some of them.</p>
<p>Search for your business name on Google while signed in to the account that manages the profile, click <b>Performance</b>, pick a time period and click Apply. Scroll down to Searches. {SRC['gbpperf']} describes it as the search terms people used to find your business, updated at the start of each month and sometimes taking up to five days to appear. Performance data only exists for verified profiles.</p>
<p>The list is usually short and blunt, and that’s the value. You’ll see your brand name, your category (“foundation repair”), “near me” variants, and once in a while something that surprises you, like “foundation repair financing.” If a phrase keeps showing up there, it deserves a line on your profile and a section on your site.</p>
<p>Google notes you can’t directly manage these queries. What you can manage is the category, services list, description and the reviews that mention specific work. Our {L('/blog/local-seo-checklist-the-woodlands/', 'local SEO checklist for The Woodlands')} covers those settings.</p>"""),

            ("How do you sort keywords by search intent?", f"""<p>By now our made-up company has around 150 phrases. Volume isn’t the first sort. Intent is. Ask one question of each phrase: what would this person do in the next ten minutes if they found the perfect page?</p>
<!--fig:buckets-->
<p>We use five buckets for service businesses:</p>
<ul>
<li><b>Hire now.</b> “foundation repair spring tx,” “pier and beam leveling near me.” They want a company. These belong on service pages, location pages, your Business Profile and in Google Ads.</li>
<li><b>Cost and method research.</b> “slab foundation repair cost,” “pressed pilings vs. bell bottom piers.” They’ll hire within weeks, after they understand the price. These want a cost guide or a detailed service page.</li>
<li><b>Symptom.</b> “cracks in drywall above doors,” “doors sticking.” They don’t know they need you yet. These are blog posts, and they’re where most of the search volume sits.</li>
<li><b>Brand and trust.</b> Your name plus reviews, warranty, or “vs.” a competitor. Your profile, review pages and an honest warranty section handle these.</li>
<li><b>Junk.</b> “foundation repair jobs,” “diy foundation repair,” “foundation makeup.” Not your customers. They go on your negative keyword list, which our {L('/blog/negative-keywords-list-houston-service-businesses/', 'Houston negative keyword guide')} builds out trade by trade.</li>
</ul>
<p>When a phrase could go two ways, Google the phrase and look at what ranks. If the first screen is a map with three businesses, Google has decided it’s a hire-now search, and your Business Profile is how you compete. If it’s articles and videos, it wants an explanation.</p>
<!--fig:keepcut-->"""),

            ("The finished keyword list for our made-up Spring company", f"""<p>Here’s a slice of the final list. The phrases are realistic; the volume ranges are invented to show the format, so run your own. The last column matters most.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Keyword</th><th>Found in</th><th>Intent</th><th>Searches/mo (illustrative)</th><th>Where it goes</th></tr></thead>
<tbody>
<tr><td>foundation repair near me</td><td>Keyword Planner</td><td>Hire now</td><td>1K-10K</td><td>Business Profile, homepage, Google Ads</td></tr>
<tr><td>foundation repair spring tx</td><td>Autocomplete</td><td>Hire now</td><td>100-1K</td><td>Spring location page</td></tr>
<tr><td>foundation repair the woodlands</td><td>Keyword Planner</td><td>Hire now</td><td>100-1K</td><td>The Woodlands location page</td></tr>
<tr><td>pier and beam foundation repair</td><td>Autocomplete</td><td>Hire now</td><td>100-1K</td><td>Pier and beam service page</td></tr>
<tr><td>foundation inspection before buying house</td><td>Search Console</td><td>Hire now</td><td>10-100</td><td>New inspection page</td></tr>
<tr><td>foundation repair financing</td><td>Business Profile</td><td>Hire now</td><td>10-100</td><td>Financing section, profile services</td></tr>
<tr><td>how much does foundation repair cost in houston</td><td>People also ask</td><td>Cost research</td><td>100-1K</td><td>Cost guide</td></tr>
<tr><td>pressed pilings vs bell bottom piers</td><td>Autocomplete</td><td>Method research</td><td>10-100</td><td>Section of the cost guide</td></tr>
<tr><td>cracks in drywall above doors</td><td>People also ask</td><td>Symptom</td><td>100-1K</td><td>Blog: signs of foundation trouble</td></tr>
<tr><td>should i water my foundation</td><td>Autocomplete</td><td>Symptom</td><td>100-1K</td><td>Blog: watering in a drought</td></tr>
<tr><td>foundation repair warranty transferable</td><td>People also ask</td><td>Trust</td><td>10-100</td><td>Warranty section, FAQ</td></tr>
<tr><td>reparación de cimientos</td><td>Keyword Planner</td><td>Hire now</td><td>10-100</td><td>Spanish service page</td></tr>
<tr><td>foundation repair jobs</td><td>Keyword Planner</td><td>Junk</td><td>n/a</td><td>Negative keyword list</td></tr>
</tbody></table></div>
<p>A few things to notice. The phrase with the biggest number goes to the Business Profile and ads, not a blog post, because Google answers it with a map. Two of the most valuable rows came from Search Console and the Business Profile, which no paid tool would have shown. And the Spanish row is there on purpose. A lot of Houston households speak Spanish at home, and our guide to {L('/blog/hispanic-marketing-houston-spanish-ads-seo/', 'Spanish-language ads and SEO in Houston')} explains why a translated page beats a translate button.</p>
<p>If you run ads, the hire-now rows become ad groups. Google’s {SRC['match']} explains the notation: a plain keyword is broad match, “quotes” is phrase match and [brackets] is exact. For a small budget we’d start with phrase and exact on the hire-now bucket only.</p>"""),

            ("Check the calendar, because Houston searches have seasons", f"""<p>Keyword Planner shows a 12-month trend for each phrase. Look at it. A lot of Houston searches swing with the weather, and the swing tells you when to publish and when to raise budgets.</p>
<p>Foundation repair is a clean example. Houston-area soil is mostly clay, which expands when wet and shrinks and cracks when dry, according to a September 2026 report from {SRC['clay']}. The same piece quotes a local foundation specialist putting most repairs at $3,000 to more than $20,000, with severe cases reaching $40,000 to $50,000. You’d expect symptom and watering searches to climb after a hot, dry stretch, and the monthly trend in Keyword Planner is where to confirm it for your own phrases. If it holds, that means the “should I water my foundation” post should be live by early summer, not written in September when everyone’s doors are already sticking.</p>
<p>Your trade has its own version. AC repair spikes with the first 95-degree week. Generator and roofing searches follow storms. Pool and patio searches climb in spring. Put the months next to the keywords on your list.</p>"""),

            ("What to do with the list on Monday", f"""<p>Sort the table by the “Where it goes” column. Now it’s a to-do list instead of a spreadsheet.</p>
<ol>
<li>Fix existing pages first. Any hire-now phrase that maps to a page you already have goes into that page’s title, heading and first paragraph, in plain language.</li>
<li>Build the missing hire-now pages next: the inspection page, the Tomball page, the financing section. Our post on {L('/blog/power-of-local-landing-pages/', 'local landing pages')} covers how to make town pages that aren’t copies of each other.</li>
<li>Write one cost or method guide, because those searchers are closest to calling after the hire-now group.</li>
<li>Schedule symptom posts by season, one or two a month. Our guide to {L('/blog/blogging-for-local-seo/', 'blogging for local SEO')} explains how they feed the service pages.</li>
<li>Hand the junk bucket to whoever runs your ads, and update it monthly from the search terms report.</li>
</ol>
<!--fig:docvsmap-->
<p>Want to see what the finished product looks like for one trade? Our {L('/blog/plumbing-seo-keywords-houston/', 'plumbing SEO keyword guide for Houston')} is a full worked example, with clusters and page assignments. And if you’re still deciding between organic and paid, {L('/blog/what-is-seo-small-business/', 'what SEO is and what it isn’t')} is the place to start.</p>
<p>Redo the whole exercise once a year, and check Search Console and your Business Profile every month. New phrases show up all the time, especially after you publish pages that answer them.</p>
<p>This is also where a lot of owners decide they’d rather spend the three hours running the business. Our {L('/services/search-marketing/', 'search marketing team')} builds these lists, maps them to pages and ads, and keeps them current. If you want a senior strategist to build the keyword plan for your business and show you which pages to write first, <a href="/contact/">get in touch</a>.</p>"""),
        ],
        "faq": [
            ("How many keywords should a small business target?",
             "Fewer than most people expect. A local service business usually needs one strong page per core service and per main town, plus a handful of cost and question pages. That often adds up to 20 to 60 phrases worth actively targeting, grouped into perhaps 10 to 20 pages. The longer list is still useful as a source of FAQ questions, blog topics and negative keywords."),
            ("Is Google Keyword Planner accurate for small towns?",
             "It is rough at small scale. Volumes are 12-month averages, lower-spending accounts often see wide ranges instead of exact numbers, and many long local phrases show zero even though people search them. Use Keyword Planner to compare phrases against each other and to read top-of-page bids, then confirm with Search Console and your Business Profile search terms, which reflect real searches."),
            ("Can I do keyword research without a Google Ads account?",
             "Yes. Google autocomplete, the People also ask box, Google Search Console and the search terms in your Business Profile performance report are all free and need no ad account. Keyword Planner does require a Google Ads account with billing information entered, though you can pause any campaign so nothing is spent. Plenty of useful lists are built from the free sources alone."),
            ("What is a long-tail keyword for a local business?",
             "It is a longer, more specific phrase that fewer people search but that signals clear intent, such as pier and beam foundation repair in Tomball instead of foundation repair. Each long-tail phrase has small volume, but together they often bring more leads than the broad term, and they are usually far easier to rank for on a focused service or location page."),
            ("How often should I update my keyword research?",
             "Do a full rebuild about once a year and a quick check every month. The monthly check means opening Search Console for new queries with impressions, reading your Business Profile search terms, and reviewing the Google Ads search terms report for new negatives. Seasonal businesses should also look again a couple of months before their busy season starts."),
        ],
        "figures": {
            "workflow": {
                "type": "steps",
                "title": "Six free sources, in the order we use them",
                "sub": "About three hours for one small business",
                "steps": [["Seed list", "15 minutes with a notepad and whoever answers your phone."], ["Autocomplete", "Type each seed slowly; add letters and question words."], ["People also ask", "Click questions until they drift off topic."], ["Keyword Planner", "Set the location to your service area, then read ranges and bids."], ["Search Console", "Queries at positions 8-20 and the ones you never planned."], ["Business Profile", "Monthly search terms from Maps and local results."]],
                "alt": "Six-step keyword research workflow for a small business in Houston and The Woodlands using free Google tools",
                "caption": "The two last steps only work if your site and profile are verified. Do that first if they aren’t.",
            },
            "area": {
                "type": "map",
                "title": "The service area sets the location filter",
                "sub": "Our hypothetical foundation repair company, based in Spring",
                "highlight": ["Spring", "The Woodlands", "Tomball", "Cypress", "Kingwood", "Conroe"],
                "note": "Illustrative example",
                "alt": "Map of a hypothetical Spring foundation repair company's service area for keyword research across The Woodlands, Tomball, Cypress, Kingwood and Conroe near Houston",
                "caption": "Every town on this map becomes a modifier to test, and a possible location page.",
            },
            "volumes": {
                "type": "bars",
                "title": "What Keyword Planner might show for the seeds",
                "sub": "Average monthly searches as ranges, Houston-area location filter",
                "items": [["foundation repair near me", 5000, "1K-10K"], ["foundation repair cost", 600, "100-1K"], ["foundation repair the woodlands", 400, "100-1K"], ["pier and beam leveling", 300, "100-1K"], ["foundation inspection", 90, "10-100"], ["root barrier installation", 40, "10-100"]],
                "highlight": [0],
                "note": "Illustrative example. Bar lengths are made-up midpoints to show the shape; real accounts may see different ranges.",
                "alt": "Bar chart of illustrative Keyword Planner search volume ranges for foundation repair keywords in Houston and The Woodlands",
                "caption": "Ranges are enough to sort phrases against each other. Don’t build a forecast on them.",
            },
            "buckets": {
                "type": "funnel",
                "title": "Five intent buckets, four worth keeping",
                "stages": [["Symptom: cracks, sticking", "Blog posts"], ["Research: cost, methods", "Cost guide"], ["Trust: reviews, warranty", "Profile + FAQ"], ["Hire now: repair near me", "Service pages + ads"]],
                "note": "The fifth bucket, junk, goes on the negative keyword list.",
                "alt": "Funnel of keyword intent buckets for a small business in Houston and The Woodlands, from symptom searches to hire-now searches",
                "caption": "Volume shrinks as intent sharpens. The narrow end pays the bills; the wide end feeds it.",
            },
            "keepcut": {
                "type": "checklist",
                "title": "A phrase earns a spot on the list if...",
                "sub": "Run each keyword through these before it gets a row",
                "items": ["A real customer could type it, not just someone in the trade", "You offer the service and want the job", "It fits a town you actually drive to", "You can name the page or ad group it belongs to", "The results page matches the page you would build", "It isn't a job seeker, DIY or wrong-meaning search", "It shows up in at least one source besides your guess"],
                "alt": "Checklist for deciding which keywords a Houston or The Woodlands small business should keep on its keyword list",
                "caption": "The fifth item catches the most mistakes. Google the phrase before you write for it.",
            },
            "docvsmap": {
                "type": "compare",
                "title": "Two keyword lists, same research",
                "left": {"title": "List that sits in a doc", "items": ["Sorted by search volume", "One column of phrases", "No owner, no page named", "Junk terms mixed in", "Built once, never opened"]},
                "right": {"title": "List mapped to pages", "items": ["Sorted by intent first", "Source, intent and page columns", "Each row is a task", "Junk goes to negatives", "Checked monthly in Search Console"]},
                "alt": "Comparison of an unused keyword list and a keyword list mapped to pages for a small business in Houston and The Woodlands",
                "caption": "Same three hours of work. Only one of them changes the website.",
            },
        },
    },

    # ------------------------------------------------------------------ post 2: CRM comparison and setup
    {
        "slug": "crm-for-small-business",
        "title": "CRM for Small Business: What It Does and How to Pick One",
        "seo_title": "CRM for Small Business: What It Does and How to Pick One",
        "desc": "What a CRM does for a small service business, the three kinds to choose from with current prices, and how to connect web forms, calls and ads to one pipeline.",
        "category": "Strategy",
        "icons": ["HubSpot", "Google Ads", "Meta"],
        "art": "b6",
        "hero": "filter",
        "hero_alt": "Illustration of a lead pipeline filter for choosing a CRM for a small business in Houston and The Woodlands",
        "related": ["speed-to-lead-response-time-follow-up-crm", "track-form-submissions-phone-calls-ga4-google-ads", "call-tracking-which-ads-make-phone-ring"],
        "sections": [
            (None, f"""<p>Our verdict first: most service businesses in Houston and The Woodlands with fewer than ten people don’t need a classic sales CRM. They need field service software that has a CRM built into it, plus one afternoon spent wiring their website forms and phone calls into it. The sales CRMs are good. They’re built for a different job, and a lot of Houston owners pay for features they never open.</p>
<p><b>What a CRM is:</b> a customer relationship management system is one shared database of every lead and customer, with each conversation, quote and job attached and a clear stage for every open deal. For a small business, it replaces the inbox, the notebook and the spreadsheet so nobody has to remember who to call back.</p>
<p>This guide covers what a CRM actually does day to day, the features that matter, three kinds of software with prices pulled from their own pages in December 2026, and how to get leads from forms, calls and ads into one place without retyping anything.</p>"""),

            ("What does a CRM do for a small service business?", f"""<p>Strip away the feature lists and a CRM does four things.</p>
<p><b>It catches every lead in one place.</b> Picture a remodeler in Pearland on a Tuesday: a web form, phone call, Facebook lead form, Google Local Services lead, a text to the owner’s cell. In a CRM, each becomes a record with a name, a phone number, a source and a time stamp.</p>
<p><b>It shows where every deal stands.</b> That’s the pipeline: a short row of stages, from new lead to won or lost. You can see at a glance that six estimates are waiting on a quote and two quotes have gone a week without a reply.</p>
<!--fig:pipeline-->
<p><b>It tells someone what to do next.</b> A task to call back, an automatic text when an estimate is booked, a reminder when a quote goes quiet. This is where the money is, because most lost leads aren’t lost to a competitor. They’re lost to nobody following up. Our {L('/blog/speed-to-lead-response-time-follow-up-crm/', 'speed-to-lead guide')} covers the follow-up cadence in detail, so we won’t repeat it here.</p>
<p><b>It remembers the customer.</b> Past jobs, the gate code, the dog’s name, the system you installed in 2023. That history is what makes repeat work and referrals easy, and it’s the part that walks out the door when an office manager leaves and the leads lived in their personal email.</p>
<!--fig:before-->"""),

            ("The three kinds of CRM, with current prices", f"""<p>“CRM” covers several very different products. For a small service business, they fall into three groups. We checked every price below on the company’s own pricing page in mid-December 2026. Prices change, promotions come and go, so check again before you sign.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Option</th><th>Kind</th><th>Entry pricing (Dec. 2026)</th><th>Best fit</th></tr></thead>
<tbody>
<tr><td>Jobber</td><td>Field service</td><td>Core $29/mo billed annually or $49 monthly, 1 user; Connect $99 or $139; extra users $29/mo</td><td>Owner-operators and small crews</td></tr>
<tr><td>Housecall Pro</td><td>Field service</td><td>Basic $59/mo annually or $79 monthly, 1 user; Essentials $149 or $189, 5 users</td><td>Crews of two to eight</td></tr>
<tr><td>ServiceTitan</td><td>Field service</td><td>No public prices; quoted by sales, per technician</td><td>Larger HVAC, plumbing and electrical shops</td></tr>
<tr><td>HubSpot</td><td>Sales and marketing CRM</td><td>Free for up to 2 users; Starter normally $20 per seat/mo</td><td>Office-based firms with longer sales cycles</td></tr>
<tr><td>Pipedrive</td><td>Sales pipeline CRM</td><td>Lite $14, Growth $39 per seat/mo billed annually</td><td>Commercial bids, B2B services</td></tr>
<tr><td>Zoho CRM</td><td>Sales CRM</td><td>Free for up to 3 users</td><td>Tight budgets willing to configure</td></tr>
<tr><td>HighLevel</td><td>Marketing automation suite</td><td>Starter $97/mo</td><td>Businesses built on texting and funnels</td></tr>
</tbody></table></div>
<p>Sources: {SRC['jobber']}, {SRC['hcp']}, {SRC['st']}, {SRC['hubspot']}, {SRC['pipedrive']}, {SRC['zoho']} and {SRC['ghl']}. HubSpot was offering new customers Starter at $7 per seat a month paid annually upfront, or $10 month to month, when we checked. Zoho’s paid edition prices didn’t display for us, so we left them out.</p>
<p><b>Field service software</b> (Jobber, Housecall Pro, ServiceTitan) is built around the job: booking, dispatch, quotes, invoices, payments. The CRM part is the client list and the request pipeline. If you send a truck to the customer, start here. On Jobber, automated quote and invoice follow-ups start at the Connect plan, which matters more than the plan names suggest.</p>
<p><b>Sales CRMs</b> (HubSpot, Pipedrive, Zoho) are built around the deal: stages, emails, tasks, reports. They suit businesses where the sale takes weeks and several conversations, like a commercial landscaping bid, a custom pool, a law firm or a dental implant consult. They don’t schedule crews or send invoices on their own.</p>
<p><b>Marketing automation suites</b> like HighLevel bundle a CRM with texting, email, booking pages, funnels and review requests. They’re popular with agencies and very marketing-driven businesses. They can do a lot. They also take real setup time, and an unfinished one is worse than a spreadsheet.</p>"""),

            ("How much does a CRM cost for a small business?", f"""<p>Per-seat pricing makes small numbers grow. Below is the list price for a three-person team (owner, office manager, one estimator) on a mid-level plan from each option, billed annually where that’s offered.</p>
<!--fig:cost-->
<p>Software is the small part of the bill. The bigger cost is the time to set it up and the habit change, which in our experience is a week of focused work and a month of nagging. A free CRM that nobody opens costs more than a $150 one the whole team lives in.</p>
<p>A rough way to decide what’s worth paying: look at what one won job is worth to you and how many leads go cold each month. If a single saved job a quarter covers the bill, price isn’t the question. Our post on {L('/blog/understanding-cost-per-lead/', 'cost per lead')} walks through that math with your own numbers.</p>"""),

            ("Must-have features (and the ones you can skip)", f"""<p>Every demo will show you dashboards. Ignore them for now. These are the features that decide whether the system works for a small service business.</p>
<!--fig:musthaves-->
<p>The mobile app deserves its own sentence. Your estimators and techs are in trucks on I-45 and the Grand Parkway, not at desks. If updating a lead from a phone takes more than a few taps, it won’t happen, and the pipeline goes stale within a month.</p>
<p>What you can skip at first: AI lead scoring, complex reporting, sales sequences with eight steps, and anything labeled “enterprise.” Add them later if a real problem calls for them.</p>
<p>Storm season is a good stress test. When Hurricane Beryl hit in July 2024, about 2.26 million CenterPoint customers lost power at the peak, according to {SRC['beryl']}. A cloud CRM on everyone’s phones kept working that week. A spreadsheet on the office desktop didn’t, and that’s also the week roofers, tree services and restoration companies get more leads than any other.</p>"""),

            ("How to connect web forms to a CRM", f"""<p>This is where most setups quietly fail. The CRM is bought, the website keeps emailing form submissions to the owner, and someone copies them over “when they get a chance.” The goal is zero retyping. You have three options, in order of preference:</p>
<ul>
<li><b>Use the CRM’s own form.</b> Jobber, Housecall Pro, HubSpot and most others give you a request form or booking widget to embed on your site. Submissions land straight in the pipeline with the source attached. This is the simplest and the most reliable.</li>
<li><b>Let the CRM collect your existing form.</b> HubSpot, for example, can capture submissions from non-HubSpot forms, but {SRC['hsforms']} lists real limits: the tracking code has to load, the form has to be a standard HTML form with an email field, it can’t sit in an iframe, and hidden fields aren’t collected. That last one matters if you rely on hidden fields to pass the ad source.</li>
<li><b>Connect with a webhook or Zapier.</b> Your form tool sends each submission to the CRM. It works with almost anything and breaks quietly when someone renames a field, so test it monthly.</li>
</ul>
<p>Whichever you pick, capture the source. At minimum, store the page the form was on and the UTM parameters or ad click ID from the URL. Without that, the CRM can tell you that you won 22 jobs last month but not which ads, posts or pages produced them. Our guide to {L('/blog/track-form-submissions-phone-calls-ga4-google-ads/', 'tracking form submissions and calls in GA4 and Google Ads')} covers the tagging side.</p>
<!--fig:setup-->"""),

            ("Getting phone calls, texts and ad leads into the same pipeline", f"""<p>For most Houston service businesses, the phone is still the biggest lead source, and it’s the one most CRMs miss. There are two ways to fix that.</p>
<p>First, call tracking. A call tracking service assigns numbers to your ads, website and Business Profile, records the source of each call and pushes it into the CRM as a lead. Our post on {L('/blog/call-tracking-which-ads-make-phone-ring/', 'call tracking')} explains which numbers you actually need and how to keep your Business Profile listing consistent. Second, some field service tools include a business phone line or texting inbox that logs calls against the customer record by itself.</p>
<p>Ad platforms each need their own connection. Facebook and Instagram lead forms can sync to most CRMs through a native integration or Zapier. If those leads are poor, the fix is usually in the form settings, which our guide to {L('/blog/facebook-lead-ads-bad-leads-fix-quality/', 'Facebook lead ad quality')} covers. Some CRMs can pull in Google Local Services leads through an integration; if yours can’t, someone should check the LSA inbox daily.</p>
<p>Then close the loop the other way. Google Ads can learn from which leads turned into jobs, not just which clicked a button. {SRC['ecl']} describes enhanced conversions for leads as an upgraded version of offline conversion import that uses hashed lead details, like an email address, from your form, and you send the result back when the lead converts in your CRM. It’s supported through Google’s Data Manager, the Google Ads API and Zapier. If a developer built an older import for you through the API, have them check it: Google moved these uploads to the Data Manager API starting June 15, 2026.</p>
<p>If your Google Ads clicks look fine but the phone stays quiet, the problem may be upstream of the CRM. Our post on {L('/blog/google-ads-not-converting-clicks-no-calls/', 'Google Ads clicks with no calls')} is the place to start.</p>"""),

            ("What should a small business track in a CRM?", f"""<p>More fields mean less data. Every required field is a reason for a busy estimator to skip the entry. Keep the record short and make these few mandatory:</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Field</th><th>Why it matters</th></tr></thead>
<tbody>
<tr><td>Lead source</td><td>Google Ads, Business Profile, Facebook, referral, yard sign. Picked from a list, never typed freehand.</td></tr>
<tr><td>Date and time received</td><td>Measures speed to first contact, the number that predicts close rate.</td></tr>
<tr><td>Service requested</td><td>Shows which services your marketing sells and which it doesn’t.</td></tr>
<tr><td>ZIP code or town</td><td>Tells you whether Katy leads close as well as The Woodlands leads.</td></tr>
<tr><td>Stage</td><td>New, contacted, estimate booked, quote sent, won, lost.</td></tr>
<tr><td>Lost reason</td><td>Price, timing, went with someone else, never reached. Short list only.</td></tr>
<tr><td>Job value</td><td>Turns lead counts into revenue by source.</td></tr>
<tr><td>Preferred language</td><td>Routes Spanish-speaking callers to the right person on the first try.</td></tr>
</tbody></table></div>
<p>The ZIP field earns its spot fast in a metro as spread out as Houston. A company based in Spring might find that leads from Kingwood close at half the rate of leads from The Woodlands, simply because of drive time and how quickly a tech can get there.</p>
<!--fig:zips-->
<p>Then check four numbers every Monday. Not forty. These four.</p>
<!--fig:monday-->
<p>When those move, you’ll know where to look. A drop in contact rate is a staffing or response problem. A drop in close rate on one source is a lead quality problem. A rising cost per won job with steady close rates is an ad problem, and that’s the one our {L('/services/search-marketing/', 'search')} and {L('/services/paid-social-advertising/', 'paid social')} teams fix most often.</p>"""),

            ("Picking one this week: a short decision path", f"""<p>Most small service businesses around Houston fit one of these three cases.</p>
<p>If you send a truck or a tech to the customer and have fewer than ten people, trial Jobber or Housecall Pro. Book a real job and send a real quote on each during the trial. Pick the one your least technical person liked.</p>
<p>If your sale takes weeks and several meetings, and nothing about it needs dispatching, start on HubSpot’s free tier or Zoho’s free edition. Move to paid when you hit a limit you can name.</p>
<p>If you already run ServiceTitan or something like it, you probably don’t need another CRM. You need the forms, calls and ad platforms connected to the one you have.</p>
<p>And if you’re choosing between paying for leads and generating your own, our comparison of {L('/blog/angi-vs-thumbtack-leads-worth-it-contractors/', 'Angi and Thumbtack')} is worth reading first, since rented leads and your own pipeline need different follow-up.</p>
<p>The software is the easy part. The hard part is the plumbing between your website, your phone, your ads and the pipeline, so that every lead lands with its source and nobody retypes anything. If your leads are spread across three inboxes and a notebook and you’d like a senior strategist to plan how forms, calls and ads should flow into one pipeline, <a href="/contact/">get in touch</a>.</p>"""),
        ],
        "faq": [
            ("Do I need a CRM if I already use QuickBooks?",
             "Probably, yes. QuickBooks tracks customers once they owe you money, but it does not track leads, follow-ups, estimates waiting for a reply or where a customer came from. Field service tools like Jobber and Housecall Pro sync with QuickBooks, so you can keep your books where they are and use the CRM for everything that happens before the invoice."),
            ("What is the easiest CRM for a small business to learn?",
             "The easiest one is usually the one closest to how you already work. For trades that book jobs and send invoices, field service apps feel natural because they follow the job from request to payment. For office-based firms, HubSpot and Pipedrive have simple drag-and-drop pipelines. Run a real lead through a free trial with your least technical employee before you decide."),
            ("Is HubSpot's free CRM really free?",
             "HubSpot's free tier costs nothing for up to two users, with no credit card required, according to its pricing page in December 2026. It covers contacts, deals and basic forms. Paid Starter seats were normally $20 per month each, with promotional pricing for new customers. Most small businesses outgrow the free tier when they need more users or automation, not because core features vanish."),
            ("Can a CRM track phone calls from my ads?",
             "Yes, with call tracking. A call tracking service assigns phone numbers to each source, such as Google Ads, your website and your Business Profile, then sends each call into the CRM with its source attached. Some field service tools include their own phone lines that log calls automatically. Without one of these, calls usually never reach the CRM."),
            ("How long does it take to set up a CRM for a small business?",
             "For a small service business, the basic setup usually takes about a week of focused work: defining stages and required fields, importing existing contacts, connecting the website form and phone calls, and building a few automatic texts or reminders. Getting the team to use it every day takes longer, often about a month of the owner checking the pipeline in every meeting."),
        ],
        "figures": {
            "pipeline": {
                "type": "funnel",
                "title": "A small service business lead pipeline",
                "stages": [["New leads", "120"], ["Contacted", "96"], ["Estimate booked", "54"], ["Quote sent", "45"], ["Won", "20"]],
                "note": "Illustrative example: one month for a hypothetical Houston-area contractor",
                "alt": "Lead pipeline funnel for a small service business CRM in Houston and The Woodlands, from new leads to won jobs",
                "caption": "The biggest drop is between contacted and booked. That’s a follow-up problem, and the CRM makes it visible.",
            },
            "before": {
                "type": "compare",
                "title": "Where leads live, before and after",
                "left": {"title": "Inbox, notebook, sheet", "items": ["Form emails go to the owner", "Missed calls sit in voicemail", "Quotes tracked from memory", "No idea which ad worked", "History leaves with the staff"]},
                "right": {"title": "One CRM pipeline", "items": ["Every lead lands with a source", "Calls logged on the record", "Stale quotes flagged for follow-up", "Won jobs tied to the ad or page", "History stays with the business"]},
                "alt": "Comparison of managing leads with an inbox and spreadsheet versus a CRM for a small business in Houston and The Woodlands",
                "caption": "The right column isn’t about software features. It’s about nothing depending on one person’s memory.",
            },
            "cost": {
                "type": "bars",
                "title": "Monthly list price for a 3-person team",
                "sub": "Mid-level plans, billed annually where offered, December 2026",
                "items": [["Zoho CRM free edition", 0, "$0"], ["HubSpot Starter, 3 seats", 60, "$60"], ["HighLevel Starter", 97, "$97"], ["Pipedrive Growth, 3 seats", 117, "$117"], ["Housecall Pro Essentials", 149, "$149"], ["Jobber Connect + 2 users", 157, "$157"]],
                "highlight": [4, 5],
                "note": "From each company's pricing page. HubSpot at its normal $20 seat price (new-customer promos were lower). Housecall Pro Essentials includes 5 users. Taxes and add-ons excluded.",
                "alt": "Bar chart comparing monthly CRM costs for a three-person small business team in Houston and The Woodlands",
                "caption": "The two field service options cost the most here because they also do scheduling, quoting and invoicing.",
            },
            "musthaves": {
                "type": "checklist",
                "title": "Must-haves for a small service business CRM",
                "sub": "If a candidate misses one of these, keep looking",
                "items": ["A phone app your crew will actually use", "Website form that drops leads straight in", "Lead source field picked from a list", "Pipeline stages you can rename", "Automatic text or email when a lead arrives", "Reminders when a quote goes quiet", "Call logging or a call tracking integration", "Export of all your data, anytime"],
                "alt": "Checklist of must-have CRM features for a small service business in Houston and The Woodlands",
                "caption": "The last item protects you if you ever switch. Ask about it before you sign.",
            },
            "setup": {
                "type": "steps",
                "title": "A one-week CRM setup",
                "sub": "In the order that avoids rework",
                "steps": [["Day 1", "Name the stages and the few required fields. Write them down."], ["Day 2", "Import existing customers; clean duplicates first."], ["Day 3", "Swap the website form or connect it; test with a fake lead."], ["Day 4", "Connect call tracking or the phone line; add Facebook and LSA leads."], ["Day 5", "Turn on the new-lead text and the stale-quote reminder."], ["Day 6-7", "Train the team on a real lead. Delete the old spreadsheet."]],
                "note": "Our usual sequence; larger teams take longer",
                "alt": "Seven-day CRM setup plan for a small service business in Houston and The Woodlands",
                "caption": "Deleting the old spreadsheet is a real step. Two systems means nobody trusts either.",
            },
            "zips": {
                "type": "map",
                "title": "Tag every lead with a town",
                "sub": "A hypothetical Spring-based crew, comparing close rates by area",
                "highlight": ["Spring", "The Woodlands", "Kingwood", "Tomball", "Cypress", "Conroe"],
                "note": "Illustrative example",
                "alt": "Map of Houston-area towns a small business can tag in its CRM, including Spring, The Woodlands, Kingwood, Tomball, Cypress and Conroe",
                "caption": "A ZIP field turns “Kingwood leads feel worse” into a number you can act on.",
            },
            "monday": {
                "type": "stats",
                "title": "Four numbers to check every Monday",
                "stats": [["6 min", "median time to first contact"], ["58%", "of contacted leads booked an estimate"], ["44%", "of quotes sent were won"], ["$310", "ad spend per won job, by source"]],
                "note": "Illustrative example",
                "alt": "Four weekly CRM metrics for a small service business in Houston and The Woodlands: response time, booking rate, close rate and cost per won job",
                "caption": "Each number points to a different fix: staffing, scripts, pricing or ads.",
            },
        },
    },
]
