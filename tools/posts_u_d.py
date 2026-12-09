"""Batch 21 (module u_d): three technical local SEO posts for Houston and The Woodlands businesses: local link
building, LocalBusiness schema markup, and Apple Business / Bing Places listings.

Research, link-building post: Google Business Profile Help "Tips to improve your local ranking" (relevance, distance,
prominence; prominence uses "links, articles, and directories"); Google Search Central spam policies (link spam:
buying or selling links that pass ranking credit, excessive link exchanges, large-scale guest posting with
keyword-rich anchors, links required by contract, low-quality directories, widget and footer links); Google's
"Qualify your outbound links" page (rel="sponsored", rel="ugc", rel="nofollow"); Google Search Central blog, July
2021, on qualifying sponsored and guest-post links; Lone Star College's list of area chambers of commerce (The
Woodlands, Conroe/Lake Conroe, Cy-Fair Houston, Tomball, Magnolia, Lake Houston, Houston Northwest, East Montgomery);
The Woodlands Area Chamber FAQ (online member directory searchable by name, category, keyword); Greater Houston
Partnership; Search Console Help on the Links report. Whitespark's 2026 ranking-factor percentages for links could not
be confirmed from a readable source, so no link-weight percentage is quoted. Reply rates are labeled illustrative.

Research, schema post: Google Search Central LocalBusiness structured data docs (required: name, address;
recommended: aggregateRating, department, geo, menu, openingHoursSpecification, priceRange, review, servesCuisine,
telephone, url; use the most specific subtype); Google's intro to structured data (JSON-LD recommended); schema.org
LocalBusiness subtype tree; Google Search Central blog, Sept. 16, 2019, on self-serving reviews for LocalBusiness and
Organization; Search Engine Roundtable on FAQ rich results ending May 7, 2026 (Search Console report and Rich Results
Test support dropped June 2026, API August 2026; Mueller quote); Search Engine Roundtable on the July 24, 2026 review
snippet guideline (no fake or undisclosed incentivized reviews); Search Engine Roundtable on Schema App's observation
that healthcare review snippets dropped from late May 2026; Google's Rich Results Test and the Schema Markup Validator;
Google Business Profile guidelines on service-area businesses hiding their address. The Google developer pages could
not be fetched directly during research; property lists are from Google's published docs as indexed.

Research, Apple/Bing post: StatCounter US mobile OS share, November 2026 (iOS 56.7%, Android 43.27%; no Texas-only
figure exists, so none is given); Apple Newsroom, March 2026 (Apple Business launched April 14, replacing Apple
Business Connect, Essentials and Manager; data migrates automatically; free; Maps ads planned summer 2026 in US and
Canada); Apple Newsroom, Jan. 11, 2023 (Business Connect info shown across Maps, Messages, Wallet, Siri);
business.apple.com/grow (place cards, Showcases, custom actions, branded mail, Insights, $150 ad credit for eligible
new customers, "claimed businesses get 30 percent more views"); Apple Business User Guide pages on locations
(Brands > Locations > Add Location, phone verification with four-digit code, Request Transfer, up to five business
days) and on organization sign-up (Settings > Organization > Verify Now, two methods: D-U-N-S, EIN, domain TXT
record, documents; 60 days to verify); MediaPost, Aug. 14, 2026 (Ads on Maps on sale in US and Canada; five or fewer
locations buy in Apple Business); Bing Search blog, October 2025 (Bing Places moved to bing.com/forbusiness, rebuilt
Google import); PPC Land (launch Oct. 3, 2025; instant verification on Google imports); Microsoft Learn (Copilot web
search uses the Bing search service); Search Engine Land/SOCi on ChatGPT local results leaning on Bing's web index but
not seeing Bing Places profile data; Search Engine Roundtable, Dec. 22, 2025, on ChatGPT local knowledge panels (data
sources unconfirmed). The Apple showcase-management help page could not be fetched, so showcase specs are omitted.
"""

A = lambda url, name: f'<a href="{url}" target="_blank" rel="noopener">{name}</a>'  # noqa: E731

SRC = {
    # link-building post
    "localrank": A("https://support.google.com/business/answer/7091", "Google’s own Business Profile help page"),
    "spam": A("https://developers.google.com/search/docs/essentials/spam-policies", "Google’s spam policies"),
    "qualify": A("https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links", "Google’s guidance on qualifying outbound links"),
    "linkspam21": A("https://developers.google.com/search/blog/2021/07/link-tagging-and-link-spam-update", "Google’s 2021 reminder on sponsored and guest-post links"),
    "chambers": A("https://www.lonestar.edu/chambers-of-commerce.htm", "Lone Star College’s list of area chambers"),
    "wlchamber": A("https://www.woodlandschamber.org/faqs/", "The Woodlands Area Chamber"),
    "ghp": A("https://www.houston.org/", "the Greater Houston Partnership"),
    "sclinks": A("https://support.google.com/webmasters/answer/9049606", "Search Console’s Links report"),
    # schema post
    "lbdoc": A("https://developers.google.com/search/docs/appearance/structured-data/local-business", "Google’s LocalBusiness structured data documentation"),
    "sdintro": A("https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data", "Google’s introduction to structured data"),
    "schemaorg": A("https://schema.org/LocalBusiness", "schema.org’s LocalBusiness page"),
    "selfserving": A("https://developers.google.com/search/blog/2019/09/making-review-rich-results-more-helpful", "Google’s 2019 announcement on self-serving reviews"),
    "faqend": A("https://www.seroundtable.com/google-drops-faq-rich-results-41298.html", "Search Engine Roundtable"),
    "reviewrule": A("https://seroundtable.com/google-review-snippets-guidelines-update-41754.html", "Search Engine Roundtable’s report on the July 2026 change"),
    "healthrev": A("https://www.seroundtable.com/google-drops-review-snippets-healthcare-42248.html", "Search Engine Roundtable"),
    "rrt": A("https://search.google.com/test/rich-results", "Google’s Rich Results Test"),
    "smv": A("https://validator.schema.org/", "the Schema Markup Validator"),
    "gbpguide": A("https://support.google.com/business/answer/3038177", "Google Business Profile guidelines"),
    # apple / bing post
    "statcounter": A("https://gs.statcounter.com/os-market-share/mobile/united-states-of-america", "StatCounter"),
    "applebiz": A("https://www.apple.com/newsroom/2026/03/introducing-apple-business-a-new-all-in-one-platform-for-businesses-of-all-sizes/", "Apple’s March 2026 announcement"),
    "abc2023": A("https://www.apple.com/newsroom/2023/01/introducing-apple-business-connect/", "Apple’s 2023 launch announcement"),
    "applegrow": A("https://business.apple.com/grow", "Apple’s Apple Business page"),
    "appleloc": A("https://support.apple.com/guide/business/abcb98816a34", "Apple’s user guide on locations"),
    "appleorg": A("https://support.apple.com/guide/business/sign-up-and-verify-your-organization-axm402206497/web", "Apple’s guide to verifying your organization"),
    "mapsads": A("https://www.mediapost.com/publications/article/417237/apple-maps-rolls-out-ads-targets-madison-avenue.html", "MediaPost"),
    "bingblog": A("https://blogs.bing.com/search/October-2025/Introducing-the-New-Bing-Places-for-Business-Built-for-Business-Owners,-Powered-by-Research", "Microsoft’s Bing blog"),
    "ppcland": A("https://ppc.land/bing-places-for-business-migrates-to-bing-com-domain-with-import-tools/", "PPC Land"),
    "copilot": A("https://learn.microsoft.com/microsoft-365-copilot/manage-public-web-access", "Microsoft’s own documentation"),
    "chatgptlocal": A("https://searchengineland.com/how-does-chatgpt-conduct-local-searches-454894", "an analysis by SOCi published in Search Engine Land"),
    "chatgptpanel": A("https://www.seroundtable.com/openai-adds-local-knowledge-panels-to-chatgpt-results-40635.html", "Search Engine Roundtable"),
}

L = lambda href, text: f'<a href="{href}">{text}</a>'  # noqa: E731

PRE = '<div class="tbl bp-tbl"><pre style="margin:0;padding:18px;font-size:13px;line-height:1.55;background:rgba(255,255,255,.04);border-radius:12px;white-space:pre"><code>'
PRE_END = '</code></pre></div>'

JSONLD = """&lt;script type="application/ld+json"&gt;
{
  "@context": "https://schema.org",
  "@type": "HVACBusiness",
  "@id": "https://www.example.com/#business",
  "name": "Lakeside Comfort Air",
  "url": "https://www.example.com/",
  "telephone": "+1-281-555-0142",
  "image": "https://www.example.com/images/storefront.jpg",
  "priceRange": "$$",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "1234 Example Pkwy, Suite 200",
    "addressLocality": "The Woodlands",
    "addressRegion": "TX",
    "postalCode": "77380",
    "addressCountry": "US"
  },
  "geo": {
    "@type": "GeoCoordinates",
    "latitude": 30.16621,
    "longitude": -95.46133
  },
  "openingHoursSpecification": [
    {
      "@type": "OpeningHoursSpecification",
      "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
      "opens": "07:00",
      "closes": "18:00"
    },
    {
      "@type": "OpeningHoursSpecification",
      "dayOfWeek": "Saturday",
      "opens": "08:00",
      "closes": "14:00"
    }
  ],
  "areaServed": [
    { "@type": "City", "name": "The Woodlands" },
    { "@type": "City", "name": "Spring" },
    { "@type": "City", "name": "Conroe" },
    { "@type": "City", "name": "Tomball" }
  ],
  "sameAs": [
    "https://www.facebook.com/example",
    "https://www.yelp.com/biz/example"
  ]
}
&lt;/script&gt;"""

