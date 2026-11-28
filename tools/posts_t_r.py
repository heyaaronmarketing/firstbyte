"""Refresh batch (module t_r): three existing thin posts rewritten in place, same slugs.

The three posts are related, so each targets a different search intent:
1. blogging-for-local-seo: "does blogging help local SEO / is blogging still worth it in 2026" (verdict +
   what to write, how often, blog post vs service page, AI writing, how to measure, 90 days).
2. content-marketing-service-businesses: "content marketing for service businesses / how to do content
   marketing for a small service business" (step-by-step question-bank system: collecting questions, buying
   stages, formats a crew can sustain, repurposing, using content in sales, cost, measurement).
3. email-marketing-basics: "email marketing basics for small business / how to start email marketing"
   (starter guide: platform, domain authentication, legal list building, three automations, what to send and
   how often in Houston, which numbers matter, mistakes, first 30 days).

Research:
- Ahrefs search traffic study (14 billion pages in Content Explorer): 96.55% of pages get no Google organic
  traffic; 1.94% get 1-10 visits a month; main reasons are no search demand, no backlinks, intent mismatch.
- Google blog, March 2024 core update and spam policies: aimed to cut low-quality, unoriginal content by 40%;
  after rollout (April 19, 2024) Google said 45% less; scaled content abuse policy now covers mass-produced
  content "whether automation, humans or a combination are involved".
- Google Search Central: Google Search's guidance about AI-generated content (Feb 2023); Creating helpful,
  reliable, people-first content.
- Google Business Profile help, How to improve your local ranking: relevance, distance, prominence; prominence
  draws on how many websites link to the business and how many reviews it has.
- Pew Research Center (July 22, 2025): 18% of ~68,900 searches produced an AI summary; users clicked a
  traditional result on 8% of visits with an AI summary vs 15% without; ~1% clicked a link inside the summary;
  26% ended browsing after a page with a summary vs 16%.
- The Woodlands Township Covenant Administration, Permitting Process: prior written approval of the Residential
  Design Review Committee for structures and improvements (pools, patio covers, outdoor kitchens, etc.).
- Texas Tribune (July 11, 2024): Hurricane Beryl caused 2.26 million power outages in the CenterPoint area.
- YouTube Official Blog (Oct 3, 2024): Shorts up to 3 minutes from Oct 15, 2024.
- Search Engine Roundtable (Dec 2025): Google removed public Q&A on Business Profiles, replaced by the AI
  "Ask" feature in Maps.
- Pew Research Center, Americans' Social Media Use 2025: YouTube used by 84% of US adults.
- Google Workspace Admin Help, Email sender guidelines FAQ: bulk senders (5,000+ a day to Gmail) need SPF,
  DKIM, DMARC, one-click unsubscribe; spam rate under 0.1%, never 0.3%; enforcement ramped up November 2025
  with temporary and permanent rejections.
- Microsoft support, NDR 550 5.7.515: high-volume senders (5,000+ to Outlook.com consumer domains) must pass
  SPF and DKIM and publish/pass DMARC.
- Mailchimp Free plan page: 250 contacts, 500 sends a month, 250 a day.
- Mailchimp email marketing benchmarks (data last updated Dec 2023): 35.63% open, 2.62% click, 0.22% unsub.
- Mailchimp Apple privacy FAQ: Apple Mail preloads pixels so opens are inflated; clicks unaffected.
- FTC CAN-SPAM Act compliance guide (applies to B2B, opt-outs within 10 business days, physical address);
  Federal Register Jan 17, 2025: FTC Act 5(m)(1)(A) civil penalty adjusted to $53,088.
Blocked during research (not used): ftc.gov fetch (cited from search result + YSU mirror of the guide),
govinfo US Code 7704, TDLR rule 75.71 text, Microsoft Tech Community post.
Competitor/PAA phrasing read for "is blogging good for local seo", "does blogging help seo 2026", "how often
should a small business blog", "content marketing for service businesses", "content marketing for small
service business ideas", "email marketing basics", "how to start email marketing for small business".
"""

A = lambda url, name: f'<a href="{url}" target="_blank" rel="noopener">{name}</a>'  # noqa: E731

SRC = {
    # blogging post
    "ahrefs": A("https://ahrefs.com/blog/search-traffic-study/", "Ahrefs’ study of about 14 billion pages"),
    "mar24": A("https://blog.google/products/search/google-search-update-march-2024/", "Google’s March 2024 update announcement"),
    "aiguide": A("https://developers.google.com/search/blog/2023/02/google-search-and-ai-content", "Google’s guidance on AI-generated content"),
    "helpful": A("https://developers.google.com/search/docs/fundamentals/creating-helpful-content", "people-first content guidance"),
    "localrank": A("https://support.google.com/business/answer/7091?hl=en", "Google’s own local ranking help page"),
    "pew_ai": A("https://www.pewresearch.org/short-reads/2025/07/22/google-users-are-less-likely-to-click-on-links-when-an-ai-summary-appears-in-the-results/", "Pew Research Center’s 2025 study of Google searches"),
    "township": A("https://www.thewoodlandstownship-tx.gov/Departments/Covenant-Administration/Permitting-Process", "The Woodlands Township’s permitting page"),
    "beryl": A("https://texastribune.org/2024/07/11/centerpoint-power-restore-texas-houston-when-why-timeline", "the Texas Tribune"),
    # content post
    "shorts": A("https://blog.youtube/news-and-events/tall-updates-coming-to-shorts/", "YouTube raised the Shorts limit to three minutes"),
    "pew_sm": A("https://www.pewresearch.org/internet/2025/11/20/americans-social-media-use-2025/", "Pew Research Center’s 2025 survey"),
    "qa": A("https://www.seroundtable.com/google-maps-qa-feature-ask-40594.html", "Search Engine Roundtable"),
    # email post
    "gmail": A("https://support.google.com/a/answer/14229414", "Google’s email sender guidelines"),
    "msft": A("https://support.microsoft.com/en-US/Outlook/fix-ndr-error-550-5-7-515-in-outlook-com", "Microsoft’s high-volume sender rules"),
    "mcfree": A("https://mailchimp.com/pricing/free/", "Mailchimp’s free plan"),
    "mcbench": A("https://mailchimp.com/resources/email-marketing-benchmarks/", "Mailchimp’s published benchmarks"),
    "mpp": A("https://mailchimp.com/help/apple-privacy-faq/", "Mailchimp’s Apple privacy FAQ"),
    "canspam": A("https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business", "FTC’s CAN-SPAM compliance guide"),
    "penalty": A("https://www.federalregister.gov/documents/2025/01/17/2025-01361/adjustments-to-civil-penalty-amounts", "2025 inflation adjustment"),
}

BLOG = "/blog/blogging-for-local-seo/"
CONTENT = "/blog/content-marketing-service-businesses/"
EMAIL = "/blog/email-marketing-basics/"
L = lambda href, text: f'<a href="{href}">{text}</a>'  # noqa: E731

