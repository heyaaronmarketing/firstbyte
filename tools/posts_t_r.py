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
<p>Then Google tightened the screws. Its March 2024 core update was built to cut low-quality, unoriginal content in results, and when the rollout finished Google said searchers were seeing 45% less of it, per {SRC['mar24']}. The same announcement expanded the “scaled content abuse” policy to cover mass-produced pages made to rank, whether a machine or a person wrote them. The 40-posts-for-$400 packages that a lot of local businesses bought were exactly the target.</p>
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
]