POSTS = [
    # ------------------------------------------------------------------ post 1: local link building
    {
        "slug": "local-link-building-houston",
        "title": "Local Link Building for Houston and The Woodlands Businesses: 25 Links You Can Actually Get",
        "seo_title": "Local Link Building in Houston: 25 Links You Can Get",
        "desc": "A step-by-step local link building plan for Houston and The Woodlands businesses: 25 real link sources, what Google forbids, and outreach email templates.",
        "category": "SEO & AI search",
        "icons": ["Google", "Search Console", "Google Business Profile"],
        "art": "b4",
        "hero": "growth",
        "hero_alt": "Illustration of a rising chart for local link building for Houston and The Woodlands businesses",
        "related": ["rank-in-google-map-pack-houston", "get-press-coverage-houston-the-woodlands", "local-sponsorships-youth-sports-the-woodlands-houston"],
        "sections": [
            (None, f"""<p>Our verdict, up front: most of the links a Houston business needs are links it has already earned and never asked for. The Little League banner, the chamber membership, the supplier who lists you as a dealer, the HOA newsletter that mentioned your company after the freeze. Those count. Nobody sent the email.</p>
<p><b>The short answer:</b> local link building for a Houston or The Woodlands business means earning links from sites tied to your area and your trade: chambers, sponsored teams and events, local news, suppliers, associations and community partners. Ask for links you’ve earned through real relationships, mark paid ones rel="sponsored", and skip anything bought only to rank.</p>
<p>This guide is a step-by-step plan. It covers why local links still matter, what Google’s spam policies forbid, 25 specific link sources with what each costs, three outreach emails you can copy, and a 90-day schedule.</p>
<!--fig:numbers-->"""),

            ("Do backlinks still matter for local SEO in Houston?", f"""<p>Yes, though not the way the link sellers say. {SRC['localrank']} names three things behind local rankings: relevance, distance and prominence. Prominence is how well known a business is, and Google says it draws on information “from across the web, like links, articles, and directories.” Reviews and your Business Profile carry a lot of the weight. Links are part of the same picture.</p>
<p>For local businesses, links do two jobs. They help your website rank in the regular results under the map, and they back up the prominence of your Business Profile in the map pack. A plumber in Spring with links from the Cy-Fair Houston Chamber, a youth soccer league and a Community Impact story looks like a real, known company. A plumber with 400 links from foreign blog networks looks like something else.</p>
<p>Relevance and locality matter more than raw counts. In accounts we’ve run, ten links from Houston-area organizations that people actually visit move a local business further than a hundred random ones. If you want the full picture of what drives the map pack, our guide to {L('/blog/rank-in-google-map-pack-houston/', 'ranking in the Google Map Pack in Houston')} covers the other levers, and your {L('/blog/google-business-profile-number-one-asset/', 'Google Business Profile')} should be in order before you spend time on links.</p>"""),

            ("What Google’s spam policies forbid (read this before you spend a dollar)", f"""<p>{SRC['spam']} define link spam as links meant to manipulate rankings. The list is specific, and it’s worth reading once. The parts small businesses run into most often:</p>
<ul>
<li>Buying or selling links that pass ranking credit. That includes paying money, trading goods or services, or sending a free product in exchange for a post with a link.</li>
<li>Excessive link exchanges (“I’ll link to you if you link to me”) done for the sake of links.</li>
<li>Large-scale guest posting or article campaigns stuffed with keyword-rich anchor text, like “best HVAC repair The Woodlands.”</li>
<li>Requiring a link in a contract or terms of service without letting the other party decline or qualify it.</li>
<li>Low-quality directory and bookmark sites, and links hidden in widgets or site-wide footers.</li>
</ul>
<p>Paying for a sponsorship isn’t forbidden. Paying for the link to pass ranking credit is. {SRC['qualify']} says paid and sponsored links should carry rel="sponsored" (rel="nofollow" also works), and {SRC['linkspam21']} warned that sites failing to qualify sponsored and guest-post links can face action. So when you sponsor the Woodlands-area 5K, ask for a link, and don’t argue if the organizer marks it sponsored. The link still sends visitors, still shows Google a real local tie, and it can’t get you in trouble.</p>
<!--fig:rules-->
<p>A good test before any link deal: would you do this if search engines didn’t exist? A chamber membership, a team sponsorship, a supplier dealer page all pass. A $150 “guest post” on a site that publishes casino reviews and roof tips on the same day does not.</p>"""),

            ("Step 1: Claim the links you already earned", f"""<p>Start with the relationships you already have. This step costs nothing and usually finds five to ten links.</p>
<p>Make a list of every organization you pay, every one that pays you and every one you’ve helped. Suppliers and manufacturers. Your bank or credit union (some feature local business customers). The charity you sponsored last year. The church or school where you donated a service. The business next door you refer customers to. Then search each one’s website for your company name. You’re looking for two things: mentions with no link, and links pointing to an old URL or a dead page.</p>
<p>Both are easy asks. A one-line email (“Thanks for listing us. Would you mind linking our name to our site?”) gets a yes more often than any cold pitch. Also search Google for your business name in quotes, minus your own domain, to catch news mentions and blog posts that never linked.</p>"""),

            ("Step 2: Join the chambers and associations that fit", f"""<p>Chambers are the most reliable local link for a Houston-area business, and the membership has value beyond the link if you show up. {SRC['wlchamber']} keeps an online member directory searchable by company name, category and keyword, and most chambers in the region do the same. {SRC['chambers']} covers the north side: The Woodlands Area Chamber, the Greater Conroe/Lake Conroe Area Chamber, Cy-Fair Houston, Greater Tomball, Magnolia, Lake Houston (Humble and Kingwood), Houston Northwest and East Montgomery County. South and west, there are chambers in Katy, Sugar Land and Fort Bend, Pearland and Clear Lake. For larger companies, {SRC['ghp']} is the region-wide option.</p>
<!--fig:map-->
<p>Join where your customers are, not everywhere. A Conroe roofer who serves Montgomery County needs the Conroe and Woodlands chambers, maybe Magnolia. Katy is a waste of dues for him. After you join, check that your directory listing has your exact business name, address and phone as they appear on your Business Profile, plus a link to the right page of your site.</p>
<p>Trade associations work the same way. Look at your state and local chapters: builders and remodelers associations, the Texas restaurant and dental associations, local bar associations, HVAC contractor groups, realtor boards. Many list members with links. Some of these links are nofollow. That’s fine. They’re citations, referral sources and trust signals all at once.</p>"""),

            ("Step 3: Sponsor things people in your area actually care about", f"""<p>Sponsorships are where most Houston businesses already spend money and don’t collect the link. Youth sports leagues in Katy and Cypress, school booster clubs and PTOs, the Kingwood or Clear Lake 5K, church festivals, the animal shelter fundraiser. Most of these have a sponsor page on their website. Make getting listed, with a link, part of the deal before you write the check.</p>
<p>A few rules from experience. Pick events that match your customers (a pediatric dentist and a youth soccer league is a natural fit; a pediatric dentist and a craft beer festival is not). Expect the link to be marked sponsored or nofollow on well-run sites, and be glad they’re careful. And ask for a short write-up or a photo post along with the logo. A paragraph with your name in it does more than a logo in a grid of forty. Our post on {L('/blog/local-sponsorships-youth-sports-the-woodlands-houston/', 'youth sports and local sponsorships')} covers what to pay and how to measure it.</p>"""),

            ("Step 4: Earn local press and community coverage", f"""<p>A link from Community Impact, the Houston Chronicle, ABC13, KHOU or a neighborhood news site or community magazine is worth a lot, and you can’t buy it. You earn it with a story a reporter can use: data about your industry in Houston, a timely expert tip (pipe prep before a freeze, generator safety during hurricane season, heat illness for outdoor crews), a milestone with a community angle, or a real local first.</p>
<p>Reporters don’t always link. When they mention you without one, a polite note asking for a link to your site is fair, and online editors often add it. The full playbook, with pitch examples and the outlets that cover the north side, is in our guide to {L('/blog/get-press-coverage-houston-the-woodlands/', 'getting press coverage in Houston and The Woodlands')}.</p>"""),

            ("Step 5: Ask suppliers, partners and manufacturers", f"""<p>Manufacturers with dealer or installer locators are the most overlooked link source we know of. HVAC equipment brands, roofing shingle makers, pool equipment companies, flooring brands, software platforms with partner directories. If you’re certified, you’re probably eligible. Ask your rep where the locator is and whether your listing links to your site.</p>
<p>Partners in adjacent trades are next. A realtor in The Woodlands and a home inspector, a wedding venue and a florist, an orthodontist and a general dentist. A “businesses we recommend” page with honest picks is fine. A web of fifty reciprocal links between strangers is the exchange scheme Google describes, so keep the list short and real.</p>"""),

            ("Step 6: Scholarships, done honestly", f"""<p>Scholarship links got a bad name because SEO shops spun up thousands of $500 “scholarships” just to get listed on college financial aid pages. Many schools now ignore or remove them, and in our opinion it’s a scheme Google would treat as manipulative if it scaled.</p>
<p>A real one is different. If you want to fund a scholarship, tie it to your community and your trade: a $1,000 award for a Conroe ISD senior going into a skilled trade, a nursing scholarship for a Lone Star College student, run with the school’s foundation or counseling office. Publicize the winner. The links that come from that (the school foundation, local news, the winner’s family sharing it) are earned. If you’d stop funding it the day it stopped helping rankings, don’t start.</p>"""),

            ("Step 7: Publish one thing worth linking to", f"""<p>The links above come from relationships. This one comes from content. Local sites, HOAs, neighborhood Facebook groups and reporters link to resources that help their readers. A few that work in this region:</p>
<ul>
<li>A plain-English freeze prep checklist for Montgomery County homeowners, updated every December.</li>
<li>A hurricane-season guide for a specific trade, like what a pool owner in Pearland should do before a storm.</li>
<li>Real local data you have and nobody else does, like average AC repair costs you’ve seen in Spring and Cypress over the past year, shared with permission and without customer details.</li>
<li>A guide to permits in a specific city, with links to the official city pages.</li>
</ul>
<p>Put it on a strong page, then pitch it to the people it helps: HOA managers, MUD newsletters, local reporters before a storm. Our post on {L('/blog/power-of-local-landing-pages/', 'local landing pages')} covers how to build pages that earn links and convert.</p>"""),

            ("The 25 local links, ranked by how often they work", f"""<p>The full list follows. Cost is what you’d typically spend to qualify, not a price for the link. Link type is what you should expect: many legitimate local links are nofollow or sponsored, and that’s normal.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>#</th><th>Link source</th><th>How to get it</th><th>Typical cost</th><th>Expect</th></tr></thead>
<tbody>
<tr><td>1</td><td>Your local chamber directory</td><td>Join; fix your listing</td><td>Annual dues</td><td>Followed or nofollow</td></tr>
<tr><td>2</td><td>Second chamber where you serve</td><td>Join if customers are there</td><td>Annual dues</td><td>Either</td></tr>
<tr><td>3</td><td>State or local trade association</td><td>Member directory</td><td>Dues</td><td>Either</td></tr>
<tr><td>4</td><td>Manufacturer dealer locator</td><td>Ask your rep</td><td>Certification</td><td>Often followed</td></tr>
<tr><td>5</td><td>Supplier “where to buy” page</td><td>Ask your account manager</td><td>None</td><td>Often followed</td></tr>
<tr><td>6</td><td>Software or platform partner directory</td><td>Apply as a partner</td><td>Varies</td><td>Either</td></tr>
<tr><td>7</td><td>Youth sports league sponsor page</td><td>Sponsor a team</td><td>[your budget]</td><td>Sponsored</td></tr>
<tr><td>8</td><td>School booster club or PTO</td><td>Sponsor an event</td><td>[your budget]</td><td>Sponsored</td></tr>
<tr><td>9</td><td>Charity run or gala sponsor page</td><td>Sponsor</td><td>[your budget]</td><td>Sponsored</td></tr>
<tr><td>10</td><td>Nonprofit you volunteer with</td><td>Real volunteer work</td><td>Time</td><td>Either</td></tr>
<tr><td>11</td><td>Community Impact story</td><td>Pitch a local angle</td><td>Time</td><td>Often followed</td></tr>
<tr><td>12</td><td>TV station expert quote</td><td>Pitch timely tips</td><td>Time</td><td>Varies</td></tr>
<tr><td>13</td><td>Neighborhood news site or newsletter</td><td>Pitch or submit news</td><td>Time</td><td>Either</td></tr>
<tr><td>14</td><td>HOA or MUD newsletter resource</td><td>Offer a useful guide</td><td>Time</td><td>Either</td></tr>
<tr><td>15</td><td>Unlinked mention, fixed</td><td>Ask for the link</td><td>None</td><td>Either</td></tr>
<tr><td>16</td><td>Broken link to your old URL, fixed</td><td>Ask for the update</td><td>None</td><td>Either</td></tr>
<tr><td>17</td><td>Partner “recommended” page</td><td>Honest mutual referral</td><td>None</td><td>Either</td></tr>
<tr><td>18</td><td>Real scholarship via a school foundation</td><td>Fund and publicize</td><td>[award amount]</td><td>Either</td></tr>
<tr><td>19</td><td>Local event you host</td><td>List on community calendars</td><td>Event cost</td><td>Either</td></tr>
<tr><td>20</td><td>Business award or “best of” list</td><td>Apply where judging is real</td><td>Usually none</td><td>Either</td></tr>
<tr><td>21</td><td>Podcast or local business show</td><td>Pitch yourself as a guest</td><td>Time</td><td>Either</td></tr>
<tr><td>22</td><td>College or trade program employer page</td><td>Hire interns or graduates</td><td>Time</td><td>Either</td></tr>
<tr><td>23</td><td>Linkable local guide on your site</td><td>Publish, then pitch</td><td>Writing time</td><td>Mostly followed</td></tr>
<tr><td>24</td><td>Customer case study on a client’s site</td><td>Offer to co-write it</td><td>Time</td><td>Either</td></tr>
<tr><td>25</td><td>Better Business Bureau profile</td><td>Accreditation, if it fits</td><td>Fees</td><td>Usually nofollow</td></tr>
</tbody></table></div>
<p>Notice what isn’t on the list: paid guest posts, private blog networks, link “packages,” foreign directories, and anything sold by the hundred. We’ve cleaned up after those, and it’s slower and more expensive than doing it right the first time.</p>"""),

            ("Outreach email templates you can copy", f"""<p>Short, specific emails get answers. Send them from your own address, to a named person, and follow up once after a week. These are the three we’d use.</p>
<p><b>Sponsorship (before you pay):</b></p>
<blockquote>Hi [name], we’d love to sponsor the [event] again this spring. Before I send the form, can you confirm what sponsors get on the website? We’d like our logo or name on the sponsor page linked to [your URL], and if you post photos from the day, we’re happy to send a short blurb. Thanks, [your name], [business], [phone]</blockquote>
<p><b>Unlinked mention or supplier listing:</b></p>
<blockquote>Hi [name], thanks for listing [business] on your [dealer page / article]. Small request: could you link our name to [exact URL]? Customers have told us they look us up from your site, and it would save them a search. Appreciate it, [your name]</blockquote>
<p><b>Resource pitch to an HOA, newsletter or reporter:</b></p>
<blockquote>Hi [name], with freeze season coming, we put together a one-page checklist for [area] homeowners on protecting pipes and what to do if one bursts: [URL]. No sales pitch on the page. If it’s useful for your residents or readers, feel free to share or link it. I’m also glad to answer questions for a story. [your name], [business], [phone]</blockquote>
<!--fig:funnel-->
<p>What not to write: anything mentioning “SEO,” “backlinks,” “domain authority” or “link exchange.” Those words turn a community favor into a transaction, and they’re the emails people delete.</p>"""),

            ("How to track whether your links are working", f"""<p>Track three things. First, links found: {SRC['sclinks']} (in Search Console, choose <b>Links</b> in the left menu) shows top linking sites and your most-linked pages. It updates slowly and won’t show everything, but it’s Google’s own view. Second, referral visits: in Google Analytics 4, go to <b>Reports &gt; Acquisition &gt; Traffic acquisition</b> and look at session source for the chamber, league and news sites. A link that sends real people is a good link regardless of attributes. Third, rankings for the searches that matter, checked on a map grid across your service area, not just from your office.</p>
<!--fig:value-->
<p>Expect results over months. Links are the slowest lever in local SEO, and our post on {L('/blog/how-long-does-seo-take-houston-the-woodlands/', 'how long SEO takes in Houston')} gives honest timelines. Links from real local organizations also tend to show up in the places AI tools read, which helps with {L('/blog/show-up-in-chatgpt-ai-search-aeo/', 'showing up in ChatGPT and AI search')}.</p>"""),

            ("A 90-day local link plan", f"""<p>This is the schedule we’d hand a Houston-area business doing this in-house with a few hours a week.</p>
<!--fig:plan-->
<p>And the mistakes we see most, so you can skip them.</p>
<!--fig:mistakes-->
<p>If you’d rather have a team handle the outreach, the pages and the tracking, link building is part of our {L('/services/web-design-seo-pr/', 'SEO and PR work')}. Tell us about your business and your goals, and a senior strategist will build a custom plan. <a href="/contact/">Get in touch</a> when you’re ready.</p>"""),
        ],
        "faq": [
            ("How many backlinks does a local business need to rank in Houston?",
             "There’s no fixed number. It depends on your competitors, your trade and how far you are from the searcher. A dentist in Kingwood competing with five practices needs far fewer links than a personal injury firm downtown. Look at the businesses ranking above you, see which local organizations link to them, and aim to match the quality of those links first. Ten real local links usually beat a hundred random ones."),
            ("Is it against Google’s rules to pay for a sponsorship that includes a link?",
             "No. Sponsoring a team, event or charity is normal business. What Google’s spam policies forbid is paying for links that pass ranking credit. Well-run organizations mark sponsor links with rel=\"sponsored\" or rel=\"nofollow\", which keeps everyone within the rules. Ask for the link, accept the attribute they choose, and judge the sponsorship on visibility, referral visits and community goodwill rather than SEO value alone."),
            ("Are chamber of commerce links worth it for SEO?",
             "Usually yes, though not because of one link. A chamber listing gives you a consistent citation, a link from a trusted local site, and referrals from members who search the directory. Some chambers mark member links nofollow, which limits the direct ranking value but not the rest. In The Woodlands, Conroe, Cypress or Katy, join the chamber where your customers live and go to a few events."),
            ("Should I buy backlinks from a link building service?",
             "We wouldn’t. Most packaged link services sell guest posts or placements on sites that exist to sell links, which is exactly what Google’s link spam policy describes. Best case, Google ignores them and you wasted the money. Worst case, you get a manual action and spend months cleaning up. Spend the same budget on a sponsorship, a chamber membership or a useful local guide."),
            ("Do nofollow links help local SEO at all?",
             "They help less directly, but they still help. Google treats nofollow, sponsored and ugc as hints, not hard rules, and these links still send visitors, build brand searches and show that real local organizations know your business. For a Houston service company, a nofollow link from a league sponsor page that sends twenty parents a season is worth more than a followed link nobody clicks."),
        ],
        "figures": {
            "numbers": {
                "type": "stats",
                "title": "Local link building, in four numbers",
                "stats": [["25", "realistic local link sources on our list"], ["3", "factors in Google’s local ranking: relevance, distance, prominence"], ["8+", "chambers on the north side alone"], ["90", "days to work the plan below"]],
                "note": "Sources: Google Business Profile Help; Lone Star College chamber list",
                "alt": "Stats on local link building for Houston and The Woodlands businesses, including 25 link sources and Google's three local ranking factors",
                "caption": f"The three ranking factors are from {SRC['localrank']}.",
            },
            "rules": {
                "type": "compare",
                "title": "Link deals Google allows vs. forbids",
                "left": {"title": "Link spam", "items": ["Paying for a followed link or post", "Free product in exchange for a link", "Mass link swaps with strangers", "Guest posts with keyword anchors", "Cheap directories by the hundred"]},
                "right": {"title": "Fine, and worth doing", "items": ["Sponsorship with a rel=sponsored link", "Chamber and association listings", "Dealer and supplier locator pages", "Press coverage you earned", "Resources people link to on their own"]},
                "alt": "Comparison of link building tactics Google's spam policies forbid and allow for Houston and The Woodlands small businesses",
                "caption": f"Summarized from {SRC['spam']} and {SRC['qualify']}.",
            },
            "map": {
                "type": "map",
                "title": "Chambers worth checking around Houston",
                "sub": "Join where your customers are, not everywhere",
                "highlight": ["The Woodlands", "Conroe", "Tomball", "Magnolia", "Cypress", "Humble", "Kingwood", "Katy", "Sugar Land", "Pearland", "Clear Lake"],
                "alt": "Map of chamber of commerce locations for local link building around Houston, The Woodlands, Conroe, Katy and Pearland",
                "caption": f"North-side chambers from {SRC['chambers']}.",
            },
            "funnel": {
                "type": "funnel",
                "title": "What 40 outreach emails might produce",
                "stages": [["Emails sent", "40"], ["Replies", "14"], ["Agreed to link", "8"], ["Links live in 60 days", "6"]],
                "note": "Illustrative example",
                "alt": "Funnel showing outreach emails, replies and live links from a local link building campaign in Houston and The Woodlands",
                "caption": "Warm asks (suppliers, sponsors, existing mentions) convert far better than cold ones.",
            },
            "value": {
                "type": "bars",
                "title": "Which links tend to send real visitors",
                "sub": "Relative referral value we’d expect for a local service business",
                "items": [["Local news story", 90, "High"], ["Youth league sponsor page", 70, "Med-high"], ["Chamber directory", 55, "Medium"], ["Manufacturer dealer locator", 65, "Med-high"], ["Trade association listing", 40, "Medium"], ["Paid guest post", 5, "Near zero"]],
                "highlight": [0, 1, 3],
                "note": "Illustrative example based on our experience; results vary by trade and area",
                "alt": "Bar chart comparing referral value of local link types for Houston and The Woodlands businesses",
                "caption": "Judge a link by the people it sends, not by a third-party authority score.",
            },
            "plan": {
                "type": "steps",
                "title": "Your first 90 days of local link building",
                "sub": "A few hours a week, done in-house",
                "steps": [["Days 1-14", "List every partner, supplier and sponsor. Find unlinked mentions and send the easy asks."], ["Days 15-30", "Fix chamber and association listings. Join one chamber where your customers are."], ["Days 31-60", "Ask manufacturers about dealer locators. Line up one sponsorship with a website listing."], ["Days 61-75", "Publish one local resource worth linking to, like a freeze or storm checklist."], ["Days 76-90", "Pitch that resource to HOAs, newsletters and one reporter. Review Search Console Links."]],
                "alt": "Ninety-day local link building plan for a Houston or The Woodlands small business",
                "caption": "Repeat the cycle each quarter with new sponsors and a new resource.",
            },
            "mistakes": {
                "type": "checklist",
                "title": "Link building mistakes we see in Houston",
                "sub": "Each one is easy to avoid",
                "items": ["Buying a link package from an overseas vendor", "Paying for a sponsorship without asking about the website", "Chamber listing with an old phone or address", "Keyword-stuffed anchor text in every ask", "Mass link swaps with unrelated businesses", "Fake scholarships run only for links", "Pitching reporters with a sales flyer", "Never checking where referral visits come from"],
                "alt": "Checklist of common local link building mistakes made by Houston and The Woodlands businesses",
                "caption": "Most of these come from treating links as a purchase instead of a byproduct of real local work.",
            },
        },
    },

    # ------------------------------------------------------------------ post 2: LocalBusiness schema
    {
        "slug": "local-business-schema-markup-guide",
        "title": "Local Business Schema Markup: A Plain-English Guide for Houston Businesses",
        "seo_title": "Local Business Schema Markup: A Plain-English Guide",
        "desc": "LocalBusiness schema markup explained for Houston businesses: which subtype to use, required properties, a JSON-LD example, review rules and how to test it.",
        "category": "SEO & AI search",
        "icons": ["Google", "Search Console", "Google Business Profile"],
        "art": "b3",
        "hero": "layout",
        "hero_alt": "Illustration of a page layout for local business schema markup for Houston businesses",
        "related": ["rank-in-google-map-pack-houston", "power-of-local-landing-pages", "ai-overviews-local-search-houston"],
        "sections": [
            (None, f"""<p>The myth we hear most about schema: add it and you’ll jump into the map pack. You won’t. Schema markup doesn’t rank a business by itself, and Google has never said it does. What it does is quieter and still worth an afternoon. It removes guesswork about who you are, where you are and when you’re open.</p>
<p><b>The short answer:</b> local business schema markup is a block of JSON-LD code on your website that tells Google your business type, name, address, phone and hours in a format machines read without guessing. Google requires only name and address for LocalBusiness markup, and recommends properties like telephone, url, geo, openingHoursSpecification and priceRange.</p>
<p>This guide is for Houston and The Woodlands owners and the people who build their sites. It covers which type to pick, the properties Google wants, a complete example you can adapt, what service-area businesses should do, the review rules that trip people up, what happened to FAQ rich results in 2026, and how to test your work.</p>
<!--fig:numbers-->"""),

            ("What does local business schema actually do?", f"""<p>Structured data is a standard way to label facts on a page. {SRC['sdintro']} says Google uses it to understand page content and to make pages eligible for certain search features, and that it recommends JSON-LD, a script block that sits in the page code and doesn’t change what visitors see.</p>
<p>For a Houston business, that matters more than it sounds. This metro has dozens of companies with near-identical names (count the “Woodlands” and “Champion” and “Lone Star” plumbers sometime), suite numbers that change when a center is re-addressed, and owners who move from Spring to The Woodlands without updating every page. Markup is one more place where the correct version is written down plainly.</p>
<p>For a local business, that means your website and your Google Business Profile can tell the same story in two formats Google trusts. Your Business Profile is still what drives the map pack (our guide to your {L('/blog/google-business-profile-number-one-asset/', 'Google Business Profile')} covers that). Schema backs it up on the site you control.</p>
<p>There’s also an AI angle, and it needs honest framing. Search engines and AI tools pull business facts from many places. Clean, consistent markup makes your facts easier to read correctly. Nobody has shown that schema alone gets a business cited in ChatGPT or Google’s AI Overviews, and we wouldn’t promise it. We cover what does help in our posts on {L('/blog/ai-overviews-local-search-houston/', 'AI Overviews and local search in Houston')} and {L('/blog/show-up-in-chatgpt-ai-search-aeo/', 'showing up in ChatGPT')}.</p>
<!--fig:roles-->"""),

            ("Which LocalBusiness subtype should you use?", f"""<p>{SRC['lbdoc']} tells you to use the most specific LocalBusiness subtype that fits. schema.org has a long tree of them; {SRC['schemaorg']} lists the full set. Pick the one that describes what you do, not a broad parent type. If nothing fits exactly, use the closest parent (HomeAndConstructionBusiness for a trade without its own type, for example) rather than inventing a type.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>If you’re a…</th><th>Use this @type</th><th>Parent type</th></tr></thead>
<tbody>
<tr><td>AC and heating company</td><td>HVACBusiness</td><td>HomeAndConstructionBusiness</td></tr>
<tr><td>Plumber</td><td>Plumber</td><td>HomeAndConstructionBusiness</td></tr>
<tr><td>Electrician</td><td>Electrician</td><td>HomeAndConstructionBusiness</td></tr>
<tr><td>Roofer</td><td>RoofingContractor</td><td>HomeAndConstructionBusiness</td></tr>
<tr><td>General contractor or remodeler</td><td>GeneralContractor</td><td>HomeAndConstructionBusiness</td></tr>
<tr><td>Dentist or dental practice</td><td>Dentist</td><td>MedicalBusiness</td></tr>
<tr><td>Restaurant</td><td>Restaurant</td><td>FoodEstablishment</td></tr>
<tr><td>Auto repair shop</td><td>AutoRepair</td><td>AutomotiveBusiness</td></tr>
<tr><td>Hair salon or barbershop</td><td>HairSalon</td><td>HealthAndBeautyBusiness</td></tr>
<tr><td>Gym or fitness studio</td><td>ExerciseGym</td><td>SportsActivityLocation</td></tr>
<tr><td>Law firm</td><td>LegalService (or Attorney)</td><td>LocalBusiness</td></tr>
<tr><td>Real estate agent or brokerage</td><td>RealEstateAgent</td><td>LocalBusiness</td></tr>
</tbody></table></div>
<p>If you run two businesses from one place, like a restaurant with a bar or a dealership with a service center, Google’s docs support a department property for the second one. Most small businesses won’t need it.</p>"""),

            ("Required and recommended properties, per Google", f"""<p>Google’s list is short. Two properties are required for local business rich result eligibility: <b>name</b> and <b>address</b>. The rest are recommended, which in practice means “add them if they’re true.”</p>
<!--fig:props-->
<p>A few details people get wrong:</p>
<ul>
<li><b>address</b> is a PostalAddress object with separate streetAddress, addressLocality, addressRegion, postalCode and addressCountry fields. Write it exactly as it appears on your Business Profile, suite number included.</li>
<li><b>geo</b> takes latitude and longitude, and Google asks for at least five decimal places. Drop a pin on your front door in Google Maps and copy the coordinates. In a big strip center on FM 1960 or a Market Street storefront, the difference between the building and the parking lot matters.</li>
<li><b>telephone</b> should include the country and area code, like +1-281-555-0142. Use your main number, the same one on your Business Profile, not a tracking number that changes.</li>
<li><b>openingHoursSpecification</b> uses 24-hour times and lists days. If you close early on Saturday, give Saturday its own entry.</li>
<li><b>priceRange</b> is a short text value. Google’s docs say to keep it under 100 characters; most businesses use something like "$$".</li>
<li><b>review</b> and <b>aggregateRating</b> are on the list, but read the self-serving rule below before you touch them.</li>
</ul>
<p>Beyond Google’s list, schema.org properties like <b>image</b>, <b>sameAs</b> (links to your Facebook, Yelp and other official profiles), <b>areaServed</b> and <b>@id</b> (a stable identifier for your business) are useful for consistency even when they don’t power a visible feature.</p>"""),

            ("A JSON-LD example for a Houston-area business", f"""<p>Below is a complete example for a fictional AC company in The Woodlands. Swap in your real details. Everything in it should match what’s visible on the page and on your Business Profile.</p>
{PRE}{JSONLD}{PRE_END}
<p>Where it goes: on the page that represents the location, which for a single-location business is usually the homepage or contact page. Multi-location businesses should put one block per location on each location page, each with its own address, phone, hours and @id. Our guide to {L('/blog/multi-location-local-seo-houston-franchises/', 'multi-location local SEO')} covers how to structure those pages.</p>
<p>How it gets there: on WordPress, SEO plugins like Yoast and Rank Math can generate local markup, though their default types are often too generic, so check the @type. On Squarespace or Wix, add the script through the site’s code injection or custom code settings. On a custom site, your developer adds it to the page template. Either way, there should be one LocalBusiness block per location, not three conflicting ones from a theme, a plugin and a leftover widget.</p>"""),

            ("Service-area businesses: what to do when you hide your address", f"""<p>A lot of Houston businesses don’t have a storefront. Plumbers, roofers, pool services, mobile detailers, house cleaners. {SRC['gbpguide']} say that if customers don’t visit your location, you should hide your address on your Business Profile and set service areas instead.</p>
<p>That creates a real question for schema, because Google’s LocalBusiness markup requires an address. Here’s how we handle it:</p>
<ul>
<li><b>If your address is already public on your site</b> (in the footer, on invoices, on your state registration), mark it up as normal. Hiding it on Google Maps doesn’t make it secret.</li>
<li><b>If you work from home and don’t want the street shown</b>, use a PostalAddress with just the city, state and ZIP, matching what you show on the site. You may lose eligibility for some local features, but you aren’t publishing your home address.</li>
<li><b>Either way</b>, add areaServed with the cities you actually cover, and keep that list consistent with your Business Profile service areas and your service-area pages.</li>
</ul>
<!--fig:area-->
<p>Don’t list a virtual office or a UPS Store box as your street address to look local in Katy or Sugar Land. Google’s profile guidelines don’t allow it, and putting it in your markup just repeats the problem in code.</p>"""),

            ("Can you add review stars with schema? The self-serving rule", f"""<p>This is where most local schema goes wrong. Since 2019, Google hasn’t shown review stars for LocalBusiness and Organization markup when the reviews are about the business and sit on that business’s own site. {SRC['selfserving']} calls these “self-serving” reviews. So the testimonials page on your HVAC site, marked up with a 4.9 aggregateRating, won’t earn stars in search, no matter how real the reviews are.</p>
<p>Two newer changes matter in 2026. On July 24, 2026, Google added a review snippet guideline against fake or undisclosed incentivized reviews on your page or in your markup, per {SRC['reviewrule']}. Reviews given for a discount, gift card or freebie need clear disclosure. And {SRC['healthrev']} reported that Schema App saw review snippets on healthcare pages drop from late May 2026, which matters for dental and medical practices in The Woodlands and Houston that were counting on them.</p>
<p>Our advice: keep real testimonials on your site for people to read, don’t mark them up as LocalBusiness ratings, and put your effort into Google reviews, which show in the map pack. Our {L('/blog/complete-guide-google-reviews/', 'guide to Google reviews')} and our post on the {L('/blog/fake-reviews-rule-local-businesses/', 'FTC’s fake reviews rule')} cover how to ask for them within the rules.</p>"""),

            ("Are FAQ rich results still worth adding in 2026?", f"""<p>Not for the rich result. Google stopped showing FAQ rich results in Search on May 7, 2026, per {SRC['faqend']}. Google said it would drop the FAQ search appearance, the Search Console report and Rich Results Test support in June 2026, and remove FAQ support from the Search Console API in August 2026. FAQ results had already been limited to well-known government and health sites since 2023, so most local businesses lost nothing new.</p>
<p>John Mueller said sites don’t need to change anything, and those using the markup only for Search can remove it if they want. We leave existing FAQPage markup in place on client sites unless it’s broken; it does no harm. We don’t add new FAQ markup expecting a search feature.</p>
<p>The FAQ content itself is still worth writing. Real questions with direct answers help visitors, and they’re the kind of text that AI Overviews and chat tools quote. That’s a content decision, not a markup one.</p>"""),

            ("How to test local business schema with the Rich Results Test", f"""<p>Test every time you change markup or redesign the site. It takes five minutes.</p>
<!--fig:test-->
<p>Use the smartphone setting when the test asks, since Google crawls with a mobile user agent and most Houston searches for local services happen on phones anyway.</p>
<p>Two tools, two jobs. {SRC['rrt']} tells you whether Google can read the markup and whether the page is eligible for Google’s supported features. {SRC['smv']} checks the markup against all of schema.org, including properties Google doesn’t use for display, like areaServed. Use the Rich Results Test first, then the validator for a full check.</p>
<p>Then look at the result like a skeptic. Does the address match your Business Profile character for character? Are the hours right, including that early Saturday close? Is there only one LocalBusiness item, or did a theme add a second one with your old phone number? We find that duplicate more often than any outright error.</p>"""),

            ("Mistakes we see in Houston websites’ schema", f"""<p>Most broken local markup we audit on Houston and The Woodlands sites isn’t a syntax error. It’s stale or contradictory information that nobody noticed.</p>
<!--fig:mistakes-->
<p>Fix those, and schema becomes what it should be: a quiet, accurate record that supports your Business Profile, your location pages and your links. It pairs well with the work in our guide to {L('/blog/local-link-building-houston/', 'local link building')}.</p>"""),

            ("A first-month plan for local schema", f"""<p>If you’re doing this yourself, here’s how we’d spend four weeks.</p>
<ul>
<li><b>Week 1:</b> Write down your exact name, address, phone, hours and categories from your Business Profile. That’s the source of truth.</li>
<li><b>Week 2:</b> Run your homepage and contact page through the Rich Results Test and the Schema Markup Validator. List every LocalBusiness or Organization item found and what it says.</li>
<li><b>Week 3:</b> Remove duplicates, pick the right subtype, fix the details, and add geo, hours and areaServed. Remove any self-serving aggregateRating.</li>
<li><b>Week 4:</b> Retest, then set a reminder to check again after any change to hours, phone, address or site platform. Holiday hours and hurricane closures belong on your Business Profile; regular hours belong in the markup. When a storm closes you for three days, don’t rewrite your schema; update Google, Apple and Bing and leave the code alone.</li>
</ul>
<!--fig:effort-->
<p>If you’d rather hand it off, schema, location pages and technical fixes are part of our {L('/services/web-design-seo-pr/', 'web design and SEO work')}. Tell us about your business and goals, and a senior strategist will build a custom plan. <a href="/contact/">Get in touch</a> whenever you’re ready.</p>"""),
        ],
        "faq": [
            ("Does schema markup help local SEO rankings?",
             "Not directly, as far as Google has said. Structured data helps Google understand your page and can make it eligible for certain search features, but Google doesn’t describe it as a ranking boost. For local businesses its value is accuracy: your website confirms the same name, address, phone and hours as your Business Profile. Reviews, relevance, distance and links do far more for map pack rankings."),
            ("Where do I put LocalBusiness schema on my website?",
             "Put it on the page that represents the location. For a single-location business, that’s usually the homepage or the contact page. Multi-location businesses should add one block to each location page with that location’s address, phone and hours. Use JSON-LD in the page code, and make sure only one LocalBusiness item describes each location so a theme or plugin isn’t adding a conflicting second one."),
            ("Can I add star ratings to my website with review schema?",
             "Not for your own business. Google treats reviews of a business placed on that business’s own website as self-serving and doesn’t show stars for them under LocalBusiness or Organization markup. You can still display testimonials for visitors. To get stars in front of searchers, focus on Google reviews, which appear on your Business Profile and in the map pack, and follow the July 2026 rule on disclosing incentives."),
            ("Should a service-area business include its address in schema?",
             "Google’s LocalBusiness markup requires an address. If your street address is already public on your site, mark it up normally. If you work from home and hide your address on your Business Profile, you can use just city, state and ZIP to match what your site shows. Add an areaServed list with the cities you cover, such as Spring, Conroe or Katy, matching your profile’s service areas."),
            ("Is the Rich Results Test the same as the Schema Markup Validator?",
             "No. Google’s Rich Results Test checks whether Google can read your markup and whether the page qualifies for Google’s supported search features. The Schema Markup Validator, run by schema.org, checks markup against the full schema.org vocabulary, including properties Google doesn’t display. Run the Rich Results Test first to catch errors that matter for Google, then the validator to confirm everything else is well formed."),
        ],
        "figures": {
            "numbers": {
                "type": "stats",
                "title": "Local schema rules, as of late 2026",
                "stats": [["2", "required properties: name and address"], ["10", "properties Google recommends for LocalBusiness"], ["May 7", "2026: FAQ rich results stopped showing"], ["Jul 24", "2026: rule against undisclosed incentivized reviews"]],
                "note": "Sources: Google Search Central docs; Search Engine Roundtable",
                "alt": "Stats on local business schema markup rules for Houston businesses, including required properties and 2026 changes",
                "caption": f"Property counts from {SRC['lbdoc']}.",
            },
            "roles": {
                "type": "compare",
                "title": "What schema does and doesn’t do",
                "left": {"title": "What it won’t do", "items": ["Put you in the map pack by itself", "Replace your Business Profile", "Show stars for your own reviews", "Bring back FAQ rich results", "Guarantee AI tools cite you"]},
                "right": {"title": "What it does", "items": ["Labels your name, address and hours", "Confirms your Business Profile facts", "Makes pages eligible for some features", "Reduces confusion between locations", "Gives machines one clear record"]},
                "alt": "Comparison of what local business schema markup does and does not do for Houston and The Woodlands businesses",
                "caption": "Treat schema as accuracy insurance, not a ranking trick.",
            },
            "props": {
                "type": "checklist",
                "title": "Google’s LocalBusiness properties",
                "sub": "Required first, then recommended",
                "items": ["name (required)", "address as PostalAddress (required)", "telephone, with country and area code", "url of the location page", "geo, five or more decimal places", "openingHoursSpecification", "priceRange, under 100 characters", "aggregateRating and review (not self-serving)", "menu and servesCuisine (restaurants)", "department (for a second business inside)"],
                "alt": "Checklist of required and recommended LocalBusiness schema properties for Houston and The Woodlands business websites",
                "caption": f"From {SRC['lbdoc']}.",
            },
            "area": {
                "type": "map",
                "title": "areaServed for a service-area business",
                "sub": "A fictional AC company based in The Woodlands",
                "highlight": ["The Woodlands", "Spring", "Conroe", "Tomball", "Magnolia", "Shenandoah"],
                "note": "Illustrative example",
                "alt": "Map of areaServed cities in local business schema for a service-area business in The Woodlands, Spring, Conroe and Tomball near Houston",
                "caption": "The cities in your markup should match your Business Profile service areas and your service-area pages.",
            },
            "test": {
                "type": "steps",
                "title": "Testing your markup in five minutes",
                "steps": [["Open the Rich Results Test", "Go to search.google.com/test/rich-results and enter the page URL, or paste the code."], ["Check what Google found", "Look for a local business item and note any errors or warnings."], ["Open each item", "Compare name, address, phone and hours with your Business Profile."], ["Run the Schema Markup Validator", "Paste the same URL at validator.schema.org to check areaServed, sameAs and the rest."], ["Request indexing if you fixed something", "In Search Console, use URL Inspection on the page and request indexing."]],
                "alt": "Steps to test local business schema markup with Google's Rich Results Test for Houston and The Woodlands websites",
                "caption": "Retest after every redesign, platform change or new location.",
            },
            "mistakes": {
                "type": "checklist",
                "title": "Schema mistakes we find most",
                "sub": "On Houston and The Woodlands business sites",
                "items": ["Two LocalBusiness blocks with different phone numbers", "Generic LocalBusiness type when a subtype exists", "Old address from before a move", "Hours that don’t match the Business Profile", "Self-serving aggregateRating on every page", "Call-tracking number instead of the main line", "Virtual office listed as the street address", "Markup on the homepage describing every location"],
                "alt": "Checklist of common local business schema markup mistakes on Houston and The Woodlands websites",
                "caption": "Most of these come from a theme or plugin nobody checked after launch.",
            },
            "effort": {
                "type": "bars",
                "title": "Time to fix common schema problems",
                "sub": "Hours for someone comfortable editing a website",
                "items": [["Remove a duplicate block", 1, "~1 hr"], ["Switch to the right subtype", 0.5, "~30 min"], ["Add geo, hours, areaServed", 1, "~1 hr"], ["Location pages, 5 locations", 5, "4-6 hrs"], ["Test and request indexing", 0.5, "~30 min"]],
                "highlight": [3],
                "note": "Illustrative example",
                "alt": "Bar chart of time needed to fix local business schema markup problems for a Houston business website",
                "caption": "Small jobs, mostly. Multi-location sites take longer because each page needs its own block.",
            },
        },
    },

    # ------------------------------------------------------------------ post 3: Apple Business and Bing Places
    {
        "slug": "apple-business-connect-bing-places-houston",
        "title": "Apple Business Connect and Bing Places: The Listings Houston Businesses Forget",
        "seo_title": "Apple Business Connect & Bing Places for Houston",
        "desc": "How Houston and The Woodlands businesses set up Apple Business (formerly Business Connect) and Bing Places: menu paths, Showcases, Google import and AI tools.",
        "category": "Local marketing",
        "icons": ["Google Business Profile", "Microsoft Ads", "Google"],
        "art": "b2",
        "hero": "pins",
        "hero_alt": "Illustration of map pins for Apple Business Connect and Bing Places listings for Houston businesses",
        "related": ["google-business-profile-number-one-asset", "are-microsoft-ads-worth-it-small-business", "show-up-in-chatgpt-ai-search-aeo"],
        "sections": [
            (None, f"""<p>56.7%. That’s the share of U.S. mobile operating system usage that came from iOS in November 2026, by {SRC['statcounter']}’s count. Nobody publishes a reliable Texas-only figure, so we won’t make one up, but the national number is enough to make the point. More than half the phones searching for you run Apple Maps by default, and plenty of Houston businesses have never looked at their Apple listing.</p>
<p><b>The short answer:</b> Apple Business, the free tool that replaced Apple Business Connect in April 2026, controls how your business appears in Apple Maps and across Apple’s apps. Bing Places for Business, now at bing.com/forbusiness, controls Bing and Bing Maps, and Bing powers Microsoft Copilot’s web answers. Both are free, and both take about an hour if your Google profile is clean.</p>
<!--fig:numbers-->
<p>This is a setup guide. It covers what changed at Apple this year, the exact menu paths for claiming and verifying, what to put in Showcases, how to import into Bing from Google, and what we can and can’t verify about AI tools using this data.</p>"""),

            ("Does a Houston business really need Apple and Bing listings?", f"""<p>If you have to pick one listing, it’s Google, and it isn’t close. But this isn’t really a choice. Your business already has an Apple Maps listing and a Bing listing whether you claimed them or not. Both platforms build listings from their own data and partners. The only question is whether someone at your company controls what they say.</p>
<p>Think about who uses them. iPhone owners who tap an address in a text or ask Siri for directions land in Apple Maps without choosing it. Many CarPlay drivers on the Grand Parkway or 59 use Apple Maps by default too. Bing is the default search engine in Microsoft Edge and on a lot of office PCs, which matters for B2B companies in the Energy Corridor or Greenspoint whose buyers search from work. And Copilot answers with Bing data.</p>
<p>In accounts we’ve reviewed, the unclaimed versions tend to have an old phone number, missing hours or a pin a building off. None of that shows up in your Google reports. It just shows up as calls you never got. For a Houston or The Woodlands business that spends real money on Google Ads and SEO, an hour to close that gap is cheap.</p>"""),

            ("What happened to Apple Business Connect?", f"""<p>Apple folded it into a bigger product. Per {SRC['applebiz']}, Apple Business launched April 14, 2026, combining Apple Business Connect, Apple Business Essentials and Apple Business Manager into one free platform. Existing Business Connect data (claimed locations, place cards, photos) moved over automatically. If you claimed your listing years ago, it should still be there at business.apple.com.</p>
<p>The local marketing pieces work as before, with some additions. Per {SRC['applegrow']}, you can build a place card for each location, publish Showcases with deals and events, add custom action buttons for booking or ordering, show your logo in customers’ Mail app with branded mail, and see Insights on how people find and use your place card. Apple says claimed businesses get 30 percent more views. That’s Apple’s own number, so weigh it accordingly.</p>
<p>Why it matters beyond Maps: when Apple launched Business Connect, {SRC['abc2023']} said business details would show to more than a billion Apple users across Maps, Messages, Wallet, Siri and other apps. Someone asking Siri for “AC repair near me” from a car on I-45 north of Houston is getting Apple’s data, not Google’s.</p>"""),

            ("How do I set up Apple Business for my Houston location?", f"""<p>The process below uses the menu names in Apple’s current user guide. Budget 30 minutes of work and up to a week of waiting.</p>
<!--fig:applesteps-->
<p><b>1. Sign up and verify your organization.</b> Go to business.apple.com and choose <b>Sign up now</b>. Enter your legal business name, address and website (Apple says a website can speed verification). The person signing up must use a real name; a placeholder like “Office Manager” gets sent back. Then, per {SRC['appleorg']}, go to <b>Settings &gt; Organization</b>, select <b>Verify Now</b>, and submit two verification methods. Options include a D-U-N-S Number, an EIN, a domain TXT record, or official documents such as a business license, sales tax permit or utility bill. A Texas sales and use tax permit works well for retailers and restaurants. You have 60 days to finish, and review takes up to five business days.</p>
<p><b>2. Add or claim your location.</b> Per {SRC['appleloc']}, go to <b>Brands &gt; Locations</b>, choose <b>Add Location</b>, then <b>Add single location</b>. Type your business name. If Apple already has a listing, choose <b>locate</b> and select it. If not, add it as new.</p>
<p><b>3. Fix the pin.</b> Drag the map marker to your actual building and use Hybrid or Satellite map mode to find the entrance. This matters more here than people think. Apple Maps pins in large Houston strip centers, office parks along Sam Houston Parkway and new developments off the Grand Parkway are often off by a building or more in our experience.</p>
<p><b>4. Enter the basics.</b> Display name, primary category, open status, phone, website and hours. Match your Google Business Profile exactly.</p>
<p><b>5. Verify the location.</b> If your location already existed on Maps, you may get phone verification: Apple calls the number it has on file and you enter a four-digit code. If the location is managed by someone else (a former agency, an old owner), use <b>Request Transfer</b> under Status, explain why, and attach a business license or utility bill. Apple says transfers can take up to five business days.</p>"""),

            ("What to fill in on your Apple Maps place card", f"""<p>A claimed place card with only a name and phone is better than nothing, and not by much. Fill in everything that’s true.</p>
<!--fig:placecard-->
<p>Holiday and weather hours are where Houston businesses lose customers on Apple Maps. After Beryl, after the 2021 freeze, after every big storm, the businesses that updated Google but forgot Apple sent iPhone users to locked doors. Add Apple Business to the same checklist you use for Google during hurricane season; our {L('/blog/hurricane-season-marketing-playbook-houston-the-woodlands/', 'hurricane season playbook')} has the rest of that list.</p>
<p>If you move, update Apple the same week you update Google. Our post on {L('/blog/change-business-address-google-without-suspension/', 'changing your address on Google without a suspension')} covers the Google side, and the order of operations is the same.</p>"""),

            ("Showcases: what Houston businesses should put in them", f"""<p>Showcases are Apple’s version of Google Business Profile posts: a promotion, deal, event or new product shown on your place card, with a button that sends people to your site or app. Once a location is verified, Apple lets you add a showcase and Actions to it, and the user guide includes a page for checking showcase review status, so plan on Apple reviewing it before it goes live.</p>
<p>Good showcases are specific and timed. A few ideas that fit this region:</p>
<ul>
<li>An HVAC company in Spring: a pre-summer AC tune-up in April, before the first 95-degree week.</li>
<li>A plumber in Conroe: a freeze-prep visit in early December, with a link to book.</li>
<li>A restaurant in The Woodlands: a rodeo-season or Restaurant Weeks menu.</li>
<li>A pediatric dentist in Katy: back-to-school checkups in July.</li>
<li>A boutique in Kingwood: a Small Business Saturday event.</li>
</ul>
<p>Use a UTM tag on the showcase link (for example ?utm_source=apple&amp;utm_medium=maps&amp;utm_campaign=showcase) so the visits show up separately in Google Analytics. Do the same on your place card’s website link with utm_campaign=placecard.</p>"""),

            ("Should you run Apple Maps ads?", f"""<p>Maybe later. Apple Maps ads went on sale in the U.S. and Canada in August 2026, per {SRC['mapsads']}. Businesses with five or fewer locations buy them inside Apple Business; larger advertisers are sent to the Apple Ads platform. {SRC['applegrow']} mentions a $150 credit for eligible new customers.</p>
<p>Our view: get the place card right first, because ads point to it. A Maps ad that sends people to a listing with wrong hours and three photos is money spent advertising the problem. Once the listing is solid and you know how many calls and direction requests it already drives (Insights shows that), a small test in one ZIP code makes sense. It’s new enough that we wouldn’t move budget out of Google until you have your own numbers.</p>"""),

            ("How to set up Bing Places for Business and import from Google", f"""<p>Bing Places moved in October 2025. Per {SRC['bingblog']}, the business tools now live at bing.com/forbusiness instead of bingplaces.com, existing listings migrated automatically, and the Google Business Profile import was rebuilt to carry over name, hours and contact details more reliably. {SRC['ppcland']} reported that Google imports come with instant verification.</p>
<!--fig:bingsteps-->
<p>Importing is the fastest route for a business with a verified Google profile. After it runs, check the listing by hand. Categories don’t always translate one to one, and photos and descriptions sometimes come across thin. And don’t assume later Google edits will flow to Bing on their own. When you change hours or a phone number, update both and check both.</p>
<p>If you’re not verified on Google, or the import fails, add or claim the listing directly and use the verification options Bing offers for your listing. Mailed codes can be slow. Start early if you’re opening a new location in Cypress or Magnolia ahead of a grand opening.</p>
<p>If you also want to advertise on Bing, that’s a separate decision. Our post on whether {L('/blog/are-microsoft-ads-worth-it-small-business/', 'Microsoft Ads are worth it for a small business')} has real search share numbers and when it pays off.</p>"""),

            ("Does ChatGPT use Bing Places data?", f"""<p>Some of this we can verify and some we can’t, so we’ll keep the two apart.</p>
<p><b>Microsoft Copilot:</b> yes, Bing is the engine. {SRC['copilot']} says Copilot sends generated search queries to the Bing search service to ground its answers in web data. If Bing has your business wrong, Copilot can repeat it.</p>
<p><b>ChatGPT:</b> less clear. {SRC['chatgptlocal']} found that ChatGPT’s local answers leaned heavily on Bing’s web index, but that ChatGPT didn’t appear to see the profile data businesses manage in Bing Places. Separately, {SRC['chatgptpanel']} reported in December 2025 that ChatGPT added local business panels, with data sources OpenAI hasn’t spelled out; some observers saw them mirror Google Business Profile changes. OpenAI changes these systems often, so treat any firm claim about ChatGPT’s local data with suspicion, including from us.</p>
<p>The practical answer doesn’t change. Claim Bing Places for Bing and Copilot. For ChatGPT, make sure your website, Google profile, Apple listing, Bing listing, Yelp and chamber listings all say the same thing. Our guide to {L('/blog/show-up-in-chatgpt-ai-search-aeo/', 'showing up in ChatGPT and AI search')} covers the rest, and our {L('/blog/local-business-schema-markup-guide/', 'local business schema guide')} covers the markup side of consistency.</p>"""),

            ("Google vs. Apple vs. Bing: what each listing controls", f"""<p>Google is still the big one, and nothing here replaces your {L('/blog/google-business-profile-number-one-asset/', 'Google Business Profile')}. But each platform runs its own map, and none of them reads the others’ data directly.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th></th><th>Google Business Profile</th><th>Apple Business</th><th>Bing Places</th></tr></thead>
<tbody>
<tr><td>Where it shows</td><td>Google Search, Google Maps</td><td>Apple Maps, Siri, Wallet, Mail</td><td>Bing, Bing Maps; Copilot via Bing search</td></tr>
<tr><td>Where to manage it</td><td>business.google.com</td><td>business.apple.com</td><td>bing.com/forbusiness</td></tr>
<tr><td>Cost</td><td>Free</td><td>Free (ads optional)</td><td>Free</td></tr>
<tr><td>Verification</td><td>Video, phone, email or mail, varies</td><td>Organization (two methods), then location</td><td>Instant via Google import, or Bing’s own options</td></tr>
<tr><td>Promotions</td><td>Posts and offers</td><td>Showcases</td><td>Fewer options than Google</td></tr>
<tr><td>Ads on the map</td><td>Yes, through Google Ads</td><td>Yes, since August 2026</td><td>Yes, through Microsoft Ads</td></tr>
<tr><td>How often to check</td><td>Weekly</td><td>Monthly, and after any change</td><td>Monthly, and after any change</td></tr>
</tbody></table></div>
<!--fig:where-->"""),

            ("Mistakes we see, and what to track", f"""<p>The same handful of problems shows up on most Apple and Bing listings we review for businesses across Houston, from The Woodlands down to Pearland.</p>
<!--fig:mistakes-->
<p>What to track: in Apple Business, check Insights monthly for searches, place card views, calls, website taps and direction requests. In Bing Places, check the dashboard for views and actions. In Google Analytics 4, look at your UTM-tagged visits under <b>Reports &gt; Acquisition &gt; Traffic acquisition</b>. If you take calls, ask new customers how they found you and add “Apple Maps” and “Bing” as options on the intake form. The numbers will be smaller than Google’s. They’re still customers you weren’t counting.</p>"""),

            ("Your first month on Apple and Bing", f"""<p>Week one, sign up for Apple Business and submit organization verification, since that’s the slow part. Week two, claim and import into Bing Places from Google, then fix categories and photos. Week three, once Apple approves, claim your location, fix the pin and fill in the place card. Week four, publish one showcase tied to the season and add both listings to your monthly and storm-season checklists. For the full list of listings worth claiming, see our {L('/blog/local-seo-checklist-the-woodlands/', 'local SEO checklist for The Woodlands')}.</p>
<!--fig:time-->
<p>If you’d like a team to handle every listing, along with the search campaigns that send people to them, that’s part of our {L('/services/search-marketing/', 'search marketing work')}. Tell us about your business and goals, and a senior strategist will build a custom plan. <a href="/contact/">Get in touch</a> when it suits you.</p>"""),
        ],
        "faq": [
            ("Is Apple Business Connect still available?",
             "Not as a separate product. Apple replaced Apple Business Connect with Apple Business on April 14, 2026, combining it with Apple Business Essentials and Apple Business Manager. Existing claimed locations, place cards and photos moved over automatically. You manage your Apple Maps listing at business.apple.com, and the core platform is still free. Apple Maps ads, launched in the U.S. and Canada in August 2026, are optional and paid."),
            ("How long does Apple Business verification take?",
             "Apple says organization verification takes up to five business days, sometimes longer when volume is high, and you have 60 days after signing up to complete it. You need two verification methods, such as an EIN, a D-U-N-S Number, a domain TXT record or a business document like a sales tax permit. Location verification can be quicker if Apple offers phone verification for an existing listing."),
            ("Can I import my Google Business Profile into Bing Places?",
             "Yes. Bing Places for Business, now at bing.com/forbusiness, has an import option for Google Business Profile that carries over your name, hours and contact details. Reports on the October 2025 relaunch say imported listings get instant verification. After importing, review categories, photos and descriptions by hand, and update Bing yourself whenever you change something on Google rather than assuming it syncs."),
            ("Why is my business in the wrong spot on Apple Maps?",
             "Apple places pins from its own data, which can lag behind new construction or misread large shopping centers and office parks. Claim your location in Apple Business, then drag the marker to your actual entrance using Hybrid or Satellite view before saving. If someone else manages the listing, use Request Transfer with a business license or utility bill. Changes go through Apple review before they appear."),
            ("Do Siri and Apple Maps use Google reviews?",
             "No. Apple Maps doesn’t pull your Google reviews or your Google Business Profile details. Apple uses its own data, the information you provide in Apple Business, and its own ratings and partner sources. That’s why a business can look perfect on Google and outdated on an iPhone. Claiming your Apple listing is the only reliable way to control what Siri and Apple Maps tell people about you."),
        ],
        "figures": {
            "numbers": {
                "type": "stats",
                "title": "Why the other two listings matter",
                "stats": [["56.7%", "of U.S. mobile OS usage was iOS, Nov. 2026"], ["Apr 14", "2026: Apple Business replaced Business Connect"], ["$0", "to claim Apple and Bing listings"], ["Oct 3", "2025: Bing Places moved to bing.com"]],
                "note": "Sources: StatCounter, Apple Newsroom, PPC Land",
                "alt": "Stats on Apple Business Connect and Bing Places for Houston and The Woodlands businesses, including iPhone share",
                "caption": f"iOS share from {SRC['statcounter']}; Apple dates from {SRC['applebiz']}.",
            },
            "applesteps": {
                "type": "steps",
                "title": "Claiming your business on Apple Maps",
                "sub": "Menu names from Apple’s user guide",
                "steps": [["Sign up", "business.apple.com, then Sign up now, with your real name and business details."], ["Verify the organization", "Settings > Organization > Verify Now. Two methods, up to five business days."], ["Add or claim the location", "Brands > Locations > Add Location > Add single location."], ["Fix the pin", "Drag the marker to your entrance in Hybrid or Satellite view."], ["Verify the location", "Phone code if offered, or Request Transfer with documents."], ["Finish the place card", "Hours, photos, logo, payments, amenities, actions."]],
                "alt": "Steps to claim and verify an Apple Business listing on Apple Maps for a Houston or The Woodlands business",
                "caption": f"Paths from {SRC['appleloc']} and {SRC['appleorg']}.",
            },
            "placecard": {
                "type": "checklist",
                "title": "Apple place card fields to fill in",
                "sub": "Match your Google Business Profile exactly",
                "items": ["Display name and primary category", "Phone and website, with a UTM tag", "Regular hours", "Holiday and storm closures", "Photos of the storefront and work", "Logo", "Accepted payment types", "Amenities like parking and Wi-Fi", "About section", "Action buttons for booking or ordering"],
                "alt": "Checklist of Apple Maps place card fields for Houston and The Woodlands businesses using Apple Business",
                "caption": f"Fields from {SRC['applegrow']}.",
            },
            "bingsteps": {
                "type": "steps",
                "title": "Bing Places in four steps",
                "steps": [["Go to bing.com/forbusiness", "Sign in, or use your existing Bing Places login."], ["Import from Google Business Profile", "Authorize Google and pick the locations to bring over."], ["Review every field", "Check categories, hours, photos and description by hand."], ["Set a reminder", "Update Bing whenever you change Google. Don’t count on a sync."]],
                "alt": "Steps to set up Bing Places for Business by importing from Google Business Profile for a Houston business",
                "caption": f"Import details from {SRC['bingblog']}.",
            },
            "where": {
                "type": "map",
                "title": "Where map data goes stale fastest",
                "sub": "Fast-growing areas where we check Apple and Bing pins first",
                "highlight": ["Magnolia", "Conroe", "Tomball", "Cypress", "Katy", "Fulshear", "Montgomery", "New Caney"],
                "note": "Based on our experience, not a published dataset",
                "alt": "Map of fast-growing Houston suburbs like Magnolia, Conroe, Katy and Fulshear where Apple Maps and Bing listings need checking",
                "caption": "New roads and new centers along the Grand Parkway and 290 are where pins drift.",
            },
            "mistakes": {
                "type": "compare",
                "title": "Forgotten listing vs. maintained listing",
                "left": {"title": "What we usually find", "items": ["Unclaimed, built from old data", "Pin in the parking lot or next door", "Old phone number from a former agency", "No holiday or storm hours", "Two duplicate listings"]},
                "right": {"title": "What it should look like", "items": ["Claimed by the business, not a vendor", "Pin on the front door", "Same phone as Google and the website", "Updated with every Google change", "One listing per location"]},
                "alt": "Comparison of a neglected and a maintained Apple Maps or Bing Places listing for a Houston or The Woodlands business",
                "caption": "Have the business own both accounts and add your agency as a user.",
            },
            "time": {
                "type": "bars",
                "title": "Hands-on time to set up each listing",
                "sub": "For one location with a clean Google profile",
                "items": [["Apple organization signup", 20, "~20 min"], ["Apple location and place card", 40, "~40 min"], ["Apple showcase", 15, "~15 min"], ["Bing import and review", 20, "~20 min"]],
                "highlight": [1],
                "note": "Illustrative example; Apple verification review adds up to five business days of waiting",
                "alt": "Bar chart of setup time for Apple Business and Bing Places listings for a Houston or The Woodlands business",
                "caption": "About an hour and a half of work, spread over a week of waiting.",
            },
        },
    },
]
