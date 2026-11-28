"""Refresh batch (module t_s): two existing thin posts rewritten in place, same slugs.

The two posts are related, so each targets a different search intent:
1. ai-and-your-business-2026: "AI for small business marketing / what should a small business automate with AI"
   (sorting guide: automate, assist, keep human; what the ad platforms' AI now does by default; rules; 30-day plan).
   Deliberately does NOT cover getting recommended by ChatGPT or Google AI Overviews: that's
   show-up-in-chatgpt-ai-search-aeo and ai-overviews-local-search-houston, linked instead.
2. spring-cleaning-your-digital-marketing: "digital marketing audit checklist / yearly marketing cleanup"
   (room-by-room checklist with time estimates: logins and ownership, GBP, listings, website, tracking, ads,
   email, content, subscriptions; when to do it in Houston).

Research:
- U.S. Census Bureau, "Large Firms With at Least 20 Employees Biggest AI Users" (May 2026): 17% to 20% of US
  businesses used AI Dec 2025 to May 2026; 37% of firms with 250+ employees; under 20% of firms with 4 or fewer
  employees; no significant change for firms under 20 employees.
- U.S. Chamber of Commerce, Empowering Small Business 2025 (Aug 18, 2025): 58% of small businesses say they use
  generative AI, up from 40% in 2024.
- Google Search Central, guidance on using generative AI content: scaled content abuse, fact-check, review
  metadata (titles, descriptions, structured data, alt text); Merchant Center AI image metadata.
- Search Engine Land: Google auto-upgrades Search campaigns using automatically created assets and campaign-level
  broad match to AI Max from Sept 1, 2026.
- Google Ads blog (Apr 15, 2026, updated June 11, 2026): DSA upgrade to AI Max; DSA sunset delayed to Feb 2027.
- Google blog, AI Max turns 1 (Apr 30, 2026): AI Brief for messaging guidelines; text guidelines carry over.
- Campaign Asia citing WSJ (2025): Meta aims to let brands fully create and target ads with AI by end of 2026.
- Search Engine Land: Meta generative AI ad tools (branding, image to video, video highlights).
- Search Engine Journal (June 10, 2026): Business Profile connection in the Gemini app drafts review replies,
  updates hours, flags unanswered questions or unset holiday hours.
- Sidley: FTC final rule on fake reviews (announced Aug 14, 2024; effective Oct 21, 2024) bans fake reviews and
  testimonials including AI-generated ones.
- FCC: declaratory ruling that AI-generated voices are "artificial" under the TCPA (Feb 2024; Cooley summary).
- U.S. Copyright Office, AI report Part 2 (Jan 29, 2025): prompts alone don't establish authorship.
- Haynes Boone: Texas Responsible AI Governance Act (HB 149), effective Jan 1, 2026; AG-only enforcement, 60-day
  cure, $10,000 to $200,000 per violation; intent-based prohibitions; NIST framework safe harbor.
- OpenAI business data page: business plans not used for training by default.
- Google Ads help: accounts inactive more than 15 months with no spend are canceled.
- Google Analytics help, Data retention: 2 or 14 months for standard properties; affects explorations and funnels.
- Search Engine Roundtable (Dec 15, 2025): Q&A removed from Google Maps in favor of the AI Ask button.
- Gmail email sender guidelines: all senders SPF or DKIM; 5,000+/day SPF, DKIM and DMARC plus one-click
  unsubscribe; spam rate under 0.3%; effective Feb 1, 2024.
- ICANN blog: renewal reminders about one month and one week before expiration; 30-day redemption grace period.
- Texas Tribune (July 2024): about 2.26 million CenterPoint outages after Hurricane Beryl.
Competitor/PAA phrasing read for "how can small businesses use AI for marketing", "what should I automate with AI",
"AI tools for small business 2026", "digital marketing audit checklist", "marketing spring cleaning checklist",
"how often should I audit my marketing".
"""

A = lambda url, name: f'<a href="{url}" target="_blank" rel="noopener">{name}</a>'  # noqa: E731

SRC = {
    "census": A("https://census.gov/library/stories/2026/05/ai-use-businesses.html", "the Census Bureau’s Business Trends and Outlook Survey"),
    "chamber": A("https://www.uschamber.com/technology/artificial-intelligence/u-s-chambers-latest-empowering-small-business-report-shows-majority-of-businesses-in-all-50-states-are-embracing-ai", "U.S. Chamber of Commerce’s 2025 small business report"),
    "gai": A("https://developers.google.com/search/docs/fundamentals/using-gen-ai-content", "Google’s guidance on generative AI content"),
    "aimax": A("https://searchengineland.com/google-to-auto-upgrade-some-search-campaigns-to-ai-max-484428", "began auto-upgrading Search campaigns to AI Max"),
    "dsa": A("https://blog.google/products/ads-commerce/dsa-upgrade-to-ai-max-2026/", "Google’s AI Max upgrade timeline"),
    "brief": A("https://blog.google/products/ads-commerce/ai-max-new-features/", "AI Brief"),
    "metaauto": A("https://www.campaignasia.com/article/meta-aims-to-fully-automate-ad-creation-with-ai-by-2026/502831", "reported by The Wall Street Journal"),
    "metatools": A("https://searchengineland.com/meta-generative-ai-tools-automated-video-branding-creative-ads-457221", "Meta’s generative ad tools"),
    "gemini": A("https://www.searchenginejournal.com/google-is-adding-business-profile-tools-to-the-gemini-app/578824/", "Business Profile tools in the Gemini app"),
    "ftc": A("https://www.sidley.com/en/insights/newsupdates/2024/08/us-ftcs-new-rule-on-fake-and-ai-generated-reviews-and-social-media-bots", "FTC’s rule on fake reviews"),
    "fcc": A("https://www.fcc.gov/document/fcc-makes-ai-generated-voices-robocalls-illegal", "the FCC ruled"),
    "fcc2": A("https://www.cooley.com/news/insight/2024/2024-02-15-fcc-ai-generated-robocalls-illegal-under-the-tcpa", "February 2024"),
    "copyright": A("https://copyright.gov/newsnet/2025/1060.html", "the U.S. Copyright Office"),
    "traiga": A("https://www.haynesboone.com/news/publications/texas-responsible-artificial-intelligence-governance-act-what-businesses-need-to-know", "Texas Responsible Artificial Intelligence Governance Act"),
    "openai": A("https://openai.com/business-data/", "OpenAI says"),
    "gcancel": A("https://support.google.com/google-ads/answer/7619129?hl=en", "Google cancels accounts"),
    "ga4ret": A("https://support.google.com/analytics/answer/7667196?hl=en-GB", "GA4’s data retention setting"),
    "qa": A("https://www.seroundtable.com/google-maps-qa-feature-ask-40594.html", "replaced the Q&amp;A section in Maps"),
    "gmail": A("https://support.google.com/mail/answer/81126?hl=en", "Gmail’s sender guidelines"),
    "icann": A("https://www.icann.org/en/blogs/details/do-you-have-a-domain-name-heres-what-you-need-to-know-7-12-2018-en", "ICANN’s registrant guidance"),
    "beryl": A("https://www.texastribune.org/2024/07/08/hurricane-beryl-texas-damage-updates-rain/", "about 2.26 million CenterPoint outages"),
}

