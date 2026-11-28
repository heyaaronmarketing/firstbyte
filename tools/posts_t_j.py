"""Refresh batch (module t_j): three existing thin posts rewritten in place, same slugs.

The three posts are related, so each targets a different search intent and they cross-link:
1. landing-pages-101: "what is a landing page for ads / do I need a landing page for Google Ads / can I use my
   homepage" (build guide for AD landing pages: anatomy, message match, speed, Google destination rules, Meta,
   length and forms, where to build, testing, first month). Local/service-area pages are left to
   power-of-local-landing-pages, which this post links.
2. turn-your-website-into-a-lead-machine: "how to get more leads from my website / website gets traffic but no
   leads" (25-point self-scoring scorecard for the whole site: found, trusted, one-tap action, follow-up, measured).
3. clicks-to-customers-conversion-funnel: "conversion funnel for a small business / why clicks don't turn into
   customers" (funnel math and diagnosis: stage rates, multiplication rule, GA4 funnel exploration, five leaks in
   the order to check them, benchmarks, offline conversions, Houston seasonality, 30/60/90 plan).

Research:
- WordStream (LocaliQ) 2025 Google Ads benchmarks: 16,446 US search campaigns, Apr 1 2024 to Mar 31 2025, medians.
  All industries CTR 6.66%, CPC $5.26, CVR 7.52%, CPL $70.11; Home & Home Improvement CPC $7.85, CVR 7.33%, CPL
  $90.92; Attorneys CPC $8.58, CVR 5.09%, CPL $131.63; Dentists CPC $7.85, CVR 9.08%, CPL $83.93; Physicians &
  Surgeons CVR 11.62%; Health & Fitness CVR 6.80%.
- Unbounce Conversion Benchmark Report (2024): 6.6% median landing page conversion rate, 41,000+ pages, 57M
  conversions, 464M visitors; 5th-7th grade reading level converts at 11.1% vs 5.3% for professional-level copy;
  about 83% of visits mobile, desktop converts 8% better.
- Google Ads Help: About Quality Score (expected CTR, ad relevance, landing page experience; 1-10 diagnostic);
  Destination requirements policy (not working, mismatch, not crawlable, not accessible in targeted location, poor
  experience, insufficient original content, unverified phone numbers; 7 days' warning before suspension);
  Test your landing page (tracking template Test button and result messages); Set up a custom experiment
  (Campaigns > Experiments > plus > Custom, budget split between control and treatment, cookie- or search-based
  split for Search); Track calls to a phone number on a website (Google forwarding numbers, minimum call length
  set by the advertiser).
- Google Analytics Help: Optimize sunset September 2023; Events and key events (Admin > Key events; Ads conversions
  created from key events); Funnel exploration (Explore > Funnel exploration, up to 10 steps, open vs closed).
- web.dev Core Web Vitals: LCP 2.5s, INP 200ms, CLS 0.1 at the 75th percentile.
- Pew Research Center short read Jan 8 2026 (survey Feb 5 to June 18 2025): 91% of US adults own a smartphone; 16%
  smartphone but no home broadband; 28% of Hispanic adults.
- BrightLocal Local Consumer Review Survey 2026 (Feb 11 2026, 1,002 US adults): 97% read reviews for local
  businesses; 54% visit the website after reading positive reviews (32% in 2019); 68% require 4+ stars; 31% require
  4.5+; 74% care only about reviews from the last three months.
- Microsoft Clarity FAQ: free, no traffic limits, input boxes always masked.
- ABC13 (Mar 27 2026): Houston metro added 126,720 people from July 2024 to July 2025, the largest gain of any US
  metro.
Left out (could not verify or blocked): Texas SB 140 details (source page blocked), Census QuickFacts language
figures (blocked), TDLR advertising license-number rules by trade.
"""

A = lambda url, name: f'<a href="{url}" target="_blank" rel="noopener">{name}</a>'  # noqa: E731

SRC = {
    "ws": A("https://www.wordstream.com/blog/2025-google-ads-benchmarks", "WordStream’s 2025 Google Ads benchmarks"),
    "ws2": A("https://www.wordstream.com/blog/2025-google-ads-benchmarks", "WordStream’s 2025 benchmark report"),
    "ub": A("https://unbounce.com/conversion-benchmark-report/", "Unbounce’s Conversion Benchmark Report"),
    "qs": A("https://support.google.com/google-ads/answer/6167118?hl=en", "Google’s Quality Score help page"),
    "dest": A("https://support.google.com/adspolicy/answer/6368661", "destination requirements policy"),
    "lptest": A("https://support.google.com/google-ads/answer/6328603?hl=en", "Google’s landing page test"),
    "exp": A("https://support.google.com/google-ads/answer/6261395?hl=en", "custom experiment"),
    "optimize": A("https://support.google.com/analytics/answer/12979939?hl=en", "shut down in September 2023"),
    "cwv": A("https://web.dev/articles/vitals", "Core Web Vitals"),
    "pew": A("https://www.pewresearch.org/short-reads/2026/01/08/internet-use-smartphone-ownership-digital-divides-in-u-s/", "Pew Research Center"),
    "bl": A("https://www.brightlocal.com/research/local-consumer-review-survey/", "BrightLocal’s 2026 Local Consumer Review Survey"),
    "clarity": A("https://learn.microsoft.com/clarity/faq", "Microsoft Clarity"),
    "keyev": A("https://support.google.com/analytics/answer/13965727?hl=en", "Google’s key events documentation"),
    "funnel": A("https://support.google.com/analytics/answer/9327974?hl=en", "funnel exploration"),
    "calls": A("https://support.google.com/google-ads/answer/6095883?hl=en", "Google forwarding numbers"),
    "offline": A("https://support.google.com/google-ads/answer/2998031?hl=en", "offline conversion imports"),
    "abc13": A("https://abc13.com/post/houston-area-tops-latest-us-census-growth-estimates-despite-slowing-population-data-shows/18791745/", "ABC13 reported"),
}

L = lambda href, text: f'<a href="{href}">{text}</a>'  # noqa: E731

LP = "/blog/landing-pages-101/"
LM = "/blog/turn-your-website-into-a-lead-machine/"
CF = "/blog/clicks-to-customers-conversion-funnel/"