POSTS = [
    # ------------------------------------------------------------------ post 1: blogging for local SEO
    {
        "slug": "blogging-for-local-seo",
        "date": "2026-01-08",
        "modified": "2026-11-28",
        "title": "Blogging for Local SEO in 2026: Does It Still Work for Houston and The Woodlands Businesses?",
        "seo_title": "Blogging for Local SEO: Does It Still Work in 2026?",
        "desc": "Does blogging still help local SEO in 2026? What Houston and The Woodlands businesses should write, how often, what to skip, and how to tell it's working.",
        "category": "SEO & AI search",
        "icons": ["Google", "Search Console", "Google Analytics"],
        "art": "b2",
        "hero": "search",
        "hero_alt": "Illustration of a search bar for blogging and local SEO for Houston and The Woodlands businesses",
        "related": ["power-of-local-landing-pages", "ai-overviews-local-search-houston", "how-long-does-seo-take-houston-the-woodlands"],
        "sections": [
            (None, f"""<p><b>Short verdict: yes, but only the narrow kind.</b></p>
<p>Blogging still helps local SEO in 2026 when each post answers a question a nearby customer asks right before hiring: what it costs here, which option to pick, what the local rules are, when to book. Those posts rank, support your service pages and get quoted in AI answers. Generic tips posts mostly don't. Two good posts a month beats ten thin ones.</p>
<p>That's the whole answer for anyone skimming. The rest of this page is for the owner in Houston or The Woodlands who has paid for a blog before, watched it sit at zero visits, and wants to know whether to try again.</p>
<p>Picture two HVAC companies in Spring. One has 140 blog posts with titles like “5 Ways to Beat the Heat.” The other has 11: what a new system costs in Montgomery County, heat pump vs. gas furnace for a Houston winter, what to do when the AC freezes up, and a page on The Woodlands Township's rules for moving an outdoor unit. The second company gets the leads. We've seen versions of that split on a lot of local sites.</p>"""),

            ("Does blogging help local SEO, or just regular SEO?", f"""<p>Mostly regular SEO, with real side effects on local.</p>
<p>The map pack (the three businesses under the map) runs on your Google Business Profile. {SRC['localrank']} names three factors: relevance, distance and prominence. Prominence, it says, draws on how many websites link to your business and how many reviews you have. A blog post doesn't feed your profile directly. Nobody's post about attic insulation moves them from fifth to second in Maps by itself.</p>
<p>What a blog does is three quieter things.</p>
<ul>
<li><b>It ranks in the regular results under the map.</b> Long questions like “how much does it cost to replace a sewer line in Houston” usually show websites, and often an AI Overview, rather than a map.</li>
<li><b>It feeds your service pages.</b> A post on slab leak signs that links to your slab leak repair page tells Google what that page is about and sends it readers who are already worried.</li>
<li><b>It earns links you can't buy.</b> A clear post on, say, flood-damage drywall rules is the kind of thing a neighborhood newsletter, a realtor or a local reporter links to. Those links count toward prominence.</li>
</ul>
<!--fig:moves-->
<p>If your profile, reviews and service pages are a mess, fix those first. Our {L('/blog/rank-in-google-map-pack-houston/', 'map pack guide')} and the {L('/blog/google-business-profile-number-one-asset/', 'Google Business Profile guide')} cover that work, and it usually pays back faster than any blog.</p>"""),

            ("Why most small-business blogs get zero traffic", f"""<p>The honest starting point. {SRC['ahrefs']} found that 96.55% of them get no organic traffic from Google at all, and another 1.94% get between one and ten visits a month. The three reasons it gives are boring and familiar: nobody searches for the topic, the page has no links pointing to it, and the page doesn't match what searchers want.</p>
<p>Local blogs hit all three. A plumber writes “The History of Indoor Plumbing.” Nobody in Kingwood is searching for that, nobody will link to it, and the people who do search for it want Wikipedia.</p>
<p>Then Google tightened the screws. Its March 2024 core update was built to cut low-quality, unoriginal content in results, and when the rollout finished Google said searchers were seeing 45% less of it, per {SRC['mar24']}. The same announcement expanded the “scaled content abuse” policy to cover mass-produced pages made to rank, whether a machine or a person wrote them. Cheap packages that pump out dozens of generic posts a month were exactly the target.</p>
<!--fig:stats-->
<p>So when someone tells you blogging is dead, they're half right. Volume blogging is dead. Focused blogging is fine, and arguably easier now because your competitors' filler got pushed down.</p>"""),

            ("What AI Overviews changed for local blog posts", f"""<p>This is the part that changed in the last two years, and it changed what's worth writing.</p>
<p>{SRC['pew_ai']} tracked about 68,900 real searches. When an AI summary appeared, people clicked a regular result on 8% of visits, against 15% when no summary appeared. They clicked a link inside the summary about 1% of the time. Pages with a summary were also more likely to be where people ended their browsing.</p>
<p>The posts that lose are the pure definitions. “What is a heat pump?” gets answered in the summary and nobody clicks. The posts that hold up are the ones where the reader needs something specific before they'll trust an answer: a price range for this area, rules for their HOA, a comparison with tradeoffs, photos of real jobs. That's local content by nature, which is a small gift to local businesses.</p>
<p>Being cited in the summary also counts for something, even without the click. We go deeper on that in {L('/blog/ai-overviews-local-search-houston/', 'how AI Overviews affect local search in Houston')} and {L('/blog/show-up-in-chatgpt-ai-search-aeo/', 'showing up in ChatGPT and AI search')}.</p>"""),

            ("Four kinds of local posts that still earn their keep in Houston", f"""<p>After a lot of years reading Search Console reports for local businesses, nearly every post that brings in leads falls into one of four groups.</p>
<div class="bp-tbl"><table>
<thead><tr><th>Post type</th><th>Houston-area example</th><th>Why it works</th><th>Link it to</th></tr></thead>
<tbody>
<tr><td>Cost and price posts</td><td>How much does a patio cover cost in The Woodlands?</td><td>Searched right before calling; AI summaries rarely give a confident local number</td><td>The service page and a quote form</td></tr>
<tr><td>Decision posts</td><td>Pier and beam vs. slab foundation repair in Houston clay</td><td>Readers want tradeoffs from someone who does the work</td><td>Both relevant service pages</td></tr>
<tr><td>Local rules posts</td><td>Do you need Township approval for a pool in The Woodlands?</td><td>Specific, verifiable and linkable; national sites don't bother</td><td>Service page plus your permit-handling process</td></tr>
<tr><td>Timing and event posts</td><td>What to check on your roof before hurricane season</td><td>Predictable seasonal spikes in Houston searches</td><td>Inspection or tune-up booking page</td></tr>
</tbody></table></div>
<p>The rules post is the one most businesses miss. {SRC['township']} says homeowners need prior written approval from the Residential Design Review Committee before building or changing structures on a lot, and lists pools, patio covers and outdoor kitchens among the items reviewed. A pool builder or outdoor-living contractor who writes the clearest plain-English explanation of that process (with a link to the Township's own page) is answering a question every Woodlands buyer has. Conroe, Shenandoah and unincorporated Harris County all work differently, which is a post series by itself.</p>
<!--fig:map-->
<p>Timing posts work because Houston weather is so predictable in its unpredictability. After Hurricane Beryl, {SRC['beryl']} counted 2.26 million power outages in the CenterPoint area. Generator, tree, roof and electrical companies with a real “what to do before the next one” post already published were in a far better spot than the ones scrambling to write one that week. Our {L('/blog/hurricane-season-marketing-playbook-houston-the-woodlands/', 'hurricane season playbook')} covers the wider marketing side.</p>"""),

            ("Which blog topics should a local business skip?", f"""<p>Skip anything a national site already answers better, anything with no buyer at the end of it, and anything you'd be embarrassed to send a customer.</p>
<ul>
<li>Definitions that an AI summary answers in one line.</li>
<li>National trend roundups with nothing local in them.</li>
<li>Holiday greetings and generic seasonal tips (“stay cool this summer!”).</li>
<li>Topics nobody searches, however interesting they are to you.</li>
<li>Rewrites of a service page you already have.</li>
</ul>
<p>“Company news” posts deserve a special mention. Your new truck, your holiday party and your fifth anniversary belong on Facebook, Instagram and your Google Business Profile updates. On the blog they dilute a library that's supposed to answer customer questions.</p>
<p>And be careful with “best [service] in [city]” listicles that rank your own company first. Readers see through them, and they rarely rank anyway.</p>"""),

            ("How often should a local business blog?", f"""<p>Less often than you've been told. For most local service businesses we'd plan on one or two well-built posts a month, and we'd rather see eight great posts in a year than fifty thin ones.</p>
<p>The reason is maintenance as much as quality. A cost post has to be updated when prices move, a rules post when the Township or county changes something, and a seasonal post every year before the season. A small library you actually keep current beats a big one that's quietly wrong.</p>
<p>Frequency also matters less than people think for ranking. Google doesn't reward a site for posting on a schedule; it ranks individual pages that answer a search well. Posting every Tuesday is a good habit for you, not a ranking factor.</p>
<!--fig:types-->
<p>If you have the budget for more, spend it on updating and improving the posts that already get impressions in Search Console before writing new ones. That's usually the cheapest traffic on the whole site.</p>"""),

            ("Blog post or service page? The test we use", f"""<p>A lot of “blog strategy” is really a site-structure problem. If someone searching the phrase wants to hire you today, it should be a service page or a city page, not a post.</p>
<p>“Water heater replacement Katy” is a service page with a Katy section or its own city page; we wrote a whole guide on {L('/blog/power-of-local-landing-pages/', 'local landing pages')}. “How long does a tankless water heater last with Houston's hard water” is a blog post that links to that page.</p>
<p>Before any topic goes on the calendar we ask four things. Does the searcher want to hire today? Is it a question people ask before hiring? Does a page on the site already cover it? Where should the reader go next? If the answer to the third one is yes, we improve that page instead of writing a new one.</p>
<p>When a business gets this backwards, two pages end up competing for the same search and both rank worse. It's one of the fixes we make most often on Houston service sites, and it's a recurring theme in {L('/blog/local-seo-myths-houston-the-woodlands/', 'local SEO myths we keep hearing')}.</p>"""),

            ("What a local post Google and customers both trust looks like", f"""<p>Google's {SRC['helpful']} asks a few blunt questions: who made the page, how it was made and why. A local post can answer all three better than any national site.</p>
<!--fig:anatomy-->
<p>The answer-first paragraph matters more than it used to. Put a direct 40 to 60 word answer right under the main heading. That's what featured snippets and AI summaries tend to lift, and it's what a reader on a phone in a Tomball parking lot wants.</p>
<p>Real photos matter too. A shot of an actual slab repair in Pearland, with the crew in your shirts, does more for trust than any stock image, and it gives the page something original that a summary can't copy.</p>
<p>Prices are the hardest part for owners. You don't have to publish a menu. A range with what moves it (“most jobs we see in Cypress land between [your price] and [your price], and here's what pushes it higher”) is enough to beat most competitors, who publish nothing.</p>"""),

            ("Can you use AI to write blog posts for local SEO?", f"""<p>You can use it, and Google has said so. {SRC['aiguide']} says it rewards quality however content is produced, while using automation mainly to manipulate rankings breaks its spam policies. The March 2024 scaled-content rule applies to people and machines alike.</p>
<p>In practice, AI is a decent research assistant and outline drafter. It's a poor source of local facts. It will cheerfully invent a permit fee for Montgomery County or a rebate that ended two years ago. It also can't supply the things that make a local post worth reading: your photos, your prices, the thing your crew saw under a house in Bellaire last month.</p>
<p>Our rule: a person who does the work reviews every post, every number links to a source or is labeled as your own experience, and nothing is published just because it was cheap to produce.</p>"""),

            ("How to tell if your blog is helping local SEO", f"""<p>Don't judge a post in its first month. New pages on an established site usually take a few months to settle; our post on {L('/blog/how-long-does-seo-take-houston-the-woodlands/', 'how long SEO takes in Houston')} has realistic timelines.</p>
<p>After that, check three places.</p>
<ul>
<li><b>Search Console, Performance report.</b> Filter by the post's URL and look at the queries. Are they the questions you meant to answer, with local terms in them? Impressions rising before clicks is normal.</li>
<li><b>GA4, landing page report.</b> How many sessions started on the post, and how many of those clicked to a service page, called or filled out a form? Set calls and forms up as key events first; here's {L('/blog/track-form-submissions-phone-calls-ga4-google-ads/', 'how to track forms and calls in GA4')}.</li>
<li><b>Your intake process.</b> Ask “how did you find us?” and write down the answer. “I read your article on Township approval” is the best signal you'll get.</li>
</ul>
<!--fig:funnel-->
<p>A post that gets steady traffic and no clicks to service pages usually needs a better internal link and a clearer next step, not a rewrite.</p>"""),

            ("A 90-day blogging plan for a Houston or Woodlands business", f"""<!--fig:plan-->
<p>Six posts in 90 days is plenty. Pick them from the questions your office answers every week; our companion guide on {L(CONTENT, 'content marketing for service businesses')} shows how to build that question list and reuse each answer in video, email and sales follow-up. Once posts are live, send the best one to past customers with the approach in {L(EMAIL, 'email marketing basics')}.</p>
<p>If you'd rather hand the research, writing and upkeep to people who do it every day, that's part of our {L('/services/web-design-seo-pr/', 'SEO and web work')}, and {L('/blog/seo-cost-houston-the-woodlands/', 'here is what SEO costs in Houston')} so you can budget either way. Tell us about your business and your goals and a senior strategist will build a plan around them; <a href="/contact/">get in touch</a>.</p>"""),
        ],
        "faq": [
            ("Is blogging still worth it for a small business in The Woodlands?",
             "Yes, if each post answers a question local customers ask right before hiring, such as cost, comparisons, Township approval rules or seasonal timing. Those posts rank in regular search results, get cited by AI answers and send readers to your service pages. Generic tips posts rarely earn traffic. Plan on one or two strong posts a month and keep them updated rather than chasing volume."),
            ("Do blog posts help you rank in the Google Maps pack?",
             "Not directly. The map pack is driven by your Google Business Profile, with relevance, distance and prominence as the main factors. A blog helps indirectly by making your website more relevant for your services, sending readers to service pages and earning links from local sites, which Google says count toward prominence. Fix your profile, reviews and service pages before investing heavily in a blog."),
            ("How long should a local SEO blog post be?",
             "Long enough to answer the question completely, and no longer. Many good local posts land between 900 and 2,000 words. A narrow question like whether a permit is needed can be shorter if it gives the answer, the steps and a source. Cost and comparison posts usually run longer because they need ranges, tables and examples. Put a direct answer in the first paragraph either way."),
            ("Should I hire someone to write blog posts for my Houston business?",
             "It can make sense if the writer interviews you and your crew, uses your photos and prices, and links every fact to a source. Cheap packages that publish dozens of generic posts a month are the kind of scaled content Google targeted in 2024 and usually earn nothing. Whoever writes it, someone who does the work should review each post before it goes live."),
            ("What should a home service company in Houston blog about first?",
             "Start with the questions your office answers most often on the phone. For most Houston home service companies that means a cost post for your main service, a comparison between two common options, a post on local rules or permits in your main town, and one seasonal post ahead of summer heat, hurricane season or a freeze. Link each one to the matching service page."),
        ],
        "figures": {
            "moves": {
                "type": "compare",
                "title": "What a blog can and can't move for local SEO",
                "left": {"title": "Mostly unaffected by blogging", "items": ["Map pack position on its own", "Your primary GBP category", "Review count and rating", "Distance from the searcher", "Brand-name searches"]},
                "right": {"title": "Where blog posts help", "items": ["Regular results for long questions", "Relevance of your service pages", "Links from local sites and press", "Citations in AI Overviews", "Trust before the first call"]},
                "alt": "Comparison of what blogging can and cannot change for local SEO for Houston and The Woodlands businesses",
                "caption": "Blogging works alongside the Business Profile, not instead of it.",
            },
            "stats": {
                "type": "stats",
                "title": "Why the old blogging playbook stopped working",
                "stats": [["96.55%", "Of pages in Ahrefs' study get no Google organic traffic"], ["45%", "Less low-quality, unoriginal content Google said searchers saw after March 2024"], ["8%", "Of visits with an AI summary where people clicked a regular result (15% without)"]],
                "note": "Sources: Ahrefs search traffic study; Google, March 2024 core update; Pew Research Center, July 2025.",
                "alt": "Statistics on blog traffic, Google's 2024 update and AI summaries relevant to blogging for local SEO in Houston",
                "caption": f"Figures from {SRC['ahrefs']}, {SRC['mar24']} and {SRC['pew_ai']}.",
            },
            "map": {
                "type": "map",
                "title": "Same question, different local answer",
                "sub": "Who approves a backyard pool or patio cover depends on where the house sits",
                "highlight": ["The Woodlands", "Shenandoah", "Conroe", "Spring", "Houston"],
                "note": "Township covenants in The Woodlands; city rules in Conroe, Shenandoah and Houston; county and HOA rules in unincorporated Spring. Check each before you write.",
                "alt": "Map of The Woodlands, Conroe, Shenandoah, Spring and Houston showing how local rules differ for blog topics about permits",
                "caption": "Every boundary on this map is a blog post a national site will never write.",
            },
            "types": {
                "type": "bars",
                "title": "Which local posts tend to bring in leads",
                "sub": "Our rough ranking from local sites we've worked on, not a study",
                "items": [["Cost and price ranges", 90, "High"], ["Local rules and permits", 75, "High"], ["Decision and comparison posts", 70, "Med-high"], ["Seasonal and storm prep", 55, "Seasonal"], ["How-to and DIY guides", 30, "Low"], ["Company news", 8, "Very low"]],
                "highlight": [0, 1],
                "note": "Illustrative example",
                "alt": "Bar chart ranking local blog post types by lead potential for Houston and The Woodlands businesses",
                "caption": "Cost and rules posts are where most local blog leads come from in our experience.",
            },
            "anatomy": {
                "type": "checklist",
                "title": "Anatomy of a local post that ranks",
                "items": ["A 40-60 word answer under the main heading", "Town, neighborhood or county named where it's true", "A price range with what moves it", "Your own job photos, not stock", "Author name and real experience", "Every fact linked to its source", "One clear link to the matching service page", "A visible 'last updated' date"],
                "alt": "Checklist for writing a local blog post that ranks for Houston and The Woodlands searches",
                "caption": "Most competitors' posts miss at least half of this list.",
            },
            "funnel": {
                "type": "funnel",
                "title": "What a working local post does",
                "stages": [["Impressions for local questions", "Search Console"], ["Clicks to the post", "Search Console"], ["Clicks to a service page", "GA4"], ["Calls and form fills", "GA4 key events"], ["Booked jobs", "Your intake notes"]],
                "alt": "Funnel showing how a local blog post turns searches into booked jobs for a Houston or The Woodlands business",
                "caption": "Measure each step. A leak between stages two and three usually means a weak internal link.",
            },
            "plan": {
                "type": "steps",
                "title": "Your first 90 days",
                "steps": [["Weeks 1-2", "Pull Search Console queries and list the 20 questions your office hears most."], ["Weeks 3-4", "Write a cost post and a local rules post; link both to service pages."], ["Weeks 5-8", "Add a comparison post and a seasonal post timed before the season."], ["Weeks 9-10", "Refresh any old post that already gets impressions."], ["Weeks 11-13", "Review queries, service page clicks and intake answers; pick the next six."]],
                "alt": "Ninety-day blogging plan for local SEO for a Houston or The Woodlands small business",
                "caption": "Six focused posts and one refresh in a quarter is a realistic pace.",
            },
        },
    },
    # ------------------------------------------------------------------ post 2: content marketing for service businesses
    {
        "slug": "content-marketing-service-businesses",
        "date": "2026-01-01",
        "modified": "2026-11-28",
        "title": "Content Marketing for Service Businesses: A Question-Bank System for Houston and The Woodlands",
        "seo_title": "Content Marketing for Service Businesses in Houston",
        "desc": "Content marketing for Houston and The Woodlands service businesses: collect customer questions, pick formats you can sustain and reuse every answer.",
        "category": "Strategy",
        "icons": ["YouTube", "Google Business Profile", "Instagram"],
        "art": "b4",
        "hero": "layout",
        "hero_alt": "Illustration of a content layout for content marketing for service businesses in Houston and The Woodlands",
        "related": ["video-production-cost-houston", "speed-to-lead-response-time-follow-up-crm", "social-media-management-cost-houston"],
        "sections": [
            (None, f"""<p>Thirty. That's roughly how many questions most service businesses answer over and over, by phone, by text and standing in somebody's driveway. How much? How long? Do I need a permit? Why is your quote higher than the other guy's? What happens if it rains?</p>
<p>Content marketing for a service business is the habit of answering those questions once, well, in public, and then using each answer everywhere a customer might meet you: search results, short videos, your Google Business Profile, email, and the follow-up your team sends after an estimate. Done steadily, it brings in better leads and helps close the ones you already get.</p>
<p>That's the short version. Below is the system we'd set up for a plumber in Humble, a roofer in Cypress, a med spa on Market Street or a CPA firm off Research Forest. It's built for owners who don't have a marketing department and never will.</p>
<p>If your question is narrower (does a blog still help local SEO?), we answered that in {L(BLOG, 'blogging for local SEO in 2026')}. This page is about the whole machine.</p>"""),

            ("What does content marketing mean for a service business?", f"""<p>A retailer's content sells a product. A service business's content sells trust in people the customer hasn't met yet. That changes what's worth making.</p>
<p>Good content for a service business does three jobs.</p>
<ul>
<li><b>Gets you found</b> when someone searches a question before hiring.</li>
<li><b>Gets you believed</b> once they're comparing two or three companies.</li>
<li><b>Speeds up the yes</b> after they've asked for a quote, by answering the objections your salesperson would otherwise handle one call at a time.</li>
</ul>
<p>Most owners only think about the first job. The third is where content pays for itself fastest, and it costs almost nothing because the content already exists.</p>"""),

            ("Step 1: Build a question bank from the work you already do", f"""<p>Don't brainstorm topics in a conference room. Harvest them. For two weeks, everyone who talks to customers writes down every question they hear, word for word, in one shared spreadsheet.</p>
<!--fig:sources-->
<p>The customer's exact wording matters. “How much is a new AC” and “HVAC replacement cost” are the same question to you and different searches to Google. Keep the words people actually use, including the Houston ones (“will my slab crack,” “is this covered after a freeze”).</p>
<p>One source changed recently. Google confirmed in late 2025 that it was retiring the public Q&amp;A section on Business Profiles in favor of an AI “Ask” button in Maps that answers from your own information and your reviews, per {SRC['qa']}. Questions people used to post publicly now get answered by Google using whatever you've published. That's another reason to write your answers down somewhere Google can read them.</p>
<p>After two weeks most businesses have 40 to 80 questions. Merge the duplicates and you'll be close to that 30.</p>"""),

            ("Step 2: Sort questions by where the customer is in the decision", f"""<p>A question asked before someone knows they have a problem needs a different piece of content than one asked the night before they sign.</p>
<!--fig:stages-->
<p>Here's how that sorting looks for a hypothetical roofing company working Spring, Tomball and The Woodlands.</p>
<div class="bp-tbl"><table>
<thead><tr><th>Stage</th><th>Real-sounding question</th><th>Best format</th><th>Where it lives</th></tr></thead>
<tbody>
<tr><td>Noticing</td><td>Is it normal to see granules in my gutter?</td><td>60-second video</td><td>YouTube Shorts, Instagram, GBP</td></tr>
<tr><td>Researching</td><td>Repair or replace a 15-year-old roof in Houston?</td><td>Article with photos</td><td>Website, linked from the service page</td></tr>
<tr><td>Comparing</td><td>Why are roofing quotes so different?</td><td>Article plus a one-page PDF</td><td>Website, sent with every estimate</td></tr>
<tr><td>Deciding</td><td>What happens on install day? Do I need to be home?</td><td>Short video or email</td><td>Sent after signing</td></tr>
<tr><td>After the job</td><td>When should I have it inspected again?</td><td>Email reminder</td><td>Your email list</td></tr>
</tbody></table></div>
<p>Notice how few of those are blog posts. Content marketing is bigger than the blog, and for many trades the comparing and deciding stages matter most.</p>"""),

            ("Step 3: Pick formats your team can keep up", f"""<p>The best content plan is the one you'll still be doing in August, when it's 98 degrees and every crew is booked.</p>
<!--fig:formats-->
<p>Short video is the easiest win for most trades. {SRC['shorts']} for vertical uploads in October 2024, which is enough time to answer one real question from a job site. {SRC['pew_sm']} found 84% of U.S. adults use YouTube, more than any other platform it asked about. A phone, a lav mic and a tech who can explain things calmly is the whole production budget.</p>
<p>Project stories come next. Before-and-after photos, the problem, what you found, what it cost in a range, what you did. One per week posted to your Business Profile and social, then collected into a portfolio page on your site.</p>
<p>Articles are worth the effort for the cost, comparison and rules questions, where people want detail and Google wants a page to rank. Google's {SRC['helpful']} is a useful filter here: would someone who found the page feel they learned enough to act? Everything else can be shorter.</p>
<p>When you need help shooting, our guide to {L('/blog/video-production-cost-houston/', 'video production costs in Houston')} shows what a half-day shoot buys, and {L('/blog/ugc-vs-influencers-creator-content/', 'UGC vs. influencer content')} covers creator-made video.</p>"""),

            ("Step 4: Turn one answer into eight pieces", f"""<p>This is where small teams get their time back. You don't need 30 ideas a month. You need one good answer a week, cut into the shapes each channel wants.</p>
<!--fig:repurpose-->
<p>Say a pool builder in Magnolia answers “How long does it take to build a pool here?” on camera. That one recording becomes a 90-second Short, a few Instagram stories, a Business Profile update, a section of the pool cost article on the website, a paragraph in next month's email, a line in the sales follow-up template, a slide in the in-home presentation and an answer for the office team to use on the phone. Same facts, same voice, eight places.</p>
<p>The trick is to record the long version first and cut down. Going the other way (stretching a 15-second clip into an article) always reads thin.</p>"""),

            ("Step 5: Put content into the sales process", f"""<p>The most underused content in local service businesses is the stuff that's never posted anywhere. It's sent.</p>
<p>Picture a homeowner in Kingwood who gets three foundation repair quotes in a week. Two companies email a PDF price. The third emails the price plus a two-minute video from the estimator walking through what he found, a link to “why foundation quotes vary so much in Houston clay,” and three photos of a similar job a mile away. Which one feels safer?</p>
<p>Build a short library for the moments that matter.</p>
<ul>
<li><b>Right after the inquiry:</b> a “what to expect” video or page, sent automatically.</li>
<li><b>With the estimate:</b> the comparison article for your trade and two nearby project stories.</li>
<li><b>Three days after the estimate:</b> a short answer to the most common objection (price, timing or warranty).</li>
<li><b>After signing:</b> the prep checklist and an install-day video.</li>
</ul>
<p>None of this works if the first reply takes a day. Response time is still the biggest lever in local sales; see our guide on {L('/blog/speed-to-lead-response-time-follow-up-crm/', 'speed to lead and follow-up')}.</p>"""),

            ("How much does content marketing cost for a small service business in Houston?", f"""<p>It ranges from mostly your time to a few thousand dollars a month. The honest breakdown, from what we see in the Houston market, with the caveat that prices vary a lot by provider and scope.</p>
<!--fig:cost-->
<p>Do-it-yourself costs time more than money: plan on three to five hours a week for someone who knows the work, plus a phone, a mic and an editing app. That's the right start for most small shops.</p>
<p>Freelancers fill the gaps: a writer for articles, an editor for video. Quality swings widely, and a writer who has never been on a job site will need you to interview with them for every piece.</p>
<p>An agency makes sense when content is tied to SEO, ads and email together, and when you want someone accountable for results. Our breakdowns of {L('/blog/social-media-management-cost-houston/', 'social media management costs')} and {L('/blog/digital-marketing-cost-the-woodlands-houston/', 'digital marketing costs in The Woodlands and Houston')} have current ranges.</p>
<p>Whatever route you choose, budget for the boring part: updating old content. A cost article with 2024 prices on it in 2027 hurts more than it helps.</p>"""),

            ("What rules apply to content for Texas service businesses?", f"""<p>A few, and they're mostly common sense with legal teeth.</p>
<ul>
<li><b>Reviews and testimonials have to be real.</b> The FTC's rule on fake reviews and testimonials covers buying them, writing them yourself and suppressing bad ones. Our {L('/blog/fake-reviews-rule-local-businesses/', 'guide to the fake reviews rule')} has the specifics.</li>
<li><b>Get permission for customer photos and names.</b> A simple release in your contract covers job photos; ask separately before you show a person or a house number.</li>
<li><b>Licensed trades and health businesses have extra advertising rules.</b> Texas licensing boards for trades, dental, medical and other professions set requirements on claims and on how licenses are shown. Check your own board's rules before you publish claims about results or credentials.</li>
<li><b>Don't promise rules you don't control.</b> If you write about Township or city approvals, link the official page and say who decides. Rules change; your post should say when you last checked.</li>
</ul>"""),

            ("Does content marketing work in The Woodlands and Houston if you serve several towns?", f"""<p>Yes, and local detail is your advantage over national sites. Customers in different towns ask different versions of the same question.</p>
<!--fig:map-->
<p>A remodeler serving The Woodlands, Katy and Pearland might publish one main article on kitchen remodel costs, then add a short local section or separate project stories for each area: Township design review in The Woodlands (exterior work needs the Residential Design Review Committee's approval, per {SRC['township']}), HOA architectural committees in the big Katy communities, older housing stock in parts of Pearland. Real differences, real photos. Don't clone a page and swap the town name; that's the kind of thin content Google has been demoting.</p>
<p>For service-area pages specifically, our guide to {L('/blog/power-of-local-landing-pages/', 'local landing pages')} covers when a town deserves its own page.</p>"""),

            ("How do you measure content marketing for a service business?", f"""<p>Not by likes. Measure the jobs it helps you win, even when the measurement is a little rough.</p>
<!--fig:measure-->
<p>Two numbers tell you most of what you need. First, how many leads mention or clearly used a piece of content (ask on intake, and check which pages they visited before the form in GA4). Second, the close rate of leads who received your sales content compared with those who didn't. If the second group closes better, your content is working even if nobody ever shares it.</p>
<p>Search traffic to articles and views on Shorts are useful leading signs. Track them monthly, not daily.</p>
<p>Expect some of the research to happen where you can't see it. {SRC['pew_ai']} found people clicked a regular search result on 8% of visits when an AI summary appeared, against 15% without one. A homeowner may read an AI answer built partly from your article and then search your company name. That's why “how did you hear about us?” on intake still matters more than any dashboard.</p>"""),

            ("Content marketing mistakes service businesses make", f"""<p>A few patterns show up again and again when we look at local service companies' content.</p>
<p><b>Hiding the price.</b> Owners worry that a price range scares people off. In practice the people it scares off weren't going to hire you, and everyone else is relieved to see a number. A range with what moves it (“most water heater swaps we do in Spring run between [your price] and [your price]; attic installs and code upgrades push it higher”) is enough.</p>
<p><b>Writing for other contractors.</b> Jargon, code sections and brand names your customers have never heard. Write the way your best estimator talks at the kitchen table.</p>
<p><b>Posting and forgetting.</b> A cost article with old prices, a Township rule that changed, a promotion that ended last spring. Put a review date on every evergreen piece.</p>
<p><b>Outsourcing the expertise.</b> You can hire out the editing and the posting. You can't hire out knowing what a Houston attic looks like in July. The best content still starts with ten minutes of you or your lead tech talking.</p>
<p><b>Letting AI write the facts.</b> {SRC['aiguide']} doesn't penalize AI-assisted content by itself, but AI tools invent local details with total confidence. Have someone who does the work check every number and rule before it goes out.</p>"""),

            ("A first 60 days for a service business starting from zero", f"""<p>Weeks one and two: collect the question bank. Weeks three and four: record ten short answers on job sites and write one cost article and one comparison article. Weeks five and six: build the four sales follow-up pieces and add them to your estimate process. Weeks seven and eight: start a monthly email that sends your best new piece to past customers (our {L(EMAIL, 'email marketing basics')} guide covers setup), and post one project story a week to your Business Profile.</p>
<p>Then keep the rhythm: one recorded answer a week, cut into its eight pieces. That's a sustainable pace for a small team and plenty to compete with in most Houston trades.</p>
<p>If you'd like a senior strategist to build that plan around your business, your crew's time and your goals, <a href="/contact/">get in touch</a>. Content is part of our {L('/services/web-design-seo-pr/', 'SEO and web work')} and feeds the {L('/services/paid-social-advertising/', 'paid social campaigns')} we run.</p>"""),
        ],
        "faq": [
            ("What are good content marketing ideas for a plumbing or HVAC company in Houston?",
             "Start with what customers ask on the phone. Cost ranges for common repairs and replacements in your area, repair versus replace decisions, what to do after a freeze or during an AC failure in August, and what happens on install day all work well. Short videos from job sites, before and after project stories and a monthly email to past customers usually beat generic tips articles."),
            ("How often should a small service business post content?",
             "A sustainable pace for most small teams is one well-recorded answer a week, cut into short video, a Business Profile update, social posts and an email section, plus one or two longer articles a month. Consistency over a full year matters more than a busy first month. Pick a schedule you can keep during your busiest season, then add more only if it holds."),
            ("Is content marketing worth it for a small business in The Woodlands?",
             "Usually, if it answers the questions local customers ask before hiring and you use it in your sales follow-up as well as online. Content that covers Township approvals, local costs and real nearby projects is hard for national sites to copy. The return comes slowly from search and faster from closing more of the leads you already get."),
            ("Can I do content marketing myself without an agency?",
             "Yes. Many small service businesses start with three to five hours a week: collecting questions, recording short answers on a phone at job sites and writing a couple of articles a month. Outside help makes sense when you want articles tied to SEO, edited video at a steady pace, or someone accountable for tying content to leads, ads and email."),
            ("What is the difference between content marketing and social media marketing?",
             "Social media marketing is about posting and running ads on specific platforms. Content marketing is the underlying library of answers, videos, project stories and guides that you use across your website, search, email, sales follow-up and social. Social is one place content goes. A business can have strong content with modest social activity, but strong social without useful content rarely lasts."),
        ],
        "figures": {
            "sources": {
                "type": "checklist",
                "title": "Where to find your customers' real questions",
                "sub": "Collect them word for word for two weeks",
                "items": ["Office phone calls and voicemails", "Estimate and inspection notes", "Text and email threads with customers", "Your Google reviews and competitors' reviews", "Search Console queries for your site", "People Also Ask boxes for your main services", "Questions techs hear on job sites", "Lost-job reasons from your CRM"],
                "alt": "Checklist of sources for customer questions for content marketing for Houston and The Woodlands service businesses",
                "caption": "The best topics come from the people who answer the phone, not a brainstorm.",
            },
            "stages": {
                "type": "funnel",
                "title": "Match content to the customer's stage",
                "stages": [["Noticing a problem", "Short video"], ["Researching options", "Article with photos"], ["Comparing companies", "Comparison guide, project stories"], ["Deciding and signing", "Sales follow-up pieces"], ["After the job", "Email reminders, review request"]],
                "alt": "Funnel matching content formats to buying stages for a Houston or The Woodlands service business",
                "caption": "Most businesses only make content for the top of this funnel.",
            },
            "formats": {
                "type": "compare",
                "title": "Formats that last vs. formats that fizzle",
                "left": {"title": "Usually fizzles for small teams", "items": ["Weekly long blog posts", "A podcast", "Polished brand films every month", "Daily posting on five platforms", "Trend videos with no service angle"]},
                "right": {"title": "Usually lasts", "items": ["60-90 second answers shot on site", "Weekly project stories with photos", "One or two articles a month", "A monthly email to past customers", "A sales follow-up library"]},
                "alt": "Comparison of content formats that last and fizzle for service businesses in Houston and The Woodlands",
                "caption": "Pick the formats you can keep up in your busiest month.",
            },
            "repurpose": {
                "type": "steps",
                "title": "One recorded answer, eight uses",
                "sub": "Record long, then cut down",
                "steps": [["Record", "Three to five minutes on site answering one real question."], ["Cut", "A Short, two story clips and a Business Profile update."], ["Write", "Turn the transcript into an article section and an email paragraph."], ["Arm sales", "Add a line to follow-up templates and the phone script."], ["Archive", "Tag it in a shared folder by question and service."]],
                "alt": "Steps to repurpose one recorded answer into eight pieces of content for a Houston service business",
                "caption": "One good recording a week is enough to feed every channel.",
            },
            "cost": {
                "type": "bars",
                "title": "Typical monthly content spend by approach",
                "sub": "Rough Houston ranges from what we see; scope varies a lot",
                "items": [["Do it yourself (time plus tools)", 10, "Under $100"], ["Freelance writer, 2 articles", 35, "$400-$1,200"], ["Freelance video editor", 40, "$500-$1,500"], ["Agency content plus SEO", 100, "$1,500-$5,000+"]],
                "highlight": [0],
                "note": "Illustrative example. Not quotes; get proposals with a defined scope.",
                "alt": "Bar chart of typical monthly content marketing costs for small service businesses in Houston and The Woodlands",
                "caption": "Most small shops should start at the top of this chart and add help where they stall.",
            },
            "map": {
                "type": "map",
                "title": "One service, different local questions",
                "sub": "Where a remodeler's content needs a local angle",
                "highlight": ["The Woodlands", "Katy", "Pearland", "Kingwood", "Cypress"],
                "note": "Examples: Township design review in The Woodlands, HOA committees in Katy and Cypress communities, older homes in Kingwood and Pearland.",
                "alt": "Map of The Woodlands, Katy, Pearland, Kingwood and Cypress showing local content angles for Houston service businesses",
                "caption": "Write the local differences that are real, with photos from each area.",
            },
            "measure": {
                "type": "stats",
                "title": "What to track each month",
                "stats": [["Leads", "That mention or visited a content page first"], ["Close %", "With sales content vs. without"], ["Views", "On Shorts and project stories"], ["Clicks", "From articles to service pages"]],
                "note": "Ask how people found you on every intake call and write it down.",
                "alt": "Content marketing metrics for a Houston or The Woodlands service business: leads, close rate, views and clicks",
                "caption": "Close rate is the number most owners never check, and the one that pays.",
            },
        },
    },

    # ------------------------------------------------------------------ post 3: email marketing basics
    {
        "slug": "email-marketing-basics",
        "date": "2026-01-15",
        "modified": "2026-11-28",
        "title": "Email Marketing Basics for Small Businesses in Houston and The Woodlands",
        "seo_title": "Email Marketing Basics for Small Businesses (2026)",
        "desc": "Email marketing basics for Houston and The Woodlands small businesses: platform, domain setup, legal list building, automations and what to track.",
        "category": "Strategy",
        "icons": ["HubSpot", "Google", "Google Analytics"],
        "art": "b6",
        "hero": "browser",
        "hero_alt": "Illustration of a browser window for email marketing basics for small businesses in Houston and The Woodlands",
        "related": ["ecommerce-email-sms-flows-klaviyo", "sms-marketing-small-business-texas-rules", "complete-guide-google-reviews"],
        "sections": [
            (None, f"""<p>“Do I even need email if I have Facebook?”</p>
<p>It's a fair question from a small business owner, and the answer is yes, for one plain reason: you own the list. Facebook can change what your followers see tomorrow. Your past customers' email addresses are yours, and a two-line email to them in May can fill a schedule that ads would have cost real money to fill.</p>
<p><b>Email marketing basics, in one paragraph:</b> pick a simple platform, set up your domain so messages reach the inbox, collect addresses only from people who asked to hear from you, automate a welcome email, a post-job follow-up and a seasonal reminder, then send one useful email a month. Track clicks, replies and booked jobs, not opens.</p>
<p>This guide walks through each of those steps for a Houston or The Woodlands service business: a dentist in Sugar Land, a lawn company in Conroe, an accountant near Hughes Landing. Online stores need more automation than this; our {L('/blog/ecommerce-email-sms-flows-klaviyo/', 'ecommerce email and SMS flows guide')} covers that.</p>"""),

            ("Is email marketing worth it for a small local business?", f"""<p>For most service businesses, yes, because most of your future revenue walks through the door you've already opened. Repeat customers, referrals from them and seasonal work all come from people you've served before.</p>
<p>Houston makes this easier than most places, because the calendar does half the work. AC tune-ups before the heat sets in. Hurricane season starting June 1. Freeze prep when a cold front shows up in the forecast. Back-to-school checkups. Year-end tax planning. Each one is a natural reason to show up in someone's inbox with something useful.</p>
<!--fig:funnel-->
<p>Where email is <i>not</i> worth much: a brand-new business with no customers yet. Spend that energy on your Business Profile, reviews and ads first, and start collecting addresses from day one so the list exists when you need it.</p>"""),

            ("Step 1: Pick an email platform (and what it costs)", f"""<p>Don't send marketing email from Outlook or Gmail with everyone in BCC. You'll have no unsubscribe link, no tracking and a good chance of getting your regular business email flagged as spam.</p>
<p>Use a proper email service. The right type depends on what you already run.</p>
<div class="bp-tbl"><table>
<thead><tr><th>Option</th><th>Good fit for</th><th>Watch out for</th></tr></thead>
<tbody>
<tr><td>Email built into your field service or booking software</td><td>Trades, salons, clinics already on one system</td><td>Basic design and reporting; check that it supports your own sending domain</td></tr>
<tr><td>A general email platform (Mailchimp, Constant Contact, MailerLite, Kit and similar)</td><td>Most small businesses starting out</td><td>Free tiers are small and prices rise with list size</td></tr>
<tr><td>A CRM with email (HubSpot and similar)</td><td>B2B firms and anyone with a sales pipeline</td><td>More setup; costs climb as you add contacts and seats</td></tr>
</tbody></table></div>
<p>For scale on the free end, {SRC['mcfree']} currently allows 250 contacts and 500 sends a month (no more than 250 in a day). That's enough to learn on and not enough for a business with a few years of customers. Free tiers and prices change often, so check current pages before you commit.</p>
<p>Our bias: use the email built into the software you already live in if it can do the three automations below. One less login usually means it actually gets used.</p>"""),

            ("Step 2: Set up your domain so email reaches the inbox", f"""<p>This is the step most small businesses skip, and since late 2025 it's the one that bites.</p>
<p>{SRC['gmail']} require every sender to Gmail addresses to meet basic standards, and businesses sending 5,000 or more messages a day to Gmail must authenticate with SPF and DKIM, publish a DMARC record, include one-click unsubscribe in marketing email, and keep reported spam below 0.1% (never reaching 0.3%). Google says enforcement ramped up in November 2025, including temporary and permanent rejections of messages that don't comply. {SRC['msft']} set similar requirements for high-volume senders to Outlook.com and Hotmail addresses.</p>
<p>A local business rarely sends 5,000 a day. Do the setup anyway. It takes an hour with your email platform's instructions and your domain host, and it's the difference between landing in the inbox and landing in Promotions or spam.</p>
<!--fig:setup-->
<p>If your website person or IT provider manages your domain, send them this list. If nobody knows who manages your domain, find out before anything else; it's the same problem that bites businesses during a {L('/blog/website-redesign-without-losing-seo-rankings/', 'website redesign')}.</p>"""),

            ("Step 3: Build your list the legal way", f"""<p>Never buy a list. Purchased lists produce spam complaints, which wreck deliverability for every email you send after.</p>
<p>The federal law is CAN-SPAM. The {SRC['canspam']} lays out the basics: accurate “From” and header information, subject lines that match the content, identifying the message as an ad, a valid physical postal address, a clear way to opt out, honoring opt-outs within 10 business days, and responsibility for email someone else sends on your behalf. It applies to business-to-business email too. Penalties are counted per email, and the FTC's {SRC['penalty']} put the maximum civil penalty at $53,088.</p>
<p>CAN-SPAM doesn't require advance permission for email the way texting rules do. Get permission anyway, because people who asked to hear from you open, click and book. Texting is a different, stricter set of rules in Texas; see our guide to {L('/blog/sms-marketing-small-business-texas-rules/', 'SMS marketing rules in Texas')}.</p>
<p>Most local subscribers come from a handful of places.</p>
<ul>
<li>A checkbox on every booking, estimate and contact form (unchecked by default, with plain wording like “Send me seasonal reminders and tips, about once a month”).</li>
<li>Invoices and receipts with a one-line invite.</li>
<li>The front desk or the tech at the end of the job: “Want a reminder when it's time for your next service?”</li>
<li>A sign-up sheet or QR code at events and in your waiting room.</li>
<li>A useful download on your website, like a hurricane prep checklist for homeowners in Kingwood or Clear Lake.</li>
</ul>
<p>Tag each new subscriber with the town or ZIP they're in and the service they bought. You'll want that later.</p>"""),

            ("Step 4: Automate three emails before you write a newsletter", f"""<p>Automations work while you're on a job. Set these up once, check them every quarter, and they'll do more than any single campaign you send.</p>
<!--fig:flows-->
<p><b>The welcome email</b> goes out right after someone subscribes. Say who you are, what you'll send and how often, and give one useful thing: a price guide, a seasonal checklist, or your direct line.</p>
<p><b>The post-job follow-up</b> goes a day or two after the work. Thank them, give the warranty or care information, and ask for a Google review with a direct link. Send it to every customer, not just the happy ones; filtering who gets asked is review gating, which Google's policies prohibit. Our {L('/blog/complete-guide-google-reviews/', 'complete guide to Google reviews')} has request scripts.</p>
<p><b>The seasonal reminder</b> goes out on a schedule tied to the service: six months after a cleaning, before summer for an AC tune-up, a year after a roof inspection. This is where repeat work comes from.</p>
<p>Here's sample copy for that last one, from a hypothetical HVAC company in Spring:</p>
<p><i>Subject: Before it hits 95 in Spring<br>Hi Dana, it's been about a year since we serviced your system on Elm Grove. A spring tune-up now is cheaper than an emergency call in July. Reply to this email or book here and we'll fit you in this month. Thanks, Marcus</i></p>
<p>Short, specific, from a person, with one link. That's the whole formula.</p>"""),

            ("What should a small business send, and how often?", f"""<p>Once a month is the right starting rhythm for most local businesses. Often enough to be remembered, rarely enough that each email can be worth opening. Busy seasons can justify a second send.</p>
<p>A monthly email for a service business can be one simple format: one useful tip or answer, one recent project or customer story, and one offer or reminder. Keep it short enough to read on a phone in line at H-E-B.</p>
<p>Plan the year around Houston's calendar instead of inventing reasons to email.</p>
<!--fig:calendar-->
<p>Our {L('/blog/houston-marketing-calendar-2027/', 'Houston marketing calendar for 2027')} lists the dates worth planning around, from rodeo season to back-to-school and holiday weekends. The best emails usually answer a question your customers have that month; our guide to {L(CONTENT, 'content marketing for service businesses')} shows how to collect those questions, and {L(BLOG, 'blogging for local SEO')} covers turning the best answers into posts your emails can link to.</p>"""),

            ("What to put in your first monthly email", f"""<p>The first one is the hardest, so here's a template that works for most local service businesses.</p>
<ol>
<li><b>A subject line that says what's inside.</b> “3 things to check before hurricane season” beats “June Newsletter.” Keep it under about 50 characters so it doesn't get cut off on a phone.</li>
<li><b>A one-line opener from a real person.</b> The owner or the person customers already know.</li>
<li><b>One useful answer.</b> Pull it from the questions your office hears every week, in a few short paragraphs.</li>
<li><b>One project or customer story.</b> A photo and three sentences, with the customer's permission.</li>
<li><b>One clear next step.</b> Book a tune-up, reply with a question, or read the full article on your site.</li>
<li><b>The footer.</b> Physical address, unsubscribe link, phone number.</li>
</ol>
<p>Plain-looking emails often do better than heavily designed ones for local businesses, because they read like a note from someone the customer has met. Write it, send a test to yourself on your phone, and fix anything that looks cramped before it goes out.</p>
<p>And send it from a name, not “noreply@.” Replies are a good sign, and a reply-to inbox nobody reads tells customers you don't really want to hear from them.</p>"""),

            ("Segment by town and service when it matters", f"""<p>You don't need fancy segmentation. You need two tags: where the customer is and what they bought.</p>
<!--fig:map-->
<p>Picture a tree service whose list runs from Magnolia to Humble. After a storm that hit the north side hardest, an email to customers in the affected towns (“crews are in your area this week”) is welcome. The same email to someone in Sugar Land, where nothing happened, is noise, and noise is how unsubscribes happen. Same logic for a freeze warning that matters for pipes in older homes, or a service you only offer in part of your area.</p>"""),

            ("Which email numbers matter (and why open rates lie)", f"""<p>Open rates used to be the headline number. They aren't reliable anymore. {SRC['mpp']} explains that Apple Mail preloads tracking pixels, so emails are reported as opened whether or not the person actually looked. Lists heavy with iPhone users show inflated opens.</p>
<p>For a rough yardstick, {SRC['mcbench']} list an average open rate of 35.63%, click rate of 2.62% and unsubscribe rate of 0.22% across all users, with the caveat that the data was last updated in December 2023 and open rates are affected by Apple's privacy changes.</p>
<!--fig:numbers-->
<p>Track these instead, roughly in order of how much they tell you.</p>
<ul>
<li><b>Replies and bookings.</b> The only numbers that pay. Use tagged links (UTM parameters) so GA4 shows which email brought each booking.</li>
<li><b>Clicks.</b> Not affected by Apple's preloading, so a real sign of interest.</li>
<li><b>Unsubscribes and spam complaints.</b> A spike after a send means the content or frequency missed.</li>
<li><b>Bounces.</b> Remove hard bounces immediately; a dirty list drags down delivery for everyone else on it.</li>
</ul>"""),

            ("Email marketing mistakes we see small businesses make", f"""<!--fig:mistakes-->
<p>The most expensive one isn't on the chart: collecting emails for years and never sending anything. A list you haven't emailed in two years has gone stale. Before you send to it, clean it, start with your most recent customers, and lead with something useful, not a discount, so the first send doesn't trigger a pile of complaints.</p>"""),

            ("Your first 30 days of email marketing", f"""<p>Week one: choose a platform and get SPF, DKIM and DMARC set up on your domain. Week two: import customers who agreed to hear from you, tag them by town and service, and add the opt-in checkbox to your forms. Week three: build the welcome, post-job and seasonal reminder automations. Week four: send your first monthly email, then check clicks, replies and bookings a week later.</p>
<p>If you want help connecting email to your website, ads and review strategy, tell us about your business and goals and a senior strategist will build a plan with you; <a href="/contact/">get in touch</a>. You can also see how email fits with the {L('/services/search-marketing/', 'search marketing')} and {L('/services/paid-social-advertising/', 'paid social')} work we do for Houston businesses.</p>"""),
        ],
        "faq": [
            ("How do I start email marketing for my small business in Houston?",
             "Pick an email platform, ideally one built into the booking or field service software you already use. Set up SPF, DKIM and DMARC on your domain so messages reach the inbox. Import only customers who agreed to hear from you, add an opt-in checkbox to your forms, automate a welcome email, a post-job follow-up and a seasonal reminder, then send one useful email a month."),
            ("How often should a small business send marketing emails?",
             "Once a month is a good starting point for most local service businesses. It keeps you remembered without wearing out the list. In busy seasons, such as before summer for HVAC or ahead of tax deadlines for accountants, a second send can make sense. Watch unsubscribes and spam complaints after each send; a jump means the frequency or content needs adjusting."),
            ("Is it legal to email my customers in Texas without asking first?",
             "Federal CAN-SPAM rules allow commercial email without advance permission if you use accurate sender information, honest subject lines, a physical address and a working opt-out honored within 10 business days. Asking first is still the better practice because permission-based lists get more clicks and fewer spam complaints. Text messages follow stricter federal and Texas rules, so treat SMS separately from email."),
            ("What is a good email open rate for a small business?",
             "Mailchimp's published benchmarks show an average open rate around 35.6% and a click rate around 2.6%, based on data last updated in December 2023. Open rates are inflated by Apple Mail Privacy Protection, which preloads images and counts emails as opened. Judge your email by clicks, replies and booked jobs instead, and compare each send against your own past sends."),
            ("What is the best email marketing platform for a small local business in The Woodlands?",
             "Usually the one built into software you already use for booking, invoicing or customer records, as long as it supports your own sending domain and simple automations. If it does not, a general email platform works well for most small businesses. Choose based on list size, automations and ease of use, and check current pricing, since free tiers change often."),
        ],
        "figures": {
            "setup": {
                "type": "checklist",
                "title": "Email domain setup checklist",
                "sub": "Do this once, before your first send",
                "items": ["Send from your own domain, not @gmail.com", "SPF record includes your email platform", "DKIM signing turned on for your domain", "DMARC record published (start with p=none)", "One-click unsubscribe in every marketing email", "Physical business address in the footer", "A real reply-to address someone reads", "Test sends to Gmail, Outlook and iPhone"],
                "alt": "Email domain setup checklist for SPF, DKIM and DMARC for small businesses in Houston and The Woodlands",
                "caption": f"Based on {SRC['gmail']} and {SRC['msft']}.",
            },
            "flows": {
                "type": "steps",
                "title": "Three automations every local business needs",
                "steps": [["Welcome", "Sent at sign-up: who you are, what you'll send, one useful thing."], ["Post-job follow-up", "Sent 1-2 days after service: thanks, care info, a review link for every customer."], ["Seasonal reminder", "Sent on a schedule tied to the service: tune-up, cleaning, inspection."], ["Quarterly check", "Review clicks and bookings; refresh copy and offers."]],
                "alt": "Three email automations for small businesses in Houston and The Woodlands: welcome, post-job and seasonal reminder",
                "caption": "Set these up before you write a single newsletter.",
            },
            "calendar": {
                "type": "columns",
                "title": "A Houston email calendar for a home service business",
                "sub": "Relative number of sends per month in a hypothetical plan",
                "labels": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
                "values": [50, 40, 60, 90, 100, 80, 50, 50, 60, 60, 50, 40],
                "highlight": [3, 4, 5],
                "y_label": "Sends",
                "note": "Illustrative example. April-June: pre-summer tune-ups and hurricane season prep (season starts June 1). Jan-Feb: freeze prep.",
                "alt": "Column chart of a sample monthly email calendar for a Houston and The Woodlands home service business",
                "caption": "Plan sends around the seasons your customers actually feel.",
            },
            "map": {
                "type": "map",
                "title": "Tag subscribers by town",
                "sub": "So storm, freeze and crew-in-your-area emails only go where they matter",
                "highlight": ["Magnolia", "Tomball", "The Woodlands", "Spring", "Humble", "Sugar Land"],
                "note": "Illustrative example of a service area split into segments.",
                "alt": "Map of Magnolia, Tomball, The Woodlands, Spring, Humble and Sugar Land for segmenting an email list in Houston",
                "caption": "Two tags, town and service, cover most of what a local business needs.",
            },
            "numbers": {
                "type": "stats",
                "title": "Email benchmarks, and their limits",
                "stats": [["35.63%", "Average open rate (inflated by Apple Mail)"], ["2.62%", "Average click rate"], ["0.22%", "Average unsubscribe rate"], ["<0.1%", "Spam rate Google wants bulk senders under"]],
                "note": "Mailchimp benchmarks, data last updated Dec 2023; Google email sender guidelines.",
                "alt": "Email marketing benchmark statistics for small businesses in Houston and The Woodlands: open, click, unsubscribe and spam rates",
                "caption": f"From {SRC['mcbench']} and {SRC['gmail']}. Compare against your own past sends first.",
            },
            "mistakes": {
                "type": "compare",
                "title": "Email habits that hurt vs. habits that work",
                "left": {"title": "Hurts", "items": ["Buying or renting a list", "Sending from Outlook with BCC", "Judging emails by open rate", "Only emailing when you need sales", "Review requests only to happy customers"]},
                "right": {"title": "Works", "items": ["Opt-in checkboxes on every form", "A platform with your own domain set up", "Tracking clicks, replies and bookings", "One useful email a month, every month", "The same review request to every customer"]},
                "alt": "Comparison of email marketing mistakes and better habits for small businesses in Houston and The Woodlands",
                "caption": "Every item on the left either breaks a rule or quietly shrinks your list.",
            },
            "funnel": {
                "type": "funnel",
                "title": "From customer to repeat customer",
                "stages": [["Job completed", "Opt-in at booking or invoice"], ["Post-job follow-up", "Review request, care info"], ["Monthly email", "Tips, projects, reminders"], ["Seasonal reminder", "Timed to the service"], ["Repeat booking or referral", "Tracked with tagged links"]],
                "alt": "Funnel showing how email turns a completed job into a repeat booking for a Houston or The Woodlands small business",
                "caption": "Email's real job for a service business is the second and third sale.",
            },
        },
    },
]