L = lambda href, text: f'<a href="{href}">{text}</a>'  # noqa: E731

P1 = "/blog/ai-and-your-business-2026/"
P2 = "/blog/spring-cleaning-your-digital-marketing/"

POSTS = [
    # ------------------------------------------------------------------ post 1: AI for small business marketing
    {
        "slug": "ai-and-your-business-2026",
        "date": "2026-03-26",
        "modified": "2026-11-28",
        "title": "AI for Small Businesses in 2026: What to Automate in Your Marketing (and What to Keep Human)",
        "seo_title": "AI for Small Businesses in 2026: What to Automate",
        "desc": "A practical guide for Houston and The Woodlands owners: which marketing jobs to hand to AI, which to keep human, the rules that apply and a 30-day plan.",
        "category": "Strategy",
        "icons": ["Google Ads", "Meta", "Google Business Profile"],
        "art": "b2",
        "hero": "bolt",
        "hero_alt": "Illustration of a lightning bolt for a guide to using AI in small business marketing in Houston and The Woodlands",
        "related": ["show-up-in-chatgpt-ai-search-aeo", "ai-overviews-local-search-houston", "content-marketing-service-businesses"],
        "sections": [
            (None, f"""<p>Two numbers that don’t agree. The {SRC['chamber']} says 58% of small businesses use generative AI. {SRC['census']}, which uses a stricter measure of whether firms are using AI in how they operate, put the share of all US businesses between 17% and 20% from December 2025 through May 2026, and under 20% for firms with four or fewer employees.</p>
<p>Both are probably right. Plenty of owners in Houston and The Woodlands have asked ChatGPT to write a Facebook post. Far fewer have changed how the work gets done each week. That gap is where the time savings live, and also where most of the mistakes happen.</p>
<p><b>Short answer:</b> Use AI for marketing jobs that are repetitive, easy to check and cheap to get wrong: first drafts, ad copy variations, summaries, translations you have reviewed, spreadsheet cleanup. Keep humans on anything that makes a promise, speaks for a customer, touches private data or goes public unread. Then check what Google’s and Meta’s own AI changed in your ad accounts.</p>
<!--fig:adoption-->
<p>This post is about running your marketing with AI tools. If your question is how to get ChatGPT or Google’s AI answers to recommend your business, that’s a different job, and we cover it in {L('/blog/show-up-in-chatgpt-ai-search-aeo/', 'how to show up in ChatGPT and AI search')} and {L('/blog/ai-overviews-local-search-houston/', 'what AI Overviews mean for local search in Houston')}.</p>"""),

            ("How should a small business use AI for marketing in 2026?", f"""<p>Sort every task into one of three buckets before you open a tool. We use a simple test: how bad is it if the output is wrong, and how fast would you notice?</p>
<p><b>Automate</b> the jobs where a mistake is cheap and obvious. Reformatting a lead list, writing ten headline variations you’ll pick from, turning a call recording into a summary, pulling the questions customers asked most often this month out of your inbox.</p>
<p><b>Assist</b> the jobs where AI writes a first draft and a person who knows the business finishes it. Blog posts, Google Business Profile updates, email newsletters, review replies, service page copy, Spanish versions of your ads.</p>
<p><b>Keep human</b> the jobs where a wrong answer costs money, trust or a legal problem. Quotes and prices, anything a customer will read as a promise, medical or legal claims, reviews and testimonials, outbound calls, and the final yes on anything published under your name.</p>
<!--fig:sort-->
<p>Here’s how common marketing tasks land for a typical local service business. Your list will shift a bit by industry: a dental office in Sugar Land has stricter limits on patient data than a landscaper in Magnolia.</p>
<div class="bp-tbl"><table>
<thead><tr><th>Task</th><th>Bucket</th><th>Why</th></tr></thead>
<tbody>
<tr><td>Ad headline and description variations</td><td>Automate, then pick</td><td>You choose from the list; bad options just don’t get used</td></tr>
<tr><td>Summarizing call recordings or chat logs</td><td>Automate</td><td>Easy to spot-check against the original</td></tr>
<tr><td>Cleaning and deduplicating lead lists</td><td>Automate</td><td>Mistakes show up as obvious formatting errors</td></tr>
<tr><td>Spreadsheet formulas and simple reports</td><td>Automate</td><td>Test the formula on five rows before trusting it</td></tr>
<tr><td>Social captions and Business Profile posts</td><td>Assist</td><td>AI gets tone close; you fix prices, dates and towns</td></tr>
<tr><td>Blog posts and service pages</td><td>Assist</td><td>Needs real expertise and examples AI doesn’t have</td></tr>
<tr><td>Review replies</td><td>Assist</td><td>Draft fast, but the customer should hear a person</td></tr>
<tr><td>Spanish-language ads and pages</td><td>Assist</td><td>Have a fluent speaker read it before it runs</td></tr>
<tr><td>Images for ads</td><td>Assist, carefully</td><td>Fine for backgrounds; never fake your own work</td></tr>
<tr><td>Quotes, prices, guarantees</td><td>Keep human</td><td>An invented number becomes your number</td></tr>
<tr><td>Customer reviews and testimonials</td><td>Keep human</td><td>Writing them with AI is illegal, full stop</td></tr>
<tr><td>Outbound calls with an AI voice</td><td>Keep human</td><td>Federal consent rules apply</td></tr>
<tr><td>Final approval on anything public</td><td>Keep human</td><td>Someone with their name on the business reads it</td></tr>
</tbody></table></div>"""),

            ("Which marketing jobs is AI good at right now?", f"""<p>The jobs that work best are boring. That’s a compliment. Nobody misses writing the fourth version of the same “we’re open Saturday” post.</p>
<!--fig:firstjobs-->
<p><b>Ad copy variations.</b> A Google responsive search ad can hold up to 15 headlines. Plenty of small accounts run with five, and three of them say the company name. Give an AI tool your services, service area, real differentiators and the character limit (30 for headlines, 90 for descriptions), ask for 25 options, and keep the eight that sound like you.</p>
<p><b>Turning one thing into five.</b> Record a two-minute phone video of your foreman explaining why Houston’s clay soil makes slab foundations shift. AI can turn the transcript into a caption, a Business Profile post, an email paragraph and an outline for a longer article. Your expertise, its formatting.</p>
<p><b>Summaries you’d never have time to read.</b> Paste in 40 lead form submissions from last month (with names and phone numbers removed) and ask what services people requested, which towns they’re in, and which questions come up most. You’ll often learn that half your Katy leads ask about financing, which tells you what the ad should say.</p>
<p><b>Review reply drafts.</b> A prompt we like, adapted for any business:</p>
<blockquote><p>“Draft a reply under 60 words to this Google review. Thank them by first name, mention the specific thing they praised, don’t repeat any health or personal details they shared, and don’t offer a discount. Sound like a local owner, not a corporation.”</p></blockquote>
<p>Then read it and change at least one sentence. Google’s Gemini app can now connect to your Business Profile and draft replies, update hours and flag unanswered questions, according to Search Engine Journal’s coverage of the {SRC['gemini']} in June 2026. Handy. Still read before you post. Our {L('/blog/complete-guide-google-reviews/', 'complete guide to Google reviews')} covers what a good reply does.</p>
<p><b>The tedious technical stuff.</b> Writing a regular expression for a GA4 filter, explaining an error message in Google Tag Manager, building a pivot table that counts leads by ZIP code. AI is a patient tutor for the parts of marketing that used to require calling your nephew.</p>"""),

            ("What the ad platforms’ AI now does for you, asked or not", f"""<p>This is the section most owners skip, and it’s the one costing money. You may not use any AI tools yourself. Google and Meta are using theirs on your account anyway.</p>
<p>Starting September 1, 2026, Google {SRC['aimax']} if they used automatically created assets or campaign-level broad match. For campaigns with automatically created assets, search term matching and text customization were switched on by default. In plain English: Google can now match your ads to searches beyond your keywords and write parts of your ad text itself. Under {SRC['dsa']}, Dynamic Search Ads are set to be sunset and auto-upgraded in February 2027.</p>
<p>None of that is automatically bad. Plenty of accounts do fine on AI Max. The problem is a Woodlands roofing company that suddenly shows up for “roofing jobs Houston” or “DIY shingle repair,” with ad text promising something the owner never wrote. Google added {SRC['brief']}, a Gemini-powered way to set messaging guidelines and say what ads should not say. Use it.</p>
<!--fig:aimax-->
<p>Meta is further along. Its Advantage+ suite already applies {SRC['metatools']} such as automatic branding, image-to-video and video highlights, and Meta aims to let brands create and target ads entirely with AI by the end of 2026, as {SRC['metaauto']}. Check the creative enhancements toggles on every ad. It’s common to find AI-added music, cropped product shots and generated backgrounds the owner never noticed.</p>
<p>If you’re running Google Ads yourself, our {L('/blog/small-business-guide-google-ads-2026/', 'small business guide to Google Ads in 2026')} walks through the settings, and {L('/blog/performance-max-vs-search-campaigns-local/', 'Performance Max vs. Search for local businesses')} covers the most automated campaign type.</p>"""),

            ("What should a small business never hand to AI?", f"""<p>Some of these are judgment calls. Some are the law.</p>
<p><b>Reviews and testimonials.</b> The {SRC['ftc']}, effective October 21, 2024, bans businesses from creating or buying fake consumer reviews and testimonials, AI-generated ones included. “Have ChatGPT write five reviews and ask customers to post them” is the exact scenario the rule was written for. Details in our post on {L('/blog/fake-reviews-rule-local-businesses/', 'the fake reviews rule')}.</p>
<p><b>AI voices calling customers.</b> In {SRC['fcc2']}, {SRC['fcc']} that AI-generated voices count as “artificial” under the Telephone Consumer Protection Act. Calls using them need the called party’s prior express consent unless an exemption applies. An AI receptionist answering your inbound calls is a different situation from an AI dialer calling a purchased list. Talk to your attorney before you try the second one.</p>
<p><b>Customer data in consumer tools.</b> Don’t paste patient names, addresses or payment details into a free chatbot. If you want AI working on real customer records, use a business plan with clear data terms; for example, {SRC['openai']} it doesn’t train on data from its business products by default. Read the terms for whichever tool you pick.</p>
<p><b>Prices, timelines and guarantees.</b> AI tools fill gaps with plausible numbers. A drafted post that says “same-day AC repair anywhere in Montgomery County” becomes a promise the moment it goes live. When you need a placeholder, make the tool write “[your price]” and fill it yourself.</p>
<p><b>Your face and your work.</b> AI-generated “before and after” photos of a kitchen remodel, a smile or a lawn are deceptive, and customers figure it out at the first appointment. Use AI to remove a trash can from a real photo. Don’t use it to invent the job.</p>
<p><b>A logo you plan to protect.</b> {SRC['copyright']} said in January 2025 that prompts alone don’t make someone the author of an AI output. A logo generated entirely from a prompt may be hard to protect, so have a designer create or substantially rework it. Our {L('/services/creative-branding/', 'branding team')} does that work.</p>"""),

            ("Is AI-written content bad for SEO?", f"""<p>Not by itself. {SRC['gai']} says AI can help with research and structure, but using it to mass-produce pages that add no value can violate the spam policy on scaled content abuse. It also tells publishers to fact-check AI content and review the metadata (titles, descriptions, structured data, image alt text), since those show up in search results.</p>
<p>The pattern that gets local businesses in trouble is predictable. Someone generates 40 city pages: “Plumber in Spring,” “Plumber in Tomball,” “Plumber in Humble,” each a lightly reworded copy of the last. Nobody reads them, and Google treats them the way you’d expect. A real page for each area you serve, with jobs you did there, the permit office, the soil or drainage quirks and real reviews from that town, is a different thing. Our post on {L('/blog/power-of-local-landing-pages/', 'local landing pages')} shows what goes on one.</p>
<p>What AI can’t supply is the stuff that makes content rank and convert: the story about the Kingwood homeowner whose drain line was full of tree roots, the photo from the job, the opinion about which brand of water heater fails first in hard Houston water. Draft with AI if it helps you get started. The useful part still has to come from you. Our {L('/blog/content-marketing-service-businesses/', 'content marketing guide for service businesses')} goes deeper.</p>
"""),

            ("Does Texas have AI laws that affect my marketing?", f"""<p>Yes, though for most local marketing the impact is small. The {SRC['traiga']} (House Bill 149) took effect January 1, 2026. According to Haynes Boone’s summary, it bars businesses from using AI to intentionally incite violence or crime, infringe individual rights or unlawfully discriminate, and it puts heavier disclosure duties on government agencies than on private companies.</p>
<p>Enforcement belongs to the Texas Attorney General alone. There’s no private right of action, businesses get 60 days to cure an alleged violation, and civil penalties range from $10,000 to $200,000 per violation. Following a recognized framework like NIST’s AI Risk Management Framework gives a safe harbor from those penalties.</p>
<p>For a restaurant in Hughes Landing writing Instagram captions with AI, none of this changes much. Where you should slow down: AI used to screen job applicants, set prices by customer, or make decisions about people in health care, lending or housing. That’s attorney territory, and federal rules on hiring and lending already apply there regardless of AI.</p>"""),

            ("How much time can AI save a small business on marketing?", f"""<p>Less than the demo videos claim, more than skeptics think. For an owner-operator doing their own marketing, the savings usually come from a handful of weekly chores rather than one big replacement.</p>
<!--fig:hours-->
<p>The trap is spending the saved time babysitting tools. If you set up an AI scheduling app, an AI review tool, an AI chatbot and an AI email writer in one month, you’ll spend the next month fixing their output. Add one at a time and give each a month before deciding if it earned its subscription.</p>
<p>On cost, most of the business-tier chat assistants and writing tools are billed per user per month, and many marketing platforms now bundle AI features into plans you already pay for. Check those first before buying anything new. A once-a-year sweep of tool subscriptions belongs in your {L(P2, 'digital marketing spring cleaning')}, and AI subscriptions pile up quickly.</p>"""),

            ("A 30-day plan to put AI to work in a Houston small business", f"""<p>Start with a one-page fact sheet that every AI tool you use gets pasted in first. Most bad AI marketing output comes from a tool that doesn’t know basic facts, so it invents them. Ours includes:</p>
<ul>
<li>Exact business name, address, phone and hours</li>
<li>Services you offer and services you don’t (this one prevents a lot of embarrassment)</li>
<li>The towns and ZIP codes you actually serve</li>
<li>Prices or price ranges you’re comfortable publishing, or “[your price]”</li>
<li>Licenses, certifications and warranty terms, word for word</li>
<li>Words you never use and claims you never make</li>
<li>Two or three paragraphs you wrote that sound like you</li>
</ul>
<!--fig:area-->
<p>Service area is the fact AI gets wrong most often. Ask a chatbot to write a post for a Woodlands pest control company and it will cheerfully add Galveston and Pearland. Spell out where you go and where you don’t.</p>
<!--fig:plan-->
<p>By day 30 you should know which two or three uses actually saved time, and you’ll have a shared fact sheet and prompt library the whole team uses. That’s a better outcome than a dozen half-adopted tools.</p>"""),

            ("Mistakes we see with AI in small business marketing", f"""<p><b>Publishing without reading.</b> The most common one. It takes one unread draft to promote a holiday sale on the wrong date or list a service you stopped offering two years ago.</p>
<p><b>Letting the ad platforms run unsupervised.</b> Automation in Google and Meta works best when it’s fed accurate conversion data. If your account counts every page view as a conversion, AI bidding will chase page views. Fix tracking first, using our guide to {L('/blog/track-form-submissions-phone-calls-ga4-google-ads/', 'tracking forms and calls in GA4 and Google Ads')}.</p>
<p><b>Using AI for the customer conversation.</b> A chatbot that answers “what are your hours?” is fine. One that tries to quote a $14,000 roof replacement is not. Response speed still wins most local jobs, and a human calling back in five minutes beats a bot chatting for twenty. See {L('/blog/speed-to-lead-response-time-follow-up-crm/', 'speed to lead')}.</p>
<p><b>Sounding like everyone else.</b> When every HVAC company in Cypress uses the same tool with the same prompt, the posts start to read the same. Your voice, your photos and your opinions are what separate you.</p>
<p>We use AI every day at First Byte for drafting, analysis and production, with strategists and creatives making the calls. If you’d like help setting up AI-assisted marketing that still sounds like your business, or want a second look at what Google’s and Meta’s automation is doing in your accounts, <a href="/contact/">get in touch</a> and a senior strategist will build a plan around your goals.</p>"""),
        ],
        "faq": [
            ("What are the best AI tools for small business marketing in 2026?",
             "The tool matters less than the job you give it. Most small businesses get the most value from a general AI assistant for drafting and summaries, the AI features already inside Google Ads, Meta and their email platform, and Google's Gemini connection to their Business Profile. Start with what you already pay for, add one new tool at a time and keep a human reviewing anything customers will see."),
            ("Can I use ChatGPT to write my Google Business Profile posts in The Woodlands?",
             "Yes, as a first draft. Give it a fact sheet with your real hours, services, prices and the towns you serve, such as The Woodlands, Spring and Conroe, so it doesn't invent details. Then edit the draft so it sounds like you, add a real photo from a recent job and check dates and offers before posting. Google cares that posts are accurate and useful, not who typed them."),
            ("Is it legal to use AI to write customer reviews or testimonials?",
             "No. The FTC's rule on consumer reviews and testimonials, in effect since October 21, 2024, bans businesses from creating, buying or spreading fake reviews, including ones written by AI. You can use AI to draft your replies to real reviews or to write a polite message asking real customers for a review, but the review itself has to come from an actual customer describing their actual experience."),
            ("Should a Houston small business use an AI phone receptionist?",
             "It can work for answering inbound calls after hours, booking simple appointments and taking messages, especially for busy trades in Houston where missed calls go straight to a competitor. Test it on your own phone first, make sure it hands urgent calls to a person and never quotes prices it can't honor. Outbound AI-voice calls are different: federal TCPA consent rules apply, so get legal advice first."),
            ("Will AI replace my marketing agency or in-house marketer?",
             "It replaces some of the typing, not the judgment. AI drafts copy and summarizes data quickly, but someone still has to decide which services to push, set budgets, check what Google's and Meta's automation is doing, fix tracking and make sure everything sounds like your business. Many owners use AI to handle routine posts themselves and pay specialists for strategy, ads management and creative."),
        ],
        "figures": {
            "adoption": {
                "type": "stats",
                "title": "How many businesses actually use AI?",
                "stats": [["58%", "of small businesses say they use generative AI (U.S. Chamber, 2025)"], ["17-20%", "of all US businesses used AI, Dec 2025 to May 2026 (Census)"], ["37%", "of firms with 250+ employees reported using AI (Census)"]],
                "note": "Sources: U.S. Chamber of Commerce Empowering Small Business 2025; U.S. Census Bureau Business Trends and Outlook Survey, May 2026.",
                "alt": "Stats on AI adoption by small businesses compared with all US businesses, for owners in Houston and The Woodlands",
                "caption": "Trying a chatbot and changing how marketing gets done are two different measures.",
            },
            "sort": {
                "type": "compare",
                "title": "Hand it to AI, or keep a person on it?",
                "left": {"title": "Keep a human on it", "items": ["Quotes, prices and guarantees", "Reviews and testimonials", "Outbound calls with an AI voice", "Medical, legal or financial claims", "Anything with customer personal data", "Final approval before publishing"]},
                "right": {"title": "Good jobs for AI", "items": ["Ad headline and description variations", "Summaries of calls, chats and forms", "First drafts of posts and emails", "Review reply drafts you edit", "Lead list cleanup and formulas", "Turning one video into five posts"]},
                "alt": "Comparison of marketing tasks to hand to AI versus tasks to keep human for small businesses in Houston and The Woodlands",
                "caption": "The test: how costly is a wrong answer, and how quickly would you notice it?",
            },
            "firstjobs": {
                "type": "checklist",
                "title": "Good first AI jobs for a small business",
                "sub": "Low risk, easy to check, useful every week",
                "items": ["25 headline options for one Google ad group", "Weekly summary of lead form submissions", "Draft replies to this week’s Google reviews", "Captions from a short job-site video", "Spanish draft of your top ad, then a fluent review", "FAQ list from the questions customers actually ask", "Clean and deduplicate last month’s lead list", "A formula that counts leads by ZIP code"],
                "alt": "Checklist of first AI marketing tasks for small businesses in The Woodlands and Houston",
                "caption": "Start where a bad output simply gets ignored, not published.",
            },
            "aimax": {
                "type": "steps",
                "title": "Five checks after Google’s AI Max upgrade",
                "sub": "For Search campaigns upgraded automatically from September 2026",
                "steps": [["See what’s on", "Open campaign settings and note which AI Max features are enabled: search term matching, text customization, final URL expansion."], ["Read search terms", "Review the search terms report weekly for the first month and add negatives like jobs, DIY, free and towns you don’t serve."], ["Set guidelines", "Use text guidelines or AI Brief to block claims you can’t make, such as prices, 24/7 service or guarantees."], ["Limit landing pages", "Exclude careers, blog and policy pages from final URL expansion so ads land on service pages."], ["Judge on leads", "Compare cost per real lead before and after the upgrade, using tracked calls and forms."]],
                "alt": "Steps to review Google Ads AI Max settings for a small business advertising in Houston and The Woodlands",
                "caption": f"Timeline from {SRC['dsa']}. Settings names may shift as Google updates the interface.",
            },
            "hours": {
                "type": "bars",
                "title": "Where an owner’s marketing hours go, before and after AI",
                "sub": "Hours per week for an owner-operator doing their own marketing",
                "items": [["Social and Business Profile posts, before", 3, "3 hrs"], ["Social and Business Profile posts, with AI", 1.25, "1.25 hrs"], ["Review replies, before", 1, "1 hr"], ["Review replies, with AI", 0.5, "0.5 hrs"], ["Reading leads and reports, before", 2, "2 hrs"], ["Reading leads and reports, with AI", 0.75, "0.75 hrs"]],
                "highlight": [1, 3, 5],
                "note": "Illustrative example. Your savings depend on how much you review and edit, which you should.",
                "alt": "Bar chart of illustrative weekly marketing hours saved with AI for a small business owner in The Woodlands, Houston",
                "caption": "Savings come from many small chores, not one big replacement.",
            },
            "area": {
                "type": "map",
                "title": "Tell AI where you actually work",
                "sub": "Example service area for a home service company based in The Woodlands",
                "highlight": ["The Woodlands", "Spring", "Conroe", "Shenandoah", "Tomball", "Magnolia", "Montgomery"],
                "note": "Illustrative example. Put the real list of towns and ZIP codes in your AI fact sheet.",
                "alt": "Map of an example service area around The Woodlands, Spring, Conroe and Tomball for AI marketing prompts in Greater Houston",
                "caption": "Left alone, AI tools happily add Pearland, Galveston and anywhere else that sounds nearby.",
            },
            "plan": {
                "type": "steps",
                "title": "30 days to useful AI in your marketing",
                "sub": "One owner or office manager, a few hours a week",
                "steps": [["Week 1: fact sheet", "Write the one-page fact sheet: services, area, prices, licenses, banned claims, your voice."], ["Week 1: check the ad accounts", "Review AI Max and Meta creative enhancement settings; fix anything you didn’t approve."], ["Week 2: one drafting job", "Use AI for Business Profile posts and review reply drafts. Edit every one."], ["Week 3: one analysis job", "Summarize last month’s leads and calls. Look for towns, services and objections."], ["Week 4: keep or cut", "Keep what saved time without adding cleanup. Save your best prompts for the team."]],
                "alt": "Thirty-day plan for adding AI to small business marketing in Houston and The Woodlands",
                "caption": "Add one use at a time, and give each one a month before you decide.",
            },
        },
    },

    # ------------------------------------------------------------------ post 2: spring cleaning checklist
    {
        "slug": "spring-cleaning-your-digital-marketing",
        "date": "2026-03-19",
        "modified": "2026-11-28",
        "title": "Spring Cleaning Your Digital Marketing: A Yearly Checklist for Houston and The Woodlands Businesses",
        "seo_title": "Spring Cleaning Your Digital Marketing: Yearly Checklist",
        "desc": "A room-by-room yearly marketing cleanup for Houston and The Woodlands businesses: logins, Google Business Profile, website, tracking, ads, email and tools.",
        "category": "Strategy",
        "icons": ["Google Business Profile", "Google Analytics", "Search Console"],
        "art": "b5",
        "hero": "tools",
        "hero_alt": "Illustration of tools for a yearly digital marketing cleanup checklist for businesses in Houston and The Woodlands",
        "related": ["local-seo-checklist-the-woodlands", "who-owns-google-ads-account-switch-agencies", "track-form-submissions-phone-calls-ga4-google-ads"],
        "sections": [
            (None, f"""<p>Marketing rarely breaks all at once. It rots. A contact form stops sending email after a plugin update. The web designer who registered your domain in 2017 changes jobs. Your Google Business Profile still lists the hours from before you added Saturday crews. Nothing alarms you, and leads slowly get more expensive.</p>
<p><b>Short answer:</b> A digital marketing spring cleaning is a once-a-year review that takes most small businesses four to six hours. Confirm you own every account, update your Google Business Profile and listings, test every form and tracked phone number, prune ad campaigns and tools you don’t use, check email authentication and refresh your best pages.</p>
<p>This is the checklist we’d hand a Houston or The Woodlands owner who wants to do it themselves. It’s organized like cleaning a house, one room at a time, with a rough time for each. Bring a laptop, your phone, a coffee and the company credit card statement.</p>
<!--fig:rooms-->"""),

            ("What should a digital marketing audit checklist include?", f"""<p>Nine rooms. You can do them in one long afternoon or spread them over a week of lunch hours. Do them in this order, because the first room decides whether you can fix the others.</p>
<div class="bp-tbl"><table>
<thead><tr><th>Room</th><th>Rough time</th><th>What you’re checking</th></tr></thead>
<tbody>
<tr><td>1. Logins and ownership</td><td>60 min</td><td>You own the domain, website, Google and Meta accounts, with two admins each</td></tr>
<tr><td>2. Google Business Profile</td><td>30 min</td><td>Hours, holiday hours, services, categories, photos, questions</td></tr>
<tr><td>3. Listings and directories</td><td>30 min</td><td>Name, address, phone and service area match everywhere</td></tr>
<tr><td>4. Website</td><td>45 min</td><td>Outdated info, broken pages, speed, forms, plugins</td></tr>
<tr><td>5. Tracking</td><td>30 min</td><td>Every form and tracked number records a lead</td></tr>
<tr><td>6. Ad accounts</td><td>45 min</td><td>Search terms, locations, automation settings, billing</td></tr>
<tr><td>7. Email and texting</td><td>20 min</td><td>List health, authentication, unsubscribe</td></tr>
<tr><td>8. Content</td><td>30 min</td><td>Refresh the pages that already bring traffic</td></tr>
<tr><td>9. Tools and subscriptions</td><td>20 min</td><td>Cancel what nobody uses</td></tr>
</tbody></table></div>
<p>Times are our estimates for a single-location business. A multi-location practice or a company running ads in three platforms will need more. If you only have one hour, do room 1 and room 5. Losing access to an account and losing track of leads are the two problems that cost the most to fix later.</p>"""),

            ("Room 1: Do you own your marketing accounts?", f"""<p>Start with a list of every account your marketing depends on, who the admin is, and which email address it’s tied to. You’ll be surprised how many are tied to an ex-employee’s Gmail or a former agency.</p>
<!--fig:owners-->
<p>Three rules for every account. The business owns it, meaning the login is a company email you control. There are at least two admins, so one person leaving or getting locked out doesn’t take the account with them. And two-step verification is on.</p>
<p><b>The domain comes first.</b> If someone else controls your domain registrar, they control your website and often your email. {SRC['icann']} says registrars send renewal reminders about one month and one week before expiration. If those go to a dead inbox, you won’t see them. Once a domain is deleted, there’s a 30-day redemption grace period, and after that it can be gone for good. Turn on auto-renew, update the contact email, and renew for several years if your registrar allows it. If a former designer holds it, our post on {L('/blog/get-website-domain-back-from-web-designer/', 'getting your domain back from a web designer')} walks through the steps.</p>
<p><b>Remove people who left.</b> Go through user lists in Google Ads, GA4, Tag Manager, Search Console, your Business Profile and Meta Business Suite. Ex-employees, freelancers from two years ago and agencies you fired should all go. Agencies should be added as users or managers, never as owners of your accounts; see {L('/blog/who-owns-google-ads-account-switch-agencies/', 'who owns your Google Ads account')}.</p>
<p><b>Old dormant accounts.</b> {SRC['gcancel']} automatically when they’ve been inactive for more than 15 months with no spend. If you paused ads in 2025 and plan to restart, know that the account may need reactivating. Meta ad accounts get disabled for their own reasons; our {L('/blog/meta-ad-account-disabled-restricted-fix/', 'guide to disabled Meta ad accounts')} covers prevention.</p>"""),

            ("Room 2: Your Google Business Profile", f"""<p>For most local businesses in Greater Houston, the Business Profile brings more calls than the website does. It also drifts the fastest, because Google and the public can suggest edits.</p>
<ul>
<li><b>Hours and special hours.</b> Regular hours, then special hours for every holiday through the next year. Set them by date in advance.</li>
<li><b>Categories and services.</b> Your primary category is one of the strongest ranking signals you control on the profile. Check it still matches what you sell most, and that the services list includes what you added this year.</li>
<li><b>Photos.</b> Add a dozen new ones: crew, trucks, finished jobs, storefront. Delete the ones showing a building you moved out of.</li>
<li><b>Questions.</b> In December 2025 Google {SRC['qa']}, replacing it with an AI-powered Ask button that answers from your business information and reviews. You can still answer questions in the profile’s back end. More importantly, make sure your website FAQ and services pages answer the common questions plainly, since that’s what the AI draws on.</li>
<li><b>Edits you didn’t make.</b> Look for suggested changes to your phone, website, hours or address. Reverse anything wrong.</li>
</ul>
<p>Google’s {SRC['gemini']}, rolling out since June 2026, can flag unset holiday hours and unanswered questions if you connect your profile. Useful as a reminder, not as a replacement for this walk-through. For the full playbook, see {L('/blog/google-business-profile-number-one-asset/', 'why your Business Profile is your number one asset')} and {L('/blog/rank-in-google-map-pack-houston/', 'how to rank in the Google map pack in Houston')}.</p>"""),

            ("Room 3: Listings, directories and your service area", f"""<p>Search your business name plus your phone number, then your business name plus your old phone number if you’ve ever changed it. Every listing with old details is a small vote of confusion. Check at least Apple Business Connect, Bing Places, Yelp, Facebook, Nextdoor, the Better Business Bureau, your chamber of commerce and any industry directories you’re on.</p>
<p>The detail people miss is service area. Over a few years, businesses grow into new suburbs and stop going to others, and the listings never catch up.</p>
<!--fig:area-->
<p>Picture a pest control company that started in Kingwood and Humble, opened a second crew in The Woodlands, and stopped taking jobs south of Beltway 8. If its Business Profile, Yelp page and Facebook page still list Pearland and Clear Lake, it’ll keep getting calls it has to turn down, while the towns it actually serves are under-listed. Our {L('/blog/local-seo-checklist-the-woodlands/', 'local SEO checklist for The Woodlands')} covers the listing work in more detail.</p>"""),

            ("Room 4: Walk your website on a phone", f"""<p>Most of your visitors are on a phone, so do this room on yours, ideally on cellular data rather than office Wi-Fi. Open the homepage and your top three service pages and look for anything that would make a stranger hesitate.</p>
<!--fig:walk-->
<p>Behind the scenes, ask whoever maintains the site four questions. When were WordPress (or your platform) and plugins last updated? When was the last backup, and has anyone tested restoring it? When does the SSL certificate renew? Who gets the alert if the site goes down? If the answers are vague, read {L('/blog/website-maintenance-cost-houston/', 'what website maintenance costs in Houston')}.</p>
<p>Speed matters more than most owners expect, and it degrades over time as photos and plugins pile up. Our post on {L('/blog/how-fast-should-your-website-load/', 'how fast your website should load')} explains what to measure. If the walk-through turns up more than a few problems, it may be time to look at {L('/blog/signs-your-website-needs-a-redesign/', 'the signs a website needs a redesign')}.</p>"""),

            ("Room 5: Is your tracking still working?", f"""<p>This is the room where the most damage tends to hide. Tracking breaks quietly. A site redesign drops the Google Ads conversion tag. A call tracking number keeps ringing but stops forwarding to the right phone. A form plugin update changes the thank-you page, and GA4 stops counting leads. The ad platforms keep spending, now optimizing toward nothing.</p>
<p>Test every lead path yourself, start to finish.</p>
<!--fig:leadtest-->
<p>While you’re in GA4, check {SRC['ga4ret']}. Standard properties can keep event and user data for 2 months or 14 months, and it affects explorations and funnel reports. Set it to 14 months so you can compare this spring with last spring.</p>
<p>In Google Ads, open Goals and look at which conversion actions are marked primary. A common mess: a page view, a click on the phone number and the actual form submission all count as primary conversions, so one lead gets counted three times and Smart Bidding chases the easy ones. Our guides to {L('/blog/track-form-submissions-phone-calls-ga4-google-ads/', 'tracking forms and calls in GA4 and Google Ads')} and {L('/blog/call-tracking-which-ads-make-phone-ring/', 'call tracking')} show the clean setup.</p>"""),

            ("Room 6: What should you cut from your Google and Meta ads?", f"""<p>Start with the search terms report in Google Ads for the last 90 days, sorted by cost. Look for searches you’d never want to pay for: jobs and careers, DIY and how-to searches, competitors you can’t outbid, and towns outside your area. Add them as negatives. For a Conroe HVAC company, “HVAC technician jobs Houston” and “how to recharge AC myself” are classic budget leaks.</p>
<p>Then the settings that drift:</p>
<ul>
<li><b>Location options.</b> Make sure campaigns target people in or regularly in your area, not people merely “interested in” it, unless you serve tourists.</li>
<li><b>Auto-applied recommendations.</b> Check what Google has been allowed to change on its own, and turn off anything you didn’t mean to approve.</li>
<li><b>AI Max.</b> Google {SRC['aimax']} from September 1, 2026 if they used automatically created assets or campaign-level broad match. Review which AI features are now on. Dynamic Search Ads are scheduled to be sunset and auto-upgraded in February 2027, per {SRC['dsa']}.</li>
<li><b>Meta creative enhancements.</b> Open a few live ads and check which AI enhancements are turned on. You may find music, filters or generated backgrounds you never approved.</li>
<li><b>Billing.</b> Expired cards on file, old payment profiles, invoices going to someone who left.</li>
</ul>
<!--fig:spend-->
<p>The {L(P1, 'AI for small businesses guide')} covers the automation settings in more depth, and our {L('/blog/small-business-guide-google-ads-2026/', 'Google Ads guide for 2026')} explains the rest of the account.</p>"""),

            ("Room 7: Email and texting", f"""<p>If you send newsletters or promotions, check two things. First, that your list is healthy: remove addresses that have bounced and contacts who haven’t opened anything in a year, and make sure every subscriber actually opted in. Second, that your domain is set up to send.</p>
<p>{SRC['gmail']} have required all senders to authenticate with SPF or DKIM since February 1, 2024. Anyone sending more than 5,000 messages a day to Gmail needs SPF, DKIM and DMARC, plus one-click unsubscribe on marketing email. Google also asks senders to keep their spam rate below 0.3%. Your email platform will have a setup page for these records; your domain registrar is where they go. If newsletters have been landing in spam, this is usually why.</p>
<p>For texting, confirm your opt-in language and stop instructions are in place and that the number is still registered with your provider. Our {L('/blog/email-marketing-basics/', 'email marketing basics')} post covers what to send once the plumbing works.</p>"""),

            ("Room 8: Refresh the content you already have", f"""<p>Updating a page that already gets traffic usually beats writing a new one. In Google Search Console, open the Performance report, set the date range to the last 12 months, and sort pages by clicks. Your top ten pages are where to spend the time.</p>
<p>For each one: update prices, dates and stats; replace stock photos with real ones; add questions customers asked this year; check the call to action points to the right phone number and form; and link to newer pages. If two old posts cover the same topic, merge them into one better page and redirect the weaker URL. Our post on {L('/blog/website-redesign-without-losing-seo-rankings/', 'keeping rankings through a redesign')} covers redirects.</p>
<p>Also look at pages that used to get clicks and dropped. A page that fell from 300 clicks a month to 40 usually has a specific reason: a competitor wrote something better, the information went stale, or an AI Overview now answers the question. Our {L('/blog/content-marketing-service-businesses/', 'content marketing guide')} explains what to add.</p>"""),

            ("Room 9: Tools and subscriptions", f"""<p>Pull twelve months of statements and highlight every software charge. Scheduling apps, review tools, stock photo sites, a second email platform nobody uses, call tracking for a campaign that ended, a directory listing service, and now a growing pile of AI writing tools. For each one, ask who uses it and when they last logged in.</p>
<!--fig:keepcut-->
<p>Put every renewal date that remains on a shared calendar, domain and SSL included. Annual renewals are where small businesses lose the most, because nobody remembers signing up.</p>"""),

            ("When should a Houston business do its marketing spring cleaning?", f"""<p>Spring works well in Houston for a practical reason. It comes before hurricane season starts on June 1 and before the summer rush for AC, pool and pest companies. You want your profiles, tracking and phone routing clean before the busy months, not during them.</p>
<p>Storms are the stress test. After Hurricane Beryl in July 2024, the Texas Tribune reported {SRC['beryl']}. Businesses with clean, current profiles could update special hours, post a closure notice and change their call routing in minutes. Businesses that couldn’t log in to their own profile couldn’t tell customers anything. Our {L('/blog/hurricane-season-marketing-playbook-houston-the-woodlands/', 'hurricane season marketing playbook')} covers what to prepare.</p>
<p>Add two short check-ins during the year: a 30-minute pass in late summer before holiday hours and fourth-quarter promotions, and a quick look right after any website change. The {L('/blog/houston-marketing-calendar-2027/', 'Houston marketing calendar for 2027')} shows the busy seasons by industry if you’re timing it around your own.</p>"""),

            ("Mistakes we see in yearly marketing cleanups", f"""<p><b>Starting with the fun room.</b> Owners jump to new photos and blog posts and never get to ownership and tracking, which is where the real risk sits.</p>
<p><b>Changing everything in the ad accounts at once.</b> If you pause six campaigns, add 200 negatives and switch bidding on the same day, you won’t know which change helped. Make the cuts, note the date, and give it two to four weeks.</p>
<p><b>Deleting instead of redirecting.</b> Removing old pages without redirects throws away the links and rankings they earned.</p>
<p><b>Doing it once.</b> The checklist works because it repeats. Keep your notes from this year so next year’s cleanup takes half the time.</p>
<p>If you’d rather hand the cleanup to someone who does this every week, or you’ve found problems bigger than an afternoon’s worth of fixes, <a href="/contact/">get in touch</a>. Tell us about your business and goals, and a senior strategist will build a plan to fix what’s broken and grow what’s working.</p>"""),
        ],
        "faq": [
            ("How often should a small business audit its digital marketing?",
             "Do a full review once a year, which takes most small businesses four to six hours, plus two shorter check-ins: one before your busy season and one after any website change or agency switch. Monthly, glance at leads by source and the Google Ads search terms report. In Houston, spring is a good time for the big review because it lands before hurricane season and the summer rush."),
            ("What is the first thing to check in a marketing audit for a business in The Woodlands?",
             "Account ownership. Confirm that your business, not a former employee, web designer or agency, controls your domain registrar, website, Google Business Profile, Google Ads, GA4 and Meta accounts, each with at least two admins and two-step verification. Every other fix depends on being able to log in. After that, test every form and tracked phone number so you know leads are being recorded."),
            ("How do I check if my website contact form is still working?",
             "Submit it yourself from your phone using a different email address, then confirm three things: the email notification reached the right inbox, the lead appears in your CRM or spreadsheet, and GA4 and Google Ads each recorded a conversion. Check the spam folder too. Repeat for every form on the site and after any plugin update, theme change or redesign, since those are when forms quietly break."),
            ("Why did my Google Business Profile hours or phone number change on their own?",
             "Google lets the public and its own systems suggest edits to Business Profiles, and some of those get applied without the owner noticing. Log in, check for suggested or applied changes to hours, phone, website, address and categories, and reverse anything wrong. Set special holiday hours in advance and add photos regularly, since an actively managed profile is less likely to be overwritten by outside suggestions."),
            ("Should I hire an agency for a marketing audit in Houston or do it myself?",
             "Most owners can handle the listings, website walk-through and subscriptions themselves with a checklist like this one. Tracking, ad account settings and email authentication are more technical, and mistakes there cost money quietly, so that's where outside help pays off. If you hire someone, make sure they explain each finding, leave you as the owner of every account and give you a prioritized list."),
        ],
        "figures": {
            "rooms": {
                "type": "bars",
                "title": "A yearly marketing cleanup, room by room",
                "sub": "Rough minutes per room for a single-location business",
                "items": [["Logins and ownership", 60, "60 min"], ["Website walk-through", 45, "45 min"], ["Ad accounts", 45, "45 min"], ["Google Business Profile", 30, "30 min"], ["Listings and directories", 30, "30 min"], ["Tracking", 30, "30 min"], ["Content refresh", 30, "30 min"], ["Email and texting", 20, "20 min"], ["Tools and subscriptions", 20, "20 min"]],
                "highlight": [0, 5],
                "note": "Our estimates. Multi-location businesses and accounts on several ad platforms take longer.",
                "alt": "Bar chart of time per room in a yearly digital marketing cleanup for businesses in Houston and The Woodlands",
                "caption": "About five hours in total. If you only have one, spend it on ownership and tracking.",
            },
            "owners": {
                "type": "checklist",
                "title": "Accounts your business should own",
                "sub": "Company email as the login, two admins, two-step verification on",
                "items": ["Domain registrar, with auto-renew on", "Website hosting and admin login", "Google Business Profile", "Google Ads", "Google Analytics (GA4) and Tag Manager", "Google Search Console", "Meta Business Suite, Page and ad account", "Email and texting platform", "Call tracking account", "Review and scheduling tools"],
                "alt": "Checklist of marketing accounts a small business in The Woodlands or Houston should own and control",
                "caption": "Agencies and freelancers get added as users. The business stays the owner.",
            },
            "area": {
                "type": "map",
                "title": "When listings describe last year’s service area",
                "sub": "Example: a company that grew north and stopped going south",
                "highlight": ["The Woodlands", "Kingwood", "Humble", "Spring", "Atascocita", "Porter", "Conroe"],
                "note": "Illustrative example. Old listings still naming Pearland and Clear Lake bring calls the crews can’t take.",
                "alt": "Map of a service area around Kingwood, Humble and The Woodlands for a listings cleanup in Greater Houston",
                "caption": "Update the service area on every listing, not just the Business Profile.",
            },
            "walk": {
                "type": "checklist",
                "title": "The 15-minute phone walk-through",
                "sub": "Homepage plus your top three service pages, on cellular data",
                "items": ["Phone number taps to call and reaches a person", "Hours and address match your Business Profile", "Prices, promos and dates are current", "Staff photos and bios are people who still work there", "No broken images or links", "Every form submits and shows a thank-you message", "Pages load in a few seconds, not ten", "Copyright year in the footer is this year"],
                "alt": "Checklist for reviewing a small business website on a phone in Houston and The Woodlands",
                "caption": "If something would make you hesitate as a stranger, it costs you leads.",
            },
            "leadtest": {
                "type": "steps",
                "title": "Test every lead path, end to end",
                "sub": "Do this for each form and each tracked phone number",
                "steps": [["Submit or call", "From your phone, as a customer would. Use a different email address."], ["Check the inbox", "Did the notification reach the right person, not spam or a former employee?"], ["Check the CRM", "Did the lead land in your CRM or lead sheet with its source?"], ["Check GA4", "Does the event appear in Realtime, marked as a key event?"], ["Check the ad platforms", "Did Google Ads and Meta record a conversion within a day or so?"]],
                "alt": "Steps to test lead tracking for website forms and phone calls for a business in Houston and The Woodlands",
                "caption": "A broken step here means your ads are optimizing toward nothing.",
            },
            "spend": {
                "type": "funnel",
                "title": "Where wasted ad spend usually hides",
                "stages": [["Monthly Google Ads spend", "$3,000"], ["After cutting irrelevant searches", "$2,550"], ["After fixing location settings", "$2,350"], ["After removing duplicate conversions", "Clearer bids"], ["Budget moved to what books jobs", "Same spend"]],
                "note": "Illustrative example. The point is reallocating money, not necessarily spending less.",
                "alt": "Funnel showing where wasted Google Ads spend hides for a small business in Houston and The Woodlands",
                "caption": "Cuts free up budget; move it to the campaigns that produce booked work.",
            },
            "keepcut": {
                "type": "compare",
                "title": "Tools: cut or keep?",
                "left": {"title": "Cut it", "items": ["Nobody has logged in for 90 days", "Duplicates a feature you already pay for", "Tied to a campaign that ended", "Nobody can say what it does", "Auto-renewed without anyone noticing"]},
                "right": {"title": "Keep it", "items": ["Used weekly by a named person", "Records leads or revenue you rely on", "Holds data you’d lose if you cancel", "Cheaper than the hours it saves", "Has a renewal date on the shared calendar"]},
                "alt": "Comparison of marketing tools to cancel or keep for a small business in The Woodlands and Houston",
                "caption": "Export any data before canceling a tool that holds leads, reviews or call recordings.",
            },
        },
    },
]