POSTS = [
    # ------------------------------------------------------------------ post 1: ad landing pages
    {
        "slug": "landing-pages-101",
        "date": "2025-08-28",
        "modified": "2026-11-28",
        "title": "Landing Pages 101: Why Your Houston Ads Need Them and How to Build One",
        "seo_title": "Landing Pages 101: Why Your Ads Need Them (Houston)",
        "desc": "What an ad landing page is, when Google and Facebook ads need one, and how Houston and The Woodlands businesses build pages that turn paid clicks into calls.",
        "category": "Paid ads",
        "icons": ["Google Ads", "Meta", "Google Analytics"],
        "art": "b2",
        "hero": "layout",
        "hero_alt": "Illustration of an ad landing page layout for Houston and The Woodlands businesses running Google and Facebook ads",
        "related": ["power-of-local-landing-pages", "google-ads-quality-score-lower-cost-per-click", "google-ads-not-converting-clicks-no-calls"],
        "sections": [
            (None, f"""<p>$7.85. That’s the median cost per click for home and home improvement search ads in {SRC['ws']}, which looked at more than 16,000 U.S. campaigns. Attorneys paid $8.58. Dentists also paid $7.85.</p>
<p>Now follow that click. On a lot of small-business accounts we open around Houston, it lands on the homepage: a rotating slider, a paragraph about family values, a menu with a dozen items and a phone number tucked in the footer. The person who searched “water heater replacement Spring TX” has to hunt for proof that you replace water heaters, in Spring, this week.</p>
<p>Most of them won’t hunt. They hit back and tap the next ad.</p>
<p>This guide is about the page your ad sends people to. What it is, when you need one, what goes on it, and how to build and test one without a big budget. It’s written for owners in Houston and The Woodlands who already pay for Google Ads or Facebook ads, or are about to.</p>"""),

            ("What is a landing page for ads, and do you need one?", f"""<p><b>Short answer:</b> a landing page is a single page built for one ad campaign and one action, like calling, booking or asking for a quote. If you pay for Google Ads or Facebook ads, you want one for each distinct service or offer you advertise. Pages that match the ad convert more of your clicks, and on Google they can lower what each click costs.</p>
<p>Technically, any page an ad points to is “the landing page.” Google uses the term that way in its Quality Score reports. What we mean here is narrower: a page made on purpose for paid traffic, with the main menu stripped out and one job to do.</p>
<p>This is a different animal from a city or service-area page. Those are built to rank in organic search for things like “AC repair Conroe,” and we cover them in our {L('/blog/power-of-local-landing-pages/', 'local landing pages guide')}. An ad landing page doesn’t need to rank at all. Its visitor already clicked. The page has a few seconds to confirm they’re in the right place and make the next step obvious.</p>
<p>Sometimes one page can do both jobs. Often it can’t.</p>"""),

            ("Homepage, service page, city page or dedicated landing page: where should your ad go?", f"""<p>It depends on budget and on how well your existing pages are built.</p>
<div class="bp-tbl"><table>
<thead><tr><th>Destination</th><th>What it’s good at</th><th>Where it falls short for ads</th><th>Send ad traffic here when</th></tr></thead>
<tbody>
<tr><td>Homepage</td><td>Explaining the whole business; brand searches</td><td>Talks to everyone, so it speaks to nobody in particular; too many exits</td><td>Only for brand campaigns (people searching your name)</td></tr>
<tr><td>Service page</td><td>Ranking for one service; answering detailed questions</td><td>Full navigation, long copy, the call to action may sit below the fold</td><td>Small budgets, if the page leads with the service and a tap-to-call button</td></tr>
<tr><td>City or service-area page</td><td>Ranking for “service + town” searches</td><td>Built for reading and ranking, often light on the offer</td><td>A campaign targets that one town and the page opens with your offer</td></tr>
<tr><td>Dedicated ad landing page</td><td>Converting one kind of visitor; easy to test</td><td>Extra pages to maintain; useless for SEO (set it to noindex)</td><td>Your bigger ad groups, any promotion, most Meta traffic, anything you want to test</td></tr>
<tr><td>Instant form or lead form (no page)</td><td>Volume; very low friction on Meta</td><td>No room to persuade, and lead quality often drops</td><td>You have fast phone follow-up and can live with screening</td></tr>
</tbody></table></div>
<!--fig:homevslp-->
<p>If you spend under about $1,500 a month on one service, a strong service page is usually fine. That’s our working rule, not a law. Once one ad group is eating most of your budget, or you’re running a seasonal offer like an AC tune-up special in April, a dedicated page tends to pay for itself quickly.</p>"""),

            ("The anatomy of an ad landing page that converts", f"""<p>Read from top to bottom, a good ad landing page answers the visitor’s questions in the order they show up in their head. Do you do this? Here? Can I trust you? What happens if I call? What will it cost?</p>
<!--fig:anatomy-->
<p>A few notes on the pieces that matter most.</p>
<p><b>The first screen on a phone is the page.</b> Most visitors decide there. It needs the headline, one line about the offer and the area, your rating, and a button. On a 6-inch screen, that’s about all that fits, so cut the logo down and lose the hero video.</p>
<p><b>Take the menu off.</b> Every link that isn’t the call to action is a way out. Keep your logo (unlinked, or linked to the same page) and maybe a phone number in the header. The footer can carry your address, license number and privacy policy.</p>
<p><b>Say what happens next.</b> “Call, we confirm a two-hour window, a tech texts when he’s on the way.” Three short steps take the fear out of picking up the phone. People hate calling strangers, and they hate it more when they don’t know what the call commits them to.</p>
<p>Here’s an illustrative first screen for an air conditioning company based in Spring that runs ads into The Woodlands. Everything in it would need to be true for that business before it went live:</p>
<div class="bp-tbl"><table>
<thead><tr><th>Element</th><th>Example copy</th></tr></thead>
<tbody>
<tr><td>Headline</td><td>AC Repair in The Woodlands, Usually Same Day</td></tr>
<tr><td>Subhead</td><td>Licensed techs based in Spring. Upfront price before any work starts.</td></tr>
<tr><td>Proof line</td><td>4.8 stars from [your review count] Google reviews</td></tr>
<tr><td>Primary button</td><td>Call now: a person answers</td></tr>
<tr><td>Secondary button</td><td>Text us a photo of your unit</td></tr>
</tbody></table></div>
<p>Notice what isn’t there: no “Welcome,” no founding year. That can live lower on the page.</p>"""),

            ("Message match: one ad group, one page", f"""<p>Message match means the words someone searched, the words in your ad and the words at the top of your page all line up. It’s the single biggest reason dedicated pages beat homepages.</p>
<!--fig:match-->
<p>Google’s Quality Score has three parts: expected click-through rate, ad relevance, and landing page experience, which Google describes as how relevant and useful your page is to people who click your ad. That’s straight from {SRC['qs']}. Message match feeds two of the three. A higher Quality Score doesn’t guarantee a cheaper click, but it’s one of the few levers on cost you control. We go deep on that in our {L('/blog/google-ads-quality-score-lower-cost-per-click/', 'Quality Score guide')}.</p>
<p>In practice, match means building ad groups tightly enough that one page can answer them. “Water heater replacement,” “tankless water heater install” and “water heater leaking” are three different people. The first wants a price. The second wants to know you do tankless. The third has water on the garage floor and wants someone today. One page can cover the first two with a little care. The third deserves its own.</p>
<p>Language counts as message match too. If you run Spanish-language ads in Houston, send them to a Spanish page that a native speaker wrote or reviewed, with a phone line someone answers in Spanish. {SRC['pew']} found that 28% of Hispanic adults in the U.S. have a smartphone but no home broadband, so that page gets read on a phone, every time. Our {L('/blog/hispanic-marketing-houston-spanish-ads-seo/', 'Spanish-language marketing guide')} covers the rest.</p>"""),

            ("How fast does an ad landing page need to load on a phone?", f"""<p>Fast enough that nobody notices it loading. More concretely, Google’s {SRC['cwv']} call a page “good” when the largest element shows up within 2.5 seconds, the page responds to a tap within 200 milliseconds, and the layout doesn’t jump around (a shift score of 0.1 or less), measured at the 75th percentile of visits.</p>
<!--fig:mobile-->
<p>About 83% of the visits in {SRC['ub']} came from phones, and desktop still converted 8% better on average. Most pages are designed on a 27-inch monitor in an air-conditioned office and then used on a cracked phone screen in a hot driveway. In August in Katy, someone whose AC just died isn’t going to wait for your drone footage to buffer.</p>
<p>The usual culprits on small-business pages:</p>
<ul>
<li>A hero image exported at 4,000 pixels wide. Resize and compress it.</li>
<li>Autoplay background video. Cut it, or replace it with a still.</li>
<li>Three chat widgets, two analytics tools and a review carousel, each loading its own scripts.</li>
<li>Fonts loaded from four places.</li>
<li>Popups that cover the button on mobile (Google’s policy also frowns on pages that are needlessly hard to use).</li>
</ul>
<p>Run the page through PageSpeed Insights on mobile before launch. Our {L('/blog/how-fast-should-your-website-load/', 'site speed post')} walks through the fixes.</p>
<p>One more check that costs nothing. In Meta Ads Manager, compare link clicks with landing page views for the same ad. A big gap usually means people tapped and gave up before the page loaded.</p>"""),

            ("What Google requires from the page you send ads to", f"""<p>Google won’t run ads to a page it can’t use. Its {SRC['dest']} lists the ways a page gets an ad disapproved. The ones that catch small businesses:</p>
<ul>
<li><b>Not working.</b> The page errors out for Google’s crawler on common devices. A plugin update that broke the page over the weekend counts.</li>
<li><b>Mismatch.</b> The display URL’s domain doesn’t match where the ad actually goes, or a redirect sends people to a different domain. Landing page tools that host pages on their own domain need a custom subdomain set up on yours.</li>
<li><b>Not crawlable or not accessible.</b> Blocking Google’s crawler, or geo-blocking visitors from places you target.</li>
<li><b>Poor experience or insufficient original content.</b> Pages that are mostly ads, copied text, or just links out to somewhere else.</li>
<li><b>Unverified phone numbers</b> on call assets and call-only ads.</li>
</ul>
<p>Google says it gives at least seven days’ warning before suspending an account for these, but disapproved ads stop running right away. Before launch, use {SRC['lptest']}: add the tracking template column in the campaign view, click Test, and look for “Page found.” It won’t check policy for you, but it catches broken URLs and redirect chains.</p>"""),

            ("Landing pages for Facebook and Instagram ads (and when an instant form wins)", f"""<p>Meta traffic behaves differently. Nobody on Instagram searched for you. They saw a video between a cousin’s wedding photos and a meme, got curious, and tapped. So your page has to pick up exactly where the ad left off: same offer, same image or a frame from the video, same wording in the headline.</p>
<p>That visitor is earlier in the decision than a Google searcher. The page usually needs a bit more persuasion (a short video, a few reviews, what makes you different) and a softer ask, like “get a price range” instead of “book now.”</p>
<p>Or skip the page. Meta’s instant forms open inside the app with name and phone filled in. They produce cheaper leads, and more of those people forget they filled anything in. If you go that route, add a qualifying question or two and call fast. Our {L('/blog/facebook-lead-ads-bad-leads-fix-quality/', 'guide to fixing bad Facebook leads')} covers the settings.</p>
<p>Our default for most local service businesses: instant forms when the phone gets answered within minutes, a landing page when it doesn’t, and a landing page for anything high-ticket like remodels, pools or medical procedures, where the visitor needs to read before they’ll talk.</p>"""),

            ("How long should a landing page be, and how many form fields?", f"""<p>Shorter than you’d write, in plainer words than you’d use. {SRC['ub']} found that pages written at a 5th to 7th grade reading level converted at 11.1%, more than double the 5.3% for pages written at a professional level. Long words, reading time and total word count all moved opposite to conversion rate in their data.</p>
<!--fig:reading-->
<p>That doesn’t make every page a postcard. Length should follow the price and the urgency. A drain-cleaning page can be one screen and a phone button. A $60,000 outdoor kitchen page needs photos, process, warranty, financing and real answers, because nobody spends that much after reading 80 words. What matters is that every section answers a question the visitor actually has.</p>
<p>For forms, ask for what you need to call back and route the lead. Usually that’s name, phone, ZIP code or neighborhood, and a short “what do you need?” field. Each extra field costs some submissions. Sometimes that’s worth it. A remodeler asking for a budget range on purpose gets fewer leads and better ones, and that can be the right trade.</p>
<p>And make the phone number a button that dials when tapped. We still find pages where it’s part of an image.</p>"""),

            ("Where should you build a landing page: your website, a page builder or a landing page tool?", f"""<p>There are three common routes, and none is wrong.</p>
<div class="bp-tbl"><table>
<thead><tr><th>Option</th><th>Pros</th><th>Cons</th><th>Best for</th></tr></thead>
<tbody>
<tr><td>A page on your existing site (WordPress, Squarespace, Wix, Webflow)</td><td>No extra subscription; same domain; same tracking</td><td>Theme may force the menu and footer on; speed depends on your site</td><td>One to five pages, owners comfortable editing their site</td></tr>
<tr><td>Dedicated landing page tool (Unbounce, Instapage, Leadpages and others)</td><td>Fast to build; built-in A/B testing; no menu by default</td><td>Monthly fee; needs a subdomain on your domain; another login</td><td>Businesses testing often or running many offers</td></tr>
<tr><td>Agency or developer build</td><td>Copy, design, tracking and testing handled</td><td>Costs more up front; you need access to edit later</td><td>Higher ad budgets where conversion rate moves real money</td></tr>
</tbody></table></div>
<p>Check current pricing on any tool before you commit, because plans change. Whatever you pick, make sure you own the domain and can get into the page without calling someone. (We’ve written about {L('/blog/get-website-domain-back-from-web-designer/', 'getting your domain back from a web designer')} for a reason.) If the page duplicates your service page, set it to noindex so it doesn’t compete with your organic pages. And if you’re pricing a full site at the same time, our {L('/blog/how-much-does-a-website-cost-the-woodlands/', 'website cost guide for The Woodlands')} has the ranges.</p>"""),

            ("How many landing pages do you need?", f"""<p>One per offer and audience that would need different words, not one per suburb.</p>
<p>For ads, geography belongs in your campaign’s location targeting. A plumbing company in The Woodlands that serves Spring, Conroe, Tomball and Magnolia doesn’t need four copies of its water heater page that differ only by the town name. It needs a strong water heater page, a drain page, an emergency page and maybe a Spanish version. Organic city pages are a separate project with a separate goal.</p>
<!--fig:pagecount-->
<p>The exception is when the offer itself changes by area. Different service fees north of the Grand Parkway, a second office in Katy with its own phone number, or a service you only offer in Montgomery County. Then a separate page is honest and useful.</p>
<p>Three to six ad landing pages is a typical starting set for a local service business.</p>"""),

            ("How do you test a landing page without fooling yourself?", f"""<p>Google Optimize, the free testing tool lots of small businesses used, {SRC['optimize']}. Today the practical choices are a landing page tool’s built-in split test, or a Google Ads {SRC['exp']} (Campaigns, then Experiments, then the plus button and Custom), which splits a campaign’s budget between the original and a version pointing at the new page.</p>
<p>Some rules we hold ourselves to:</p>
<ul>
<li>Test big things first: the offer, the headline, call-first versus form-first. Button color can wait until you have a lot of traffic.</li>
<li>Run at least two full weeks so weekends and weekdays both count, and longer if each version has only a couple dozen conversions.</li>
<li>Count the right conversion. A test that “wins” on form fills while the phone goes quiet hasn’t won anything. Track calls too.</li>
<li>Don’t test during a freak week. The days around a named storm or a freeze tell you about the weather, not your page.</li>
</ul>
<p>Watch real sessions before you guess. {SRC['clarity']} is free, has no traffic limits, and masks what people type into form fields. Ten minutes of recordings usually shows the problem: people scrolling past the button, tapping a photo that isn’t a link, or giving up on a field that rejects their phone format.</p>"""),

            ("Mistakes we see on ad landing pages around Houston", f"""<ul>
<li><b>The form emails a person who left the company.</b> Submit your own form every month and see where it goes.</li>
<li><b>Expired offers.</b> A “spring tune-up special” still running in November tells visitors nobody’s minding the store.</li>
<li><b>Stock photos that don’t look like here.</b> Snowy roofs, basements, colonial houses. Houston homes on slab foundations don’t have basements, and locals notice.</li>
<li><b>“Serving all of Texas.”</b> The person in Kingwood wants to know you come to Kingwood.</li>
<li><b>No thank-you page or event.</b> Without one, Google Ads can’t see which clicks turned into leads, and smart bidding learns from nothing.</li>
<li><b>A reCAPTCHA puzzle on mobile</b> that takes three tries. Use the invisible version.</li>
</ul>
<p>If your ads get clicks and the phone stays quiet, the page is one of twelve things to check. Our {L('/blog/google-ads-not-converting-clicks-no-calls/', 'Google Ads self-audit')} goes through the other eleven.</p>"""),

            ("Your first month: one ad landing page, start to finish", f"""<p>If you build one page this month, make it the one that matters most.</p>
<!--fig:month-->
<p>Tracking is the step people skip, and it’s the one that tells you whether the page worked. Our guide to {L('/blog/track-form-submissions-phone-calls-ga4-google-ads/', 'tracking forms and calls in GA4 and Google Ads')} covers the setup. Once one page is live and measured, the rest of the site deserves the same attention: our {L(LM, 'website lead machine scorecard')} covers everything outside the ad page, and {L(CF, 'From Clicks to Customers')} shows how to find where leads leak after the form is submitted.</p>
<p>Our {L('/services/search-marketing/', 'search marketing')} and {L('/services/web-design-seo-pr/', 'web design')} teams build and test these pages for businesses across Greater Houston. If you’d rather have a senior strategist look at your ads and pages and put together a plan for your business and goals, <a href="/contact/">get in touch</a>.</p>"""),
        ],
        "faq": [
            ("Do I need a separate landing page for every Google Ads ad group?",
             "Not always. You need a page that answers each ad group’s search closely. Several tight ad groups about the same service, like water heater replacement and water heater installation, can share one page. An ad group for a different need, such as an emergency leak, deserves its own page. Start with your highest-spending ad groups and add pages where the search intent clearly changes."),
            ("Can I use my homepage as a landing page for Google Ads?",
             "You can, and Google will run the ads, but it usually costs you. A homepage speaks to every visitor at once, carries a full menu, and rarely repeats the exact service someone searched. Brand campaigns, where people search your business name, are the exception. For service searches, a focused service page or dedicated landing page almost always converts more of the same clicks."),
            ("What is a good landing page conversion rate for a Houston service business?",
             "Unbounce’s benchmark report put the median landing page conversion rate at 6.6% across industries, and WordStream’s 2025 data showed a median of 7.52% for Google search ads. A Houston home service page converting emergency searches can do much better, while a page for a big-ticket project may run lower. Compare your page with your own past results and fix the biggest drop-offs first."),
            ("Should ad landing pages be set to noindex?",
             "Usually, yes. A dedicated ad page often repeats content from your service page, and you don’t want two of your own pages competing in search or a no-menu page showing up in organic results. Set the ad page to noindex and keep it out of your sitemap. Ads will still run to it, because Google Ads review and crawling don’t depend on a page being indexed."),
            ("How much does a landing page cost in The Woodlands or Houston?",
             "It ranges from the cost of your own time, if you build a page on your existing site, to a monthly subscription for a landing page tool, to a one-time design and copywriting fee from an agency or developer. The bigger cost is usually a weak page quietly wasting ad spend. Price the page against your monthly ad budget, and include tracking setup in any quote."),
        ],
        "figures": {
            "homevslp": {
                "type": "compare",
                "title": "Homepage vs. ad landing page",
                "left": {"title": "Homepage as the ad destination", "items": [
                    "Headline about the company, not the search",
                    "Full menu with a dozen ways out",
                    "Phone number buried in the footer",
                    "Every service, every audience",
                    "Hard to test without breaking the site",
                ]},
                "right": {"title": "Dedicated ad landing page", "items": [
                    "Headline repeats the searched service",
                    "No main menu, one clear action",
                    "Tap-to-call button on the first screen",
                    "One service, one kind of visitor",
                    "Easy to split test and measure",
                ]},
                "alt": "Comparison of a homepage and a dedicated ad landing page for Google Ads and Facebook ads in Houston and The Woodlands",
                "caption": "The homepage has a job. Converting a paid click for one service usually isn’t it.",
            },
            "anatomy": {
                "type": "checklist",
                "title": "Anatomy of an ad landing page",
                "sub": "Top to bottom, in the order visitors ask the questions",
                "items": [
                    "Headline that repeats the search",
                    "One line: offer plus service area",
                    "Google rating and review count",
                    "Tap-to-call and a short form, first screen",
                    "Three steps: what happens next",
                    "Real photos of your team and trucks",
                    "Price range or what affects price",
                    "Answers to the top three objections",
                    "The same call to action, repeated",
                    "Footer: address, license, privacy",
                ],
                "alt": "Checklist of the ten parts of a high-converting ad landing page for Houston and The Woodlands service businesses",
                "caption": "On a phone, the first four items need to fit on the first screen.",
            },
            "match": {
                "type": "steps",
                "title": "Message match, step by step",
                "sub": "The same words carried from search to button (illustrative example)",
                "steps": [
                    ["Search", "“tankless water heater install Spring TX”"],
                    ["Ad headline", "Tankless Water Heater Installs"],
                    ["Page headline", "Tankless Water Heater Installation in Spring"],
                    ["Proof", "Rating, license, tankless brands you install"],
                    ["Action", "Call for a price, or text a photo of your current unit"],
                ],
                "note": "Illustrative example",
                "alt": "Steps showing message match from a Google search to ad headline to landing page for a plumber in Spring and The Woodlands near Houston",
                "caption": "If the visitor has to wonder whether they’re in the right place, the page has already lost some of them.",
            },
            "mobile": {
                "type": "stats",
                "title": "Why ad landing pages are phone pages",
                "stats": [["83%", "of landing page visits came from mobile (Unbounce)"], ["91%", "of U.S. adults own a smartphone (Pew)"], ["2.5s", "Google’s “good” mark for largest content to load"], ["16%", "of adults have a smartphone but no home broadband"]],
                "note": "Sources: Unbounce Conversion Benchmark Report; Pew Research Center, Jan. 2026; web.dev Core Web Vitals.",
                "alt": "Mobile statistics for ad landing pages used by Houston and The Woodlands businesses: 83% mobile visits, 91% smartphone ownership",
                "caption": "Design the first screen on a phone, then check it on a desktop. Not the other way around.",
            },
            "reading": {
                "type": "bars",
                "title": "Plain words convert better",
                "sub": "Landing page conversion rate by reading level of the copy",
                "items": [["5th to 7th grade", 11.1, "11.1%"], ["Professional level", 5.3, "5.3%"]],
                "highlight": [0],
                "note": "Source: Unbounce Conversion Benchmark Report.",
                "alt": "Bar chart of landing page conversion rate by reading level, relevant to ad landing pages for Houston and The Woodlands businesses",
                "caption": "Write like you’d explain it on the phone. Financial services was the one industry in the report where harder language helped.",
            },
            "pagecount": {
                "type": "map",
                "title": "One page per service, not per suburb",
                "sub": "For ads, the campaign’s location targeting covers the towns. The page covers the service.",
                "highlight": ["The Woodlands", "Spring", "Conroe", "Tomball", "Magnolia"],
                "note": "Illustrative example: a Woodlands-based plumber targeting five nearby areas with one water heater page.",
                "alt": "Map of The Woodlands, Spring, Conroe, Tomball and Magnolia showing one ad landing page per service across a Houston-area service radius",
                "caption": "City pages for organic search are a separate project, covered in our local landing pages guide.",
            },
            "month": {
                "type": "steps",
                "title": "Your first ad landing page in four weeks",
                "steps": [
                    ["Week 1: pick the page", "Find the ad group with the most spend and read its search terms."],
                    ["Week 2: write and build", "First screen on a phone first. Menu off. Real photos."],
                    ["Week 3: wire up tracking", "Form and call conversions in GA4 and Google Ads. Test it yourself."],
                    ["Week 4: launch as a test", "Run it against the old page with a custom experiment."],
                ],
                "alt": "Four-week plan to build and test an ad landing page for a Houston or The Woodlands business running Google Ads",
                "caption": "One good page, measured, beats five pages nobody tracks.",
            },
        },
    },

    # ------------------------------------------------------------------ post 2: website lead machine scorecard
    {
        "slug": "turn-your-website-into-a-lead-machine",
        "date": "2026-01-22",
        "modified": "2026-11-28",
        "title": "How to Turn Your Website Into a Lead Machine: A 25-Point Scorecard for Houston Businesses",
        "seo_title": "Turn Your Website Into a Lead Machine: 25-Point Scorecard",
        "desc": "Website getting traffic but no calls? Score it on 25 points Houston and The Woodlands businesses miss: found, trusted, easy to act on, followed up, measured.",
        "category": "Websites",
        "icons": ["Google Business Profile", "Google Analytics", "Search Console"],
        "art": "b4",
        "hero": "browser",
        "hero_alt": "Illustration of a business website generating leads for Houston and The Woodlands small businesses",
        "related": ["what-makes-a-homepage-convert", "10-website-mistakes-costing-customers", "signs-your-website-needs-a-redesign"],
        "sections": [
            (None, f"""<p>Myth: if the website isn’t producing leads, it needs a redesign.</p>
<p>Sometimes it does. More often the design is fine and the plumbing is broken. The contact form sends to an inbox nobody opens. The phone number is a picture. The Google Business Profile links to a page that 404s. The site ranks for the company name and nothing else. A new coat of paint fixes none of that.</p>
<p>Your website is also doing more work than it used to. In {SRC['bl']}, 54% of consumers said they visit a business’s website after reading positive reviews, up from 32% the last time BrightLocal asked, in 2019. So the typical path in Houston now runs from Google, to your reviews, to your site, to a decision. Your site is where a lot of that decision gets made.</p>
<p>This post is a scorecard. Twenty-five yes-or-no checks in five groups, one point each. Score your own site as you read. It takes about 30 minutes with a phone in one hand.</p>"""),

            ("How do you turn a website into a lead machine?", f"""<p><b>Short answer:</b> make five things true. People can find the site for the services and towns you sell. It proves you’re trustworthy within seconds. Calling, texting or booking takes one tap. Every lead gets a fast reply. And you can see which pages and sources produce leads. Most small-business sites around Houston fail on the last two.</p>
<p>Most of the attention goes to the first three. That’s the visible part, the part a designer can show you in a mockup. The last two happen after someone fills in the form, and that’s where the leads you already earned quietly disappear.</p>
<!--fig:brochure-->"""),

            ("Why isn’t my website generating leads?", f"""<p>When a site gets visitors and no inquiries, the cause is almost always one of these, in roughly this order of how often we see it:</p>
<ol>
<li><b>The traffic is the wrong traffic.</b> The site ranks for your name, a blog post about something unrelated, or a town you don’t serve. Visitors who were never going to buy.</li>
<li><b>The site doesn’t say what you do, where, fast enough.</b> A visitor from Cypress lands on a page that never mentions Cypress or the service they need.</li>
<li><b>Acting is hard.</b> No tap-to-call, a 12-field form, a “contact us” page as the only way to reach you.</li>
<li><b>Leads arrive and nobody notices.</b> Form notifications go to spam. Voicemail is full. The text-back number goes to a landline.</li>
<li><b>Nobody can tell which of the above it is,</b> because nothing is tracked.</li>
</ol>
<p>Point five makes the other four hard to fix. That’s why it gets its own section in the scorecard.</p>
<p>It’s also worth remembering who’s visiting. {SRC['abc13']} that the Houston metro added 126,720 people between July 2024 and July 2025, the largest gain of any U.S. metro. A lot of those people are new to Spring, Katy, Conroe and Fulshear. They don’t know your name or your truck, and they don’t have a neighbor to ask yet. Your website is their whole first impression.</p>"""),

            ("How to score your website", f"""<p>Give yourself one point for each item that’s true today. Not “mostly true” or “true once the developer finishes.” Then use the table.</p>
<div class="bp-tbl"><table>
<thead><tr><th>Score</th><th>What it usually means</th><th>Where to start</th></tr></thead>
<tbody>
<tr><td>0 to 10</td><td>The site is a brochure. Traffic, if any, leaks out everywhere.</td><td>Parts 3 and 4 first (one-tap action and follow-up), then decide whether a rebuild is cheaper than repairs</td></tr>
<tr><td>11 to 17</td><td>A decent site with a few expensive gaps</td><td>Your lowest-scoring part. It’s almost always Part 4 or Part 5.</td></tr>
<tr><td>18 to 22</td><td>Solid. Gains now come from testing and content.</td><td>Part 1 (more pages for more services and towns) and Part 5 (better reporting)</td></tr>
<tr><td>23 to 25</td><td>The site isn’t your bottleneck</td><td>Traffic: SEO, Google Business Profile, ads</td></tr>
</tbody></table></div>
<p>Be strict. The point of a scorecard is the uncomfortable part.</p>"""),

            ("Part 1: Can Houston customers find it? (points 1 to 5)", f"""<ol>
<li><b>Each main service has its own page.</b> “Services” with six bullet points doesn’t count. Google ranks pages, and a page about everything ranks for nothing in particular.</li>
<li><b>The towns you actually serve are named, and the big ones have their own pages.</b> If half your jobs come from The Woodlands and Spring, those deserve real pages with local detail. Our {L('/blog/power-of-local-landing-pages/', 'local landing pages guide')} shows how to do this without thin copy-paste pages.</li>
<li><b>Your Google Business Profile links to the right page,</b> and the name, address and phone match the site exactly. For many local businesses the profile sends more visitors than organic search does. See our {L('/blog/google-business-profile-number-one-asset/', 'Google Business Profile guide')}.</li>
<li><b>Search Console is set up and your key pages are indexed.</b> Search Console is free. If the Pages report says your service pages aren’t indexed, nothing else in this section matters yet. Start with {L('/blog/why-isnt-my-website-showing-up-on-google/', 'why your site isn’t showing up on Google')}.</li>
<li><b>Your main pages pass Core Web Vitals on mobile.</b> Google calls a page good when the largest element loads within 2.5 seconds, taps respond within 200 milliseconds and the layout barely shifts, per its {SRC['cwv']} guidance. PageSpeed Insights shows the field data if your site has enough traffic.</li>
</ol>
<!--fig:towns-->
<p>Search is also changing under everyone’s feet. AI Overviews and chat assistants answer a lot of questions before anyone clicks. The sites that keep getting cited are the ones with clear, specific service pages and real answers, which is the same work as points 1 and 2. Our post on {L('/blog/show-up-in-chatgpt-ai-search-aeo/', 'showing up in ChatGPT and AI search')} goes further.</p>"""),

            ("Part 2: Does it earn trust in five seconds? (points 6 to 10)", f"""<p>People don’t reach out until they feel safe doing it. Trust signals work best right next to the button, at the moment someone is deciding whether to press it.</p>
<!--fig:trust-->
<ol start="6">
<li><b>Your rating and recent reviews show up near every call to action.</b> In the same BrightLocal survey, 68% of consumers said they need a business to have at least four stars and 31% want 4.5 or better. And 74% only care about reviews from the last three months, so a testimonials page from 2019 does very little. Pull in recent Google reviews and keep the flow coming with our {L('/blog/complete-guide-google-reviews/', 'Google reviews guide')}.</li>
<li><b>Photos are of your people, your trucks, your shop or your work.</b> Stock photos read as stock photos. A slightly blurry photo of your actual crew in front of an actual house in Kingwood beats a perfect one of models in hard hats.</li>
<li><b>Licenses, insurance and certifications are visible</b> where your trade or profession has them. Texas licenses a long list of trades and professions through TDLR and state boards, and customers increasingly look them up.</li>
<li><b>Your area, hours and a real address or service radius are easy to find.</b> “Serving Greater Houston” is vague. “Based off Research Forest, serving The Woodlands, Spring, Conroe and Magnolia” is believable.</li>
<li><b>You give prices or price ranges, or explain what drives the price.</b> Nobody expects an exact quote online. A range, a starting price or a plain explanation filters out bad-fit leads and tells good ones you’re not hiding anything.</li>
</ol>
<p>Our post on {L('/blog/social-proof-reviews-testimonials/', 'social proof and testimonials')} covers how to collect and display this without it looking staged.</p>"""),

            ("Part 3: Is acting on it one tap? (points 11 to 16)", f"""<ol start="11">
<li><b>A tap-to-call button sits in the header on mobile</b> and stays visible as people scroll.</li>
<li><b>Every service page has a short form</b> (three to five fields) or a clear button to one. Not just the Contact page.</li>
<li><b>People can text you.</b> Plenty of customers would rather text a photo of the problem than explain it on a call, especially younger ones and anyone at work.</li>
<li><b>Online booking exists where your business can support it.</b> Salons, clinics, studios and home services with set appointment types all benefit. If you can’t take bookings, offer “request a time.”</li>
<li><b>Each page has one primary action.</b> Call or book, plus one backup. Six equally loud buttons is the same as none.</li>
<li><b>The thank-you page or message says what happens next</b> and when. “We’ll call you within 15 minutes during business hours” beats “Thanks for your submission.”</li>
</ol>
<!--fig:stats-->
<p>Mobile is the default here. {SRC['pew']} found 91% of U.S. adults own a smartphone, and 16% have one but no home broadband, and about 83% of the landing page visits in {SRC['ub']} were on phones. So test the form on your own phone with autofill on. If the phone field rejects “(281) 555-…” because it wants digits only, you’re losing people for no reason. And if you use a chatbot, make sure it hands off to a human quickly and doesn’t trap people in a menu. A bad bot is worse than no bot. If you can’t tell where people get stuck, {SRC['clarity']} is free and records sessions with form inputs masked.</p>
<p>The homepage has its own rules, covered in {L('/blog/what-makes-a-homepage-convert/', 'what makes a homepage convert')}. If you run ads, the page they point to should be built differently again; see {L(LP, 'Landing Pages 101')}.</p>"""),

            ("Part 4: Does every lead get a fast answer? (points 17 to 21)", f"""<p>This is the part that separates a lead machine from a nice website. A form submission isn’t a customer. It’s a person who will talk to whoever calls first.</p>
<ol start="17">
<li><b>Form notifications go to at least two monitored places,</b> like a shared inbox and a phone, and into a CRM or at least a spreadsheet. Submit a test lead monthly.</li>
<li><b>Every form lead gets an automatic text or email within a minute</b> confirming you got it and saying when you’ll call.</li>
<li><b>Missed calls get a text back.</b> Most phone systems and call tracking tools can do this automatically.</li>
<li><b>You have an after-hours plan.</b> An answering service, an on-call phone, or at minimum an honest message about when you’ll call back. In Houston this matters more than most places: the week after a hurricane or a hard freeze, call volume for roofers, plumbers, tree crews and restoration companies can jump far beyond what the office can answer. Our {L('/blog/hurricane-season-marketing-playbook-houston-the-woodlands/', 'hurricane season playbook')} covers that surge.</li>
<li><b>One named person owns follow-up,</b> with a target response time and a rule for how many attempts before a lead is closed out.</li>
</ol>
<!--fig:afterform-->
<p>How fast is fast enough? Our {L('/blog/speed-to-lead-response-time-follow-up-crm/', 'speed to lead guide')} goes through the research and realistic targets by channel. The short version: minutes, not hours, during business hours.</p>"""),

            ("Part 5: Can you see what’s working? (points 22 to 25)", f"""<ol start="22">
<li><b>Form submissions and phone clicks are tracked as key events in GA4.</b> Google renamed GA4 conversions to key events; you mark them under Admin, then Key events, per {SRC['keyev']}. If you run Google Ads, create your Ads conversions from those key events or with the Google Ads tag.</li>
<li><b>Calls are tracked to their source.</b> A tap on a phone number isn’t a call. {SRC['calls']} swap the number on your site for ad visitors so you can see which campaigns make the phone ring, and you set the minimum call length that counts. A call tracking provider covers organic, Google Business Profile and offline sources too. See our {L('/blog/call-tracking-which-ads-make-phone-ring/', 'call tracking guide')}.</li>
<li><b>Links you control carry UTM tags.</b> The Google Business Profile website link, email newsletters, social bios. Otherwise GBP visits show up as plain organic or direct traffic and you can’t tell them apart.</li>
<li><b>Once a month, someone looks at leads by page and by source,</b> and checks which became paying customers. Our guide to {L('/blog/track-form-submissions-phone-calls-ga4-google-ads/', 'tracking forms and calls in GA4')} has the setup steps.</li>
</ol>
<p>The reason this matters is plain math. Below is an illustrative site with the same 2,000 monthly visitors at different conversion rates.</p>
<!--fig:sametraffic-->
<p>Going from 1% to 3% triples the leads without one more visitor. You can only aim at that if you can measure it. Once leads are tracked, {L(CF, 'From Clicks to Customers')} shows how to follow them all the way to a paid invoice.</p>"""),

            ("What does it take to fix each part?", f"""<p>Not everything on this list is a project. Some fixes take ten minutes. Here’s a rough guide to effort, based on what we see when we take over sites in Houston and The Woodlands.</p>
<div class="bp-tbl"><table>
<thead><tr><th>Fix</th><th>Typical effort</th><th>Who usually does it</th></tr></thead>
<tbody>
<tr><td>Tap-to-call header, clickable numbers, test form routing</td><td>An hour or two</td><td>Owner or office manager with site access</td></tr>
<tr><td>Auto-reply text, missed-call text-back</td><td>An afternoon</td><td>Whoever runs your phone system or CRM</td></tr>
<tr><td>GA4 key events and call tracking</td><td>A day, plus testing</td><td>Marketing person or agency</td></tr>
<tr><td>Reviews widget, license and real photos</td><td>A day or two, plus a photo shoot</td><td>Owner plus web designer</td></tr>
<tr><td>Individual service pages and town pages</td><td>Several weeks, written properly</td><td>Writer plus web designer or SEO</td></tr>
<tr><td>Speed fixes on a slow theme</td><td>A day to a rebuild, depending on the site</td><td>Developer</td></tr>
</tbody></table></div>
<p>For dollar figures, our {L('/blog/how-much-does-a-website-cost-the-woodlands/', 'website cost guide')} and {L('/blog/website-maintenance-cost-houston/', 'maintenance cost guide')} cover Houston-area ranges.</p>"""),

            ("Should you fix your website or rebuild it?", f"""<p>Fix it if you scored 11 or more and the site runs on a platform you can edit yourself. Most points on this scorecard are content and configuration, not design.</p>
<p>Rebuild if the site can’t do basic things: you can’t add pages without a developer, it fails Core Web Vitals on every page because of the theme, it isn’t mobile friendly, or nobody knows who has the login. Our list of {L('/blog/signs-your-website-needs-a-redesign/', 'signs your website needs a redesign')} helps with the call. If you rebuild, protect what already ranks; we wrote a whole post on {L('/blog/website-redesign-without-losing-seo-rankings/', 'redesigning without losing SEO rankings')} because so many redesigns tank traffic for months.</p>
<p>Either way, don’t let a rebuild delay Parts 4 and 5. Follow-up and tracking work on any site, old or new, and they’re usually the cheapest points on the board.</p>"""),

            ("A 90-day plan to turn your website into a lead machine", f"""<!--fig:plan-->
<p>Score the site again at day 90. Most businesses that work through Parts 3 to 5 gain several points without touching the design.</p>
<p>Our {L('/services/web-design-seo-pr/', 'web design and SEO team')} does this kind of work for businesses across The Woodlands, Spring, Conroe and the rest of Greater Houston. If you’d like a senior strategist to look at your site, your traffic and your goals and build a plan around them, <a href="/contact/">get in touch</a>.</p>"""),
        ],
        "faq": [
            ("Why does my website get traffic but no leads?",
             "Usually because the traffic doesn’t match what you sell, the page doesn’t make the next step easy, or leads arrive and nobody sees them. Check which pages get the visits in Google Analytics, make sure those pages name your service and area, add a tap-to-call button and a short form, then submit a test lead to confirm it reaches someone who will respond quickly."),
            ("How many leads should a small business website get per month in Houston?",
             "There’s no single number, because it depends on traffic and what you sell. A more useful measure is conversion rate: leads divided by visitors. Many local service sites convert somewhere around 1% to 5% of all visitors, and paid search traffic usually converts higher. Track your own rate for three months, fix the weak points on this scorecard, and measure the change against that baseline."),
            ("Do I need a chatbot on my business website?",
             "Not necessarily. A chat or text option helps when people have quick questions and someone answers within minutes. An automated bot that loops through menus or can’t hand off to a person can do more harm than good. Many Houston service businesses get more from a simple text-us button and a missed-call text-back than from a chatbot, so start there and add chat only if you can staff it."),
            ("Should I put prices on my website?",
             "In most cases, give a price range, a starting price or a plain explanation of what affects the price. Exact quotes online are rarely possible for service work, but complete silence on price makes visitors assume the worst and fills your calendar with bad-fit calls. A range filters out people who can’t afford you and gives serious buyers the confidence to reach out."),
            ("How long does it take to see more leads after fixing a website in The Woodlands?",
             "Fixes to calls to action, forms and follow-up can show results within weeks, because they affect visitors you already have. New service and town pages take longer, often a few months, to rank in Google. Measure leads per month and conversion rate before you start so you can compare honestly, and expect the fastest gains from the follow-up and tracking parts of this scorecard."),
        ],
        "figures": {
            "brochure": {
                "type": "compare",
                "title": "Brochure site vs. lead machine",
                "left": {"title": "Brochure website", "items": [
                    "One “Services” page with bullet points",
                    "Phone number in the footer",
                    "Testimonials page from years ago",
                    "Form emails one person’s inbox",
                    "No idea which pages bring leads",
                ]},
                "right": {"title": "Lead machine", "items": [
                    "A page per service and key town",
                    "Tap-to-call and text on every screen",
                    "Recent Google reviews next to buttons",
                    "Instant reply and a named owner",
                    "Leads tracked by page and source",
                ]},
                "alt": "Comparison of a brochure website and a lead generating website for Houston and The Woodlands small businesses",
                "caption": "Same design budget, very different results. Most of the difference is after the click.",
            },
            "towns": {
                "type": "map",
                "title": "Name the towns you actually serve",
                "sub": "An example service area for a business based in The Woodlands",
                "highlight": ["The Woodlands", "Spring", "Conroe", "Tomball", "Magnolia", "Kingwood", "Shenandoah"],
                "note": "Illustrative example. Give the towns that produce most of your jobs their own pages.",
                "alt": "Map of a service area around The Woodlands including Spring, Conroe, Tomball, Magnolia and Kingwood for website lead generation in Houston",
                "caption": "Point 2 of the scorecard: real town pages for the places your customers live.",
            },
            "trust": {
                "type": "checklist",
                "title": "Trust signals to put next to the button",
                "items": [
                    "Star rating and review count",
                    "Two or three reviews from the last three months",
                    "Photo of the actual owner or crew",
                    "License number where your trade requires one",
                    "Years in business and where you’re based",
                    "Warranty or guarantee in plain words",
                    "Price range or starting price",
                    "Recognizable local work or clients",
                ],
                "alt": "Checklist of trust signals for a lead generating website for Houston and The Woodlands businesses",
                "caption": "Trust works best at the moment someone is deciding whether to tap.",
            },
            "stats": {
                "type": "stats",
                "title": "What local customers do before they call",
                "stats": [["97%", "read reviews for local businesses"], ["54%", "visit the website after positive reviews"], ["68%", "need at least four stars"], ["74%", "only care about the last three months"]],
                "note": "Source: BrightLocal Local Consumer Review Survey 2026, 1,002 U.S. adults.",
                "alt": "Statistics from BrightLocal on how consumers use reviews and websites before contacting local businesses in Houston and The Woodlands",
                "caption": "Reviews send people to your site. The site has to finish the job.",
            },
            "afterform": {
                "type": "steps",
                "title": "What should happen after someone submits your form",
                "steps": [
                    ["Second 0", "Lead lands in the CRM and two phones buzz."],
                    ["Under 1 minute", "Auto text: we got it, here’s when we’ll call."],
                    ["Within minutes", "A named person calls during business hours."],
                    ["Same day", "Second attempt by text if there’s no answer."],
                    ["Next days", "Set number of follow-ups, then mark the outcome."],
                ],
                "note": "Illustrative timeline. Set targets your team can actually hit.",
                "alt": "Steps for following up on website form leads quickly for Houston and The Woodlands service businesses",
                "caption": "A lead machine includes the people who answer it.",
            },
            "sametraffic": {
                "type": "columns",
                "title": "Same traffic, different results",
                "sub": "Monthly leads from 2,000 visitors at different conversion rates",
                "labels": ["1% (20)", "2% (40)", "3% (60)", "5% (100)"],
                "values": [20, 40, 60, 100],
                "highlight": [2],
                "y_label": "Leads",
                "note": "Illustrative example",
                "alt": "Column chart of website leads at different conversion rates from the same traffic for a Houston or The Woodlands business",
                "caption": "Doubling your conversion rate is often cheaper than doubling your traffic.",
            },
            "plan": {
                "type": "steps",
                "title": "90 days to a lead machine",
                "steps": [
                    ["Days 1 to 7", "Score the site. Fix tap-to-call, form routing and test leads."],
                    ["Days 8 to 30", "Auto replies, missed-call text-back, GA4 key events, call tracking."],
                    ["Days 31 to 60", "Reviews near buttons, real photos, price ranges, license info."],
                    ["Days 61 to 90", "New service and town pages. Rescore and compare leads."],
                ],
                "alt": "Ninety-day plan to turn a small business website into a lead machine in Houston and The Woodlands",
                "caption": "Cheapest, fastest points first. Content last, because it takes longest to pay off.",
            },
        },
    },

    # ------------------------------------------------------------------ post 3: conversion funnel math
    {
        "slug": "clicks-to-customers-conversion-funnel",
        "date": "2026-04-23",
        "modified": "2026-11-28",
        "title": "From Clicks to Customers: How Houston Businesses Find and Fix Conversion Funnel Leaks",
        "seo_title": "From Clicks to Customers: Fix Your Conversion Funnel",
        "desc": "Funnel math for Houston and The Woodlands businesses: measure every step from ad click to paid job, find the stage leaking the most money, and fix it first.",
        "category": "Strategy",
        "icons": ["Google Ads", "Google Analytics", "HubSpot"],
        "art": "b5",
        "hero": "filter",
        "hero_alt": "Illustration of a conversion funnel from clicks to customers for Houston and The Woodlands businesses",
        "related": ["understanding-cost-per-lead", "speed-to-lead-response-time-follow-up-crm", "measure-marketing-success-metrics"],
        "sections": [
            (None, f"""<p>Say you spend $3,000 a month on Google Ads for a home service business in Houston. At the $7.85 median click cost for home and home improvement in {SRC['ws']}, that buys roughly 380 clicks. At that category’s 7.33% median conversion rate, you get about 28 leads.</p>
<p>Now the part the ad platform never shows you. Say your team reaches 80% of those leads (22 people). Half of those book an estimate (11). Half of the estimates sign (between 5 and 6 jobs). That’s about $540 in ad spend per job.</p>
<p>Improve each of those four rates by 10% (a slightly better page, a faster callback, a better estimate follow-up) and the same $3,000 produces about 8 jobs. Cost per job falls to roughly $370. Nobody bought a single extra click.</p>
<p>That chain of percentages is your conversion funnel. This post is about measuring it and fixing the weakest link first. All the numbers above are illustrative except the two WordStream medians; plug in your own as you go.</p>"""),

            ("What is a conversion funnel, and how do you fix one?", f"""<p><b>Short answer:</b> a conversion funnel is the chain of steps between someone seeing your ad or listing and paying you: click, lead, conversation, estimate or appointment, sale. To fix it, measure the rate at each step, find the step losing the most people compared with what’s normal for your business, and fix that one before buying more traffic.</p>
<p>Marketing people draw funnels with stages like “awareness” and “consideration.” Useful for planning, not much help when you’re trying to figure out why April was slow. For a local business, a funnel you can actually measure looks like this:</p>
<!--fig:funnel-->
<p>The top half lives in your ad platforms and Google Analytics. The bottom half lives in your phone system, your CRM, your estimating software and your bank account. The leaks hide in the gap between the two, because few businesses connect them.</p>"""),

            ("How do you calculate conversion rate at each stage?", f"""<p>Each stage has one number, and each number is a simple division. Here they are, with where to find the inputs.</p>
<div class="bp-tbl"><table>
<thead><tr><th>Stage</th><th>Rate to track</th><th>Formula</th><th>Where the numbers live</th></tr></thead>
<tbody>
<tr><td>Impression to click</td><td>Click-through rate</td><td>Clicks ÷ impressions</td><td>Google Ads, Meta Ads Manager, Search Console</td></tr>
<tr><td>Click to lead</td><td>Conversion rate</td><td>Leads (forms + real calls) ÷ clicks or sessions</td><td>Google Ads, GA4 key events, call tracking</td></tr>
<tr><td>Lead to conversation</td><td>Contact rate</td><td>Leads you actually spoke with ÷ leads</td><td>CRM, call logs</td></tr>
<tr><td>Conversation to appointment</td><td>Booking rate</td><td>Estimates or appointments booked ÷ conversations</td><td>CRM, scheduling software</td></tr>
<tr><td>Appointment to sale</td><td>Close rate</td><td>Paid jobs ÷ estimates or appointments</td><td>CRM, invoicing or estimating software</td></tr>
<tr><td>Whole funnel</td><td>Cost per customer</td><td>Marketing spend ÷ new paying customers</td><td>All of the above, plus your books</td></tr>
</tbody></table></div>
<p>Two definitions trip people up. “Leads” should mean real inquiries, not every phone call over 10 seconds and not spam form fills. And “clicks” on Meta should be landing page views, not link clicks, which include people who bailed before the page loaded.</p>
<p>If you only track one number below the click, make it cost per customer. Cost per lead is useful (we wrote a whole {L('/blog/understanding-cost-per-lead/', 'post on cost per lead')}), but a cheap lead that never answers the phone is the most expensive lead you’ll buy.</p>"""),

            ("Why fixing the funnel usually beats buying more clicks", f"""<p>Funnel stages multiply. That’s the whole idea, and it has two consequences owners don’t always see.</p>
<p>First, a 10% improvement anywhere in the chain produces the same 10% more customers. Fixing a contact rate from 70% to 77% is worth exactly as much as cutting your cost per click by a tenth, and it’s usually much cheaper to do. You can’t make Google charge less. You can make sure someone answers the phone.</p>
<p>Second, small gains stack. Four modest improvements compound into a big one.</p>
<!--fig:stack-->
<p>The flip side: buying more traffic into a leaky funnel scales the leak. If 40% of your leads never get a callback, doubling your ad budget doubles the number of people who had a bad first experience with your company. In a market like The Woodlands, where people ask each other for recommendations in neighborhood groups, that has a cost too.</p>"""),

            ("How do I see my funnel in Google Analytics 4?", f"""<p>GA4 can show the website half of the funnel. First mark your form submissions and call clicks as key events (Admin, then Key events, per {SRC['keyev']}). Then open Explore, pick the {SRC['funnel']} template, and add up to ten steps. Each step is an event or a page condition, like “viewed a service page,” then “clicked the call button or started the form,” then “submitted the form.”</p>
<p>You’ll choose between an open funnel, where people can enter at any step, and a closed one, where they have to enter at the first step. For a local business site we usually start closed, beginning with a service page view, because that’s the path we’re trying to improve.</p>
<!--fig:ga4-->
<p>Breaking the funnel down by device and by session source is where it gets interesting. A big mobile-only drop at the form step is often a form problem (a field that fights autofill, a captcha). A drop that only shows up for paid social traffic is often a mismatch between ad and page.</p>
<p>GA4 stops at the website. It can’t tell you whether the lead got a callback or signed a contract. For that you need a CRM, or at least a spreadsheet, where every lead gets a source and an outcome. Our guide to {L('/blog/track-form-submissions-phone-calls-ga4-google-ads/', 'tracking forms and calls')} sets up the GA4 side; the {L('/blog/measure-marketing-success-metrics/', 'marketing metrics guide')} covers which numbers to report monthly.</p>"""),

            ("Where is my funnel leaking? Five leaks, in the order we check them", f"""<p>We check in this order because it runs from cheapest-to-diagnose to most work, and because a leak higher up can make everything below it look broken.</p>
<h3>Leak 1: clicks that should never have happened</h3>
<p>Wrong searches, wrong places. Read your search terms report: “jobs,” “DIY,” “cheap,” “free,” “salary” and competitors’ brand names are common culprits. Then check where clicks come from. A Woodlands company whose leads include people in Galveston and Beaumont has a location setting problem, often “presence or interest” targeting left on instead of presence only.</p>
<!--fig:wherefrom-->
<p>Our {L('/blog/google-ads-not-converting-clicks-no-calls/', 'Google Ads self-audit')} goes through search terms, locations and networks in detail. If lead forms are filling with junk, see {L('/blog/google-ads-click-fraud-spam-leads/', 'click fraud and spam leads')}.</p>
<h3>Leak 2: the page</h3>
<p>Good clicks, few leads. The click-to-lead rate is low compared with your own history or rough category benchmarks. The fix is usually message match, speed, and a first screen with a button on it. {L(LP, 'Landing Pages 101')} covers ad pages; {L(LM, 'the website lead machine scorecard')} covers the rest of the site.</p>
<h3>Leak 3: the phone and the inbox</h3>
<p>This is the leak we find most often, and the one owners are most surprised by. Listen to a week of recorded calls. Count the ones that rang out, went to a full voicemail, or got “can I get your number and have someone call you back?” and then no callback. Check how long form leads waited for a first contact. If you use {SRC['calls']}, set a minimum call length that filters out wrong numbers and hang-ups, so “calls” in your reports means conversations. Our {L('/blog/speed-to-lead-response-time-follow-up-crm/', 'speed to lead guide')} has targets and a follow-up process; our {L('/blog/call-tracking-which-ads-make-phone-ring/', 'call tracking guide')} covers recording and tagging calls.</p>
<h3>Leak 4: estimate to sale</h3>
<p>Leads book, then don’t buy. It’s the stage owners watch least, since by now the marketing “worked.” Common causes: no follow-up after the estimate, quotes that arrive days later, no financing option on big jobs, or a salesperson who meets the customer for the first time at the door with no reviews or photos sent ahead. One follow-up text two days after an estimate, with a couple of photos of similar work in the same neighborhood, costs nothing.</p>
<h3>Leak 5: no second chance</h3>
<p>Most visitors don’t act on the first visit. Retargeting ads and a simple email or text sequence bring back people who were interested but busy. See {L('/blog/retargeting-explained/', 'retargeting explained')} and {L('/blog/email-marketing-basics/', 'email marketing basics')}.</p>
<!--fig:vanity-->"""),

            ("What’s a good conversion rate for Google Ads?", f"""<p>It depends on the industry, the offer and how you count a conversion, so take any benchmark as a rough guide. {SRC['ws2']} covered 16,446 U.S. search campaigns from April 2024 through March 2025 and reported medians.</p>
<!--fig:benchmarks-->
<p>Across all industries, the medians were a 6.66% click-through rate, a $5.26 cost per click, a 7.52% conversion rate and a $70.11 cost per lead. For landing pages in general, {SRC['ub']} put the median at 6.6%.</p>
<p>Two cautions. Your own history is a better benchmark than anyone’s average, because your offer, your market and your definition of a conversion are yours. And a conversion rate that’s suspiciously high often means you’re counting something that isn’t a lead, like every click on a phone number or a scroll event. Before celebrating a 20% conversion rate, check what’s being counted. Our {L('/blog/google-ads-cost-per-click-houston-benchmarks/', 'Houston CPC benchmarks')} add local context to the click costs.</p>"""),

            ("Send the bottom of the funnel back to Google and Meta", f"""<p>Ad platforms optimize toward whatever you tell them a conversion is. If that’s “form submitted,” smart bidding will find you more people who submit forms, including the ones who never answer.</p>
<p>The better setup feeds later stages back in. Google Ads {SRC['offline']} work like this: each ad click gets a Google Click ID (GCLID), your form stores it with the lead, and when that lead later books or buys, the CRM sends the GCLID back with the conversion type and date. Google now recommends the upgraded version, enhanced conversions for leads, which also matches hashed first-party data like email addresses. Google’s help page notes that from June 15, 2026, these uploads move to its Data Manager API, so older custom integrations may need updating.</p>
<p>Meta has its Conversions API for the same idea. Many CRMs used by local businesses, HubSpot among them, have integrations that handle both once the click IDs are captured on the form. The most common failure we see is boring: the hidden GCLID field was never added to the form, so there’s nothing to send back.</p>
<p>You don’t need perfection to start. Even marking leads as “qualified” or “junk” in your CRM and sending the qualified ones back as a separate conversion gives the algorithm something better to chase. It takes a few weeks of data before bidding shifts, so don’t judge it in the first ten days.</p>"""),

            ("How Houston’s seasons bend your funnel", f"""<p>Funnel rates aren’t fixed. In Houston they move with the weather and the calendar, and comparing June with February can fool you.</p>
<ul>
<li><b>Summer heat</b> pushes AC, pool and pest searches up and usually improves click-to-lead rates for those trades, because people with a problem convert. Contact rates often fall at the same time, because the office is swamped.</li>
<li><b>Freezes</b> produce a burst of plumbing and irrigation calls in a matter of days. The funnel’s weak point becomes capacity, not marketing.</li>
<li><b>Hurricane season</b>, June through November, brings surges for roofing, tree, generator and restoration companies, and quiet weeks for almost everyone else when a storm is in the Gulf. Our {L('/blog/hurricane-season-marketing-playbook-houston-the-woodlands/', 'hurricane season playbook')} covers both sides.</li>
<li><b>Calendar events</b> like rodeo season and the holidays shift restaurant, retail and event demand. See the {L('/blog/houston-marketing-calendar-2027/', 'Houston marketing calendar')}.</li>
</ul>
<p>Growth bends it too. {SRC['abc13']} that the Houston metro added 126,720 people between July 2024 and July 2025, more than any other U.S. metro, and a lot of them landed in fast-growing suburbs like Conroe, Katy and Fulshear. New residents have no favorite plumber or dentist yet. They tend to click more ads, read more reviews and shop around more before booking, which can lower close rates while raising lead volume.</p>
<p>Compare each month with the same month last year when you can, and look at the whole funnel. A drop in leads during a storm week tells you nothing about your landing page.</p>"""),

            ("A 30/60/90-day plan to fix your conversion funnel", f"""<!--fig:plan-->
<p>By day 90 you should know your cost per customer by channel, which is the number that tells you where the next marketing dollar should go.</p>
<p>Our {L('/services/search-marketing/', 'search')} and {L('/services/paid-social-advertising/', 'paid social')} teams build this kind of tracking for businesses around Houston and The Woodlands. If you’d like a senior strategist to map your funnel, find where it leaks and build a plan around your goals, <a href="/contact/">get in touch</a>.</p>"""),
        ],
        "faq": [
            ("What is a good conversion rate for Google Ads in Houston?",
             "WordStream’s 2025 benchmarks put the median Google search conversion rate at 7.52% across U.S. industries, with home and home improvement at 7.33% and attorneys at 5.09%. Houston businesses land all over that range depending on the offer, the landing page and what counts as a conversion. Your own past results are a better yardstick, and only real leads, not every phone click, should count."),
            ("How do I track a lead from click to closed sale?",
             "Capture the source of every lead when it arrives, using UTM tags, the Google click ID on your forms and call tracking numbers. Store each lead in a CRM with that source attached, then record outcomes like contacted, booked and sold. Report cost per customer by source monthly, and import qualified leads and sales back into Google Ads and Meta so their bidding learns from real outcomes."),
            ("What is the difference between a sales funnel and a marketing funnel?",
             "People use the terms loosely. A marketing funnel usually covers the steps up to a lead: seeing an ad, clicking, visiting the site and making an inquiry. A sales funnel picks up from there: the first conversation, the estimate or appointment, and the signed deal. For a small business it works best to treat them as one funnel and measure every step, because leaks often sit at the handoff."),
            ("Why do my Google Ads leads not turn into customers?",
             "The most common reasons are leads from the wrong searches or locations, slow or missed follow-up, and weak estimate follow-through. Start by listening to recorded calls and checking how long form leads wait for a response. Then review search terms and location reports. If leads are real and contacted quickly but still don’t buy, look at pricing, proof and how quotes are delivered."),
            ("How long should I wait before judging changes to my funnel?",
             "Give most changes at least two to four weeks, longer if you only get a handful of leads a week, so normal ups and downs even out. Compare against the same period before the change and, for seasonal Houston businesses, the same month last year. Avoid judging anything during a storm, freeze or holiday week, since those swing demand far more than a page or process change will."),
        ],
        "figures": {
            "funnel": {
                "type": "funnel",
                "title": "A local business funnel you can measure",
                "stages": [["Clicks", "380"], ["Leads", "28"], ["Conversations", "22"], ["Estimates booked", "11"], ["Paid jobs", "5 to 6"]],
                "note": "Illustrative example: $3,000 a month at WordStream’s home improvement medians, then assumed contact, booking and close rates.",
                "alt": "Conversion funnel from clicks to leads to paid jobs for a Houston and The Woodlands home service business",
                "caption": "The top two stages show up in your ad account. The bottom three only show up if you track them.",
            },
            "stack": {
                "type": "columns",
                "title": "Small gains stack",
                "sub": "Paid jobs per month from the same $3,000, as each stage improves 10%",
                "labels": ["Today: 5.6", "Page: 6.2", "Contact: 6.8", "Book: 7.5", "Close: 8.2"],
                "values": [56, 61, 67, 74, 82],
                "highlight": [4],
                "note": "Illustrative example: 5.6 jobs today rising to about 8.2 when all four rates improve 10%.",
                "alt": "Column chart showing how small conversion funnel improvements compound for a Houston or The Woodlands business",
                "caption": "Four modest fixes, about 46% more customers, zero extra ad spend.",
            },
            "ga4": {
                "type": "steps",
                "title": "Build a website funnel in GA4",
                "steps": [
                    ["Mark key events", "Form submit and call click under Admin, then Key events."],
                    ["Open Explore", "Start a new Funnel exploration."],
                    ["Add steps", "Service page view, form start or call click, form submit."],
                    ["Pick closed", "Users must start at a service page."],
                    ["Break it down", "By device and session source to find the drop."],
                ],
                "alt": "Steps to build a conversion funnel exploration in Google Analytics 4 for a Houston or The Woodlands business website",
                "caption": "GA4 covers the website half. A CRM covers the rest.",
            },
            "wherefrom": {
                "type": "map",
                "title": "Are your clicks coming from where you work?",
                "sub": "Example: a Woodlands company that serves north Houston only",
                "highlight": ["The Woodlands", "Spring", "Conroe", "Shenandoah", "Tomball", "Magnolia"],
                "note": "Illustrative example. Check the locations report for clicks outside your service area.",
                "alt": "Map of a north Houston service area around The Woodlands used to check Google Ads location targeting for funnel leaks",
                "caption": "Leads from towns you don’t serve are Leak 1, and they make every stage below look worse.",
            },
            "vanity": {
                "type": "compare",
                "title": "Activity numbers vs. funnel numbers",
                "left": {"title": "Looks good in a report", "items": [
                    "Impressions",
                    "Website sessions",
                    "Clicks on the phone number",
                    "Form fills, junk included",
                    "Cost per lead alone",
                ]},
                "right": {"title": "Tells you what to fix", "items": [
                    "Click-to-lead rate by page",
                    "Contact rate within an hour",
                    "Booking rate per conversation",
                    "Close rate per estimate",
                    "Cost per paying customer",
                ]},
                "alt": "Comparison of vanity metrics and conversion funnel metrics for Houston and The Woodlands small businesses",
                "caption": "The left column isn’t useless. It just can’t tell you where the money leaks.",
            },
            "benchmarks": {
                "type": "bars",
                "title": "Google search ads: median conversion rate",
                "sub": "U.S. campaigns, April 2024 to March 2025",
                "items": [["Physicians and surgeons", 11.62, "11.62%"], ["Dentists", 9.08, "9.08%"], ["All industries", 7.52, "7.52%"], ["Home and home improvement", 7.33, "7.33%"], ["Health and fitness", 6.80, "6.80%"], ["Attorneys and legal", 5.09, "5.09%"]],
                "highlight": [2],
                "note": "Source: WordStream 2025 Google Ads benchmarks, 16,446 campaigns, medians.",
                "alt": "Bar chart of Google Ads conversion rate benchmarks by industry for comparing Houston and The Woodlands campaigns",
                "caption": "Use these as a sanity check. Your own history is the better benchmark.",
            },
            "plan": {
                "type": "steps",
                "title": "30/60/90 days to a tighter funnel",
                "steps": [
                    ["Days 1 to 30: measure", "Track forms and calls, log every lead’s source and outcome, listen to calls."],
                    ["Days 31 to 60: fix the worst leak", "Usually follow-up speed or wrong clicks. One fix at a time."],
                    ["Days 61 to 90: feed it back", "Import qualified leads and sales into Google Ads and Meta."],
                    ["Day 90: decide", "Compare cost per customer by channel and move budget."],
                ],
                "alt": "Thirty, sixty and ninety day plan to fix a conversion funnel for a Houston or The Woodlands business",
                "caption": "Measure first. Most funnels can’t be fixed until someone can see them.",
            },
        },
    },
]
