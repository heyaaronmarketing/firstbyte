"""Refresh batch (module t_k): three existing thin branding posts rewritten in place, same slugs.

The three posts are related, so each targets a different search intent and they cross-link:
1. what-is-a-brand-really: "what is a brand" / "brand vs logo" / "is branding worth it for a small business"
   (plain-English explainer: definitions, the six parts, touchpoints, name vs DBA vs trademark, how to measure).
2. psychology-of-logos: "logo psychology" / "what makes a good logo" / "do logo shapes matter" (myth-buster built
   on the research, plus a Houston stress test for signs, trucks, favicons and Google Business Profile).
3. brand-colors-that-build-trust: "how to choose brand colors" / "color psychology for business" / "brand color
   contrast" (step-by-step guide: competitor audit, palette, WCAG contrast, Houston sun and sign rules, spec sheet).
Costs are left to the existing cost guide (branding-logo-design-cost-houston), which all three link to.

Research:
- AMA Dictionary definition of brand (via marketing-dictionary.org): "a name, term, design, symbol or any other
  feature that identifies one seller's good or service as distinct from those of other sellers."
- Edelman Trust Barometer 2025 Special Report: Brand Trust, From We to Me: 15,000 respondents in 15 countries,
  April 24 to May 5, 2025; trust ranks with quality and price as a purchase consideration; 80% trust the brands
  they use.
- Google Search Central blog (Nov 2025): branded queries filter in Search Console; Search Engine Roundtable (March
  11, 2026): rollout under way, top-level properties only.
- Google Business Profile guidelines for representing your business: no taglines, service or location info in the
  name; violations can lead to suspension. Business Profile photo guidelines: JPG or PNG, 10 KB to 5 MB, 720 x 720
  recommended, 250 x 250 minimum; logo is highlighted when the profile has basic info.
- Jenni Romaniuk, Building Distinctive Brand Assets (Oxford University Press): fame and uniqueness.
- Texas Secretary of State Form 503 instructions: assumed name certificate gives no name protection.
- USPTO: TESS retired Nov 30, 2023, replaced by the trademark search system at tmsearch.uspto.gov.
- Henderson and Cote, "Guidelines for Selecting or Modifying Logos," Journal of Marketing 62 (April 1998): 195
  logos; high-recognition logos "very natural, very harmonious, and moderately elaborate"; false recognition driven
  by characteristics that make logos less distinctive.
- Association for Psychological Science on Jiang, Gorn, Galli and Chattopadhyay (Journal of Consumer Research):
  circular logos raised comfort ratings, angular logos raised durability ratings; 109 students in the reported study.
- Nike: Carolyn Davidson, Portland State student, invoiced $35 in 1971; Phil Knight, "I don't love it, but it will
  grow on me."
- Google Search Central favicon guidelines: square 1:1, at least 8 x 8, larger than 48 x 48 recommended.
- Google Research blog (Aug 29, 2012): aesthetic first impressions of websites form in about 17 to 50 ms; high
  visual complexity and low prototypicality rated less beautiful.
- The Woodlands Township Commercial Planning and Design Standards (recorded Aug 2026): monument sign background one
  neutral color, text and background contrasting, logo max 20% of text area (6.6.J); building sign logos approx 20%
  of message area (6.6.K); temporary signs single neutral background, max two letter colors, colored logos max 20%
  (6.7.A); new business banners white, gray or black backgrounds (6.7.H); window graphics white vinyl (6.6.M).
- W3C Understanding WCAG 2.2 SC 1.4.3: 4.5:1 normal text, 3:1 large text (18pt, or 14pt bold); logotypes exempt.
  SC 1.4.11 non-text contrast 3:1; SC 1.4.1 use of color. WebAIM contrast checker.
- National Eye Institute: about 1 in 12 men have color vision deficiency; red-green most common.
- Labrecque and Milne, "Exciting red and competent blue," Journal of the Academy of Marketing Science 40 (2012),
  four studies on hue, saturation and value and brand personality.
- Avery Dennison durability bulletin: non-vertical applications 50% less than stated durability, horizontal not
  warranted; durability reduced in high temperature or humidity.
- Smithsonian on Pantone 2026 Color of the Year, Cloud Dancer (PANTONE 11-4201), first white pick.
Contrast ratios in the colors figure were computed with the WCAG relative luminance formula.
Competitor/PAA phrasing read for "what is a brand", "brand vs logo", "what is branding for small business",
"logo psychology", "what makes a good logo", "logo shapes meaning", "how to choose brand colors", "color psychology
in marketing", "brand colors trust", "brand color contrast accessibility".
"""

A = lambda url, name: f'<a href="{url}" target="_blank" rel="noopener">{name}</a>'  # noqa: E731

SRC = {
    # brand post
    "ama": A("https://marketing-dictionary.org/b/brand/", "The American Marketing Association’s dictionary"),
    "edelman": A("https://www.edelman.com/trust/2025/trust-barometer/special-report-brands", "Edelman’s 2025 brand trust report"),
    "gsc": A("https://developers.google.com/search/blog/2025/11/search-console-branded-filter", "branded queries filter"),
    "ser": A("https://www.seroundtable.com/branded-queries-filter-rolling-out-in-search-console-41064.html", "Search Engine Roundtable"),
    "gbpname": A("https://support.google.com/business/answer/3038177?hl=en", "Google’s guidelines for representing your business"),
    "romaniuk": A("https://www.oup.com.au/books/higher-education/management-and-marketing/9780190337148-building-distinctive-brand-assets-ebook", "Building Distinctive Brand Assets"),
    "sos503": A("https://www.sos.texas.gov/corp/instructions/503.shtml", "the Texas Secretary of State’s assumed name instructions"),
    "tess": A("https://www.uspto.gov/subscription-center/2023/retiring-tess-what-know-about-new-trademark-search-system", "the USPTO’s trademark search system"),
    # logo post
    "hc": A("https://newion.uwinnipeg.ca/~ssingh5/Lm/logo-guide.pdf", "Henderson and Cote’s study of 195 logos"),
    "jiang": A("https://www.psychologicalscience.org/news/minds-business/the-shape-of-a-logo-has-a-powerful-impact-on-consumers120911.html", "a Journal of Consumer Research study"),
    "nike": A("https://about.nike.com/en/stories/nike-swoosh-logo-history", "Nike’s own history of the Swoosh"),
    "favicon": A("https://developers.google.com/search/docs/appearance/favicon-in-search", "Google’s favicon guidelines"),
    "gbpphoto": A("https://support.google.com/business/answer/6103862?hl=en", "Business Profile photo guidelines"),
    "cpds": A("https://www.thewoodlandstownship-tx.gov/files/sharedassets/main/v/2/covenant-administration/documents/commercial-planning-and-design-standards-aug-2026-recorded.pdf", "The Woodlands Commercial Planning and Design Standards"),
    "gfirst": A("https://research.google/blog/users-love-simple-and-familiar-designs-why-websites-need-to-make-a-great-first-impression/", "Google researchers found"),
    # colors post
    "wcag": A("https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html", "WCAG 2.2 success criterion 1.4.3"),
    "nontext": A("https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html", "non-text contrast rule"),
    "usecolor": A("https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html", "use of color rule"),
    "webaim": A("https://webaim.org/resources/contrastchecker/", "WebAIM’s contrast checker"),
    "nei": A("https://www.nei.nih.gov/eye-health-information/eye-conditions-and-diseases/color-blindness", "the National Eye Institute"),
    "lm": A("https://link.springer.com/content/pdf/10.1007/s11747-010-0245-y.pdf", "Labrecque and Milne’s 2012 paper"),
    "avery": A("https://graphics.averydennison.com/content/dam/averydennison/graphics/ap/en/Instructional-Bulletins/ib-1.3-durability-ap-en.pdf", "Avery Dennison’s durability bulletin"),
    "pantone": A("https://www.smithsonianmag.com/smart-news/pantones-color-of-the-year-for-2026-is-a-blank-canvas-called-cloud-dancer-or-in-other-words-white-180987805/", "Cloud Dancer"),
}

L = lambda href, text: f'<a href="{href}">{text}</a>'  # noqa: E731

BRAND = "/blog/what-is-a-brand-really/"
LOGO = "/blog/psychology-of-logos/"
COLOR = "/blog/brand-colors-that-build-trust/"
COST = "/blog/branding-logo-design-cost-houston/"

POSTS = [
    # ------------------------------------------------------------------ post 1: what is a brand
    {
        "slug": "what-is-a-brand-really",
        "date": "2025-09-11",
        "modified": "2026-11-28",
        "title": "What Is a Brand, Really? A Plain-English Guide for Houston and The Woodlands Businesses",
        "seo_title": "What Is a Brand, Really? (It’s More Than a Logo)",
        "desc": "What a brand really is for a Houston or The Woodlands small business: brand vs. logo vs. identity, the six parts, where customers meet it, how to measure it.",
        "category": "Strategy",
        "icons": ["Google Business Profile", "Search Console", "Google"],
        "art": "b2",
        "hero": "speech",
        "hero_alt": "Illustration of a conversation bubble for a guide to what a brand is for small businesses in Houston and The Woodlands",
        "related": ["branding-logo-design-cost-houston", "brand-voice-sound-like-you", "how-to-rebrand-without-losing-customers"],
        "sections": [
            (None, f"""<p>One-line verdict: your brand is the reputation that walks into the sale before you do.</p>
<p>Ask a room of business owners in The Woodlands what a brand is and most will point at the sign over the door. The sign is part of it. So is the way your office manager answers the phone at 4:55 on a Friday, the dent in the truck parked at a customer’s house in Spring, and the three-star review from 2023 you never replied to.</p>
<p><b>Short answer:</b> a brand is what people expect from your business before they’ve dealt with you, built from everything they’ve seen, heard and experienced: your name, logo and colors, but also your prices, service, reviews and how you talk. The logo is a label for that expectation. Branding is the work of shaping it on purpose.</p>
<p>This guide is the explainer: definitions without the jargon, the six parts every small brand has, where Houston customers actually run into yours, and how to tell if it’s working. If you came here for logos specifically, read our {L(LOGO, 'logo psychology myth-buster')}. For colors, the {L(COLOR, 'step-by-step brand color guide')}. For prices, the {L(COST, 'branding and logo cost guide for Houston')}.</p>"""),

            ("What is a brand, in plain English?", f"""<p>The textbook version is narrow. {SRC['ama']} defines a brand as “a name, term, design, symbol or any other feature that identifies one seller’s good or service as distinct from those of other sellers.” That’s a brand as an identifier, the thing that stops your truck being mistaken for someone else’s.</p>
<p>Useful, but it skips the part that makes money. In practice, a brand is a prediction. When a homeowner in Kingwood sees your name in the Map Pack next to two others, they’re guessing what will happen if they call: will someone answer, will the price be fair, will the tech wear shoe covers, will they have to chase you for the warranty. The stronger and more accurate that guess, the less work your marketing has to do.</p>
<p>Say two pool service companies in Spring charge the same and do the same work. One has a clear name, the same blue on every truck and shirt, 300 reviews that mention the same tech by name, and an owner who replies to every review. The other has a clip-art logo, a different phone number on the website than on Google, and 40 reviews. The first company has a brand. The second has a business with a logo, and it will spend more per customer to win the same jobs.</p>
<p>Brands also exist whether you build one or not. Customers form an impression of a business with no logo at all. Branding just means you get a say in what that impression is.</p>"""),

            ("Brand vs. logo vs. brand identity vs. branding: what’s the difference?", f"""<p>These four words get used interchangeably in proposals, which is how owners end up paying for a logo and expecting a brand. Here’s how we use them.</p>
<div class="bp-tbl"><table>
<thead><tr><th>Term</th><th>What it is</th><th>Who controls it</th><th>Example for a Conroe HVAC company</th></tr></thead>
<tbody>
<tr><td>Brand</td><td>The expectation people hold about your business</td><td>Customers, shaped by you</td><td>“They show up when they say, and they don’t upsell you a new system you don’t need.”</td></tr>
<tr><td>Logo</td><td>The mark that labels the business</td><td>You</td><td>A wordmark with a small flame-and-snowflake symbol</td></tr>
<tr><td>Brand identity</td><td>The full visual and verbal kit: logo versions, colors, fonts, photo style, voice</td><td>You</td><td>Navy and orange, one font family, real photos of real techs, plain-spoken copy</td></tr>
<tr><td>Branding</td><td>The ongoing work of making the expectation match what you want</td><td>You, every day</td><td>Uniform rules, call scripts, review replies, truck wraps, website copy</td></tr>
</tbody></table></div>
<!--fig:versus-->
<p>The practical difference shows up in budgets. A logo is a project with an end date. Brand identity is a bigger project with an end date. Branding never ends, and most of it costs nothing but attention. If someone quotes you “branding” for a flat fee, ask which of the four they actually mean. Our {L(COST, 'cost guide')} breaks down what each level usually includes and costs in Houston.</p>"""),

            ("The six parts of a small-business brand", f"""<p>Big companies have brand architecture decks with 40 slides. A local business needs six things to be clear and consistent. Miss one and the others work harder.</p>
<!--fig:parts-->
<p><b>The promise.</b> One sentence on what customers can count on. “Same-day appointments in The Woodlands and Spring, or the diagnostic is free” is a promise. “Quality service you can trust” is wallpaper. If you can’t say yours, your customers can’t either.</p>
<p><b>The name.</b> Easy to say on the phone, easy to spell into Google, not too close to a competitor’s. We cover the legal side below.</p>
<p><b>The look.</b> Logo, colors, fonts and photo style. It needs to work on a phone screen, a truck at 60 mph on the Hardy Toll Road and a black-and-white invoice. The {L(LOGO, 'logo post')} and {L(COLOR, 'color guide')} go deep here.</p>
<p><b>The voice.</b> How you sound in ads, emails, texts and review replies. Formal or casual, funny or straight. Our post on {L('/blog/brand-voice-sound-like-you/', 'finding a brand voice that sounds like you')} has a worksheet.</p>
<p><b>The experience.</b> What actually happens: response time, arrival windows, how quotes are presented, what the invoice looks like, whether anyone follows up. This is where most small brands are made or broken, and it never appears in a logo proposal.</p>
<p><b>The reputation.</b> What other people say: reviews, referrals, neighborhood Facebook groups, and increasingly what ChatGPT or Google’s AI answers say when someone asks for a recommendation. You influence it by doing the first five well and asking happy customers to say so.</p>"""),

            ("Where do Houston customers actually meet your brand?", f"""<p>Owners tend to picture their brand where they spent the most money on it, usually the website or the building sign. Customers meet it in a different order. For a service business in Greater Houston, it often goes something like this:</p>
<ol>
<li>A truck or yard sign on the way to school in Cypress or Magnolia. They don’t notice it, but they’ll recognize it later.</li>
<li>A Google search. Your name, star rating, photos and logo in the Map Pack, next to two competitors. This is the most important three seconds your brand gets, and our post on why {L('/blog/google-business-profile-number-one-asset/', 'your Google Business Profile is your number one asset')} explains why.</li>
<li>A neighbor’s recommendation in a Nextdoor thread, or an AI answer that lists you (or doesn’t).</li>
<li>Your website on a phone. Does it look like the same company as the truck?</li>
<li>The phone call or form reply. Speed and tone here outweigh everything before it.</li>
<li>The visit itself, then the invoice, then the follow-up text asking for a review.</li>
</ol>
<!--fig:roads-->
<p>Two Houston-specific notes. Service areas here are big and car-bound, so a lot of brand recognition is built on the road: trucks on I-45, the Grand Parkway and FM 1960, signs at the entrance to a subdivision in Tomball. Consistent vehicle graphics are one of the cheapest recognition tools a home service company has.</p>
<p>And your name on Google has rules. {SRC['gbpname']} don’t allow taglines, service descriptions or location info in the business name field, and adding them “could result in the suspension of your Business Profile.” “Smith Plumbing” is a brand. “Smith Plumbing | Best Emergency Plumber Katy TX” is a suspension waiting to happen, and it looks desperate to customers too.</p>
<!--fig:journey-->"""),

            ("Is branding worth it for a small business?", f"""<p>For most local businesses, yes, though the payoff rarely shows up as a line item labeled “brand.” It shows up as things that are easy to miss: a higher close rate on quotes, more customers who ask for you by name, a little more room on price, more referrals and fewer tire-kickers.</p>
<p>The trust research points the same way. {SRC['edelman']} surveyed 15,000 people in 15 countries in spring 2025 and found trust now ranks alongside quality and price as a purchase consideration, with 80% saying they trust the brands they use. That’s a global survey about big brands, so don’t read it as a Houston number. The direction still holds locally: people buy from businesses they feel they can predict.</p>
<!--fig:trust-->
<p>Here’s how it tends to show up in the marketing accounts we run. When people already know your name, they search for it, and branded searches convert at a much higher rate than generic ones like “ac repair near me.” A business with a recognizable brand also gets more out of every other channel: the Facebook ad gets more clicks from people who’ve seen the truck, and the Map Pack listing gets the call over the unknown name with similar stars. We’re describing a pattern we see, not a guaranteed multiplier.</p>
<p>Where branding isn’t worth much money yet: a brand-new business with no customers. Get a clean name, a simple logo and a consistent profile, then spend on getting customers. You can refine the identity once you know who actually buys from you. Spending $25,000 on a brand book before your first job is how owners end up redoing it in year two.</p>"""),

            ("Your business name, DBA and trademark are three different things", f"""<p>This trips up a lot of owners in Montgomery and Harris counties, so it gets its own section.</p>
<p>Your <b>legal name</b> is what’s on your LLC or corporation filing. Your <b>assumed name</b> (DBA) is the name you trade under if it’s different, filed with the Texas Secretary of State for entities or the county clerk for sole proprietors. Per {SRC['sos503']}, an assumed name certificate doesn’t give you rights to the name. Plenty of owners think filing a DBA protects their brand. It doesn’t.</p>
<p>A <b>trademark</b> is what protects the name or logo as a brand, through use in commerce and, more strongly, federal registration. Before you print anything, run your name through {SRC['tess']} (it replaced the old TESS database in late 2023), search the Texas Secretary of State’s records, and Google it with “Houston” and your trade. Fees and filing costs are in our {L(COST, 'branding cost guide')}, so we won’t repeat them here.</p>
<p>We’re marketers, not lawyers. If a name matters a lot to you, a trademark attorney’s clearance search costs far less than a rebrand after a cease-and-desist letter.</p>"""),

            ("How to define your brand in one afternoon", f"""<p>You don’t need a workshop at a hotel on Hughes Landing. You need two hours, your three best customers in mind and a willingness to be specific. Answer these, out loud if it helps, and write down the first honest answer.</p>
<div class="bp-tbl"><table>
<thead><tr><th>Question</th><th>Weak answer</th><th>Useful answer (illustrative, for a Conroe HVAC company)</th></tr></thead>
<tbody>
<tr><td>Who are your best customers?</td><td>Homeowners</td><td>Homeowners in 10- to 25-year-old houses in Conroe, Willis and The Woodlands who want one company for the life of the system</td></tr>
<tr><td>What do they hire you for, beyond the service?</td><td>Quality</td><td>Not having to think about the AC again until next spring</td></tr>
<tr><td>What do you do that competitors don’t?</td><td>Great customer service</td><td>Two-hour arrival windows, a text with the tech’s photo, and repair-first quotes</td></tr>
<tr><td>What do customers say in reviews, word for word?</td><td>They like us</td><td>“Didn’t try to sell me a new unit.” “Showed up when he said.”</td></tr>
<tr><td>What will you never do?</td><td>Be dishonest</td><td>Quote a replacement over the phone without seeing the system</td></tr>
<tr><td>How should you sound?</td><td>Professional</td><td>Like a neighbor who happens to know HVAC: plain, calm, a bit dry</td></tr>
</tbody></table></div>
<p>The review question is the best one on the list. Customers usually describe your brand more accurately than you do, and their exact words are often better ad copy than anything an agency writes. Our {L('/blog/complete-guide-google-reviews/', 'guide to Google reviews')} covers how to get more of them.</p>
<p>From those answers, write one promise sentence and three “proof points” you can show. Then check every customer-facing thing you own against them.</p>
<!--fig:audit-->"""),

            ("How do you know if your brand is working?", f"""<p>Brand is hard to measure, which is why it gets cut first. A few signals are free and reliable enough for a local business.</p>
<p><b>Branded search.</b> People typing your name into Google is the cleanest sign of brand demand. Search Console now has a {SRC['gsc']} that splits branded from non-branded queries automatically. It was rolling out through spring 2026 for top-level properties, per {SRC['ser']}. Watch the branded share and the raw number month over month.</p>
<!--fig:branded-->
<p><b>Calls that ask for you by name.</b> If you use tracked numbers (our {L('/blog/call-tracking-which-ads-make-phone-ring/', 'call tracking guide')} shows how), listen to a sample. “I saw your truck” and “my neighbor uses you” are brand at work.</p>
<p><b>Review language.</b> Are customers repeating your promise without being asked? If the promise is “on time” and reviews keep saying “showed up early,” it’s landing.</p>
<p><b>Recognition of your assets.</b> Jenni Romaniuk’s {SRC['romaniuk']} scores things like a color, a mascot or a truck design on two questions: how many category buyers link it to you (fame), and whether they link it to you rather than a competitor (uniqueness). You can run a scrappy version. Show ten customers a photo of your truck with the name blurred and ask who it belongs to. If half say a competitor’s name, your look isn’t pulling its weight.</p>
<p><b>Price resistance.</b> If you keep losing on price to companies that are obviously worse, your brand isn’t telling customers why you cost more. That one is usually fixed with proof and better {L('/blog/website-copy-that-sells/', 'website copy')} before it’s fixed with design.</p>"""),

            ("Brand mistakes we see in Houston small businesses", f"""<ul>
<li><b>Three logos in circulation.</b> The old one on the trucks, a newer one on the website, a third someone made for Instagram. Customers see three companies.</li>
<li><b>A different name in every place.</b> “Smith Plumbing” on the truck, “Smith Plumbing &amp; Drain LLC” on Google, “SPD Services” on Yelp. Pick one and match it everywhere, which also helps your local rankings.</li>
<li><b>Promising what operations can’t deliver.</b> “Same-day service” in July in Houston, with two techs, is a promise you will break, publicly, in reviews.</li>
<li><b>Copying the category leader.</b> If the biggest company in your trade uses red and a cartoon mascot, the fifth company to use red and a cartoon mascot is advertising for the first.</li>
<li><b>Rebranding out of boredom.</b> Owners get tired of their logo years before customers stop recognizing it. Our post on {L('/blog/how-to-rebrand-without-losing-customers/', 'how to rebrand without losing customers')} covers when a change is worth it.</li>
<li><b>Ignoring the AI answer.</b> More people now ask ChatGPT or Google’s AI Mode for a recommendation. Those tools lean on consistent names, reviews and clear descriptions of what you do; see {L('/blog/show-up-in-chatgpt-ai-search-aeo/', 'how to show up in AI search')}.</li>
</ul>
<p>Our {L('/services/creative-branding/', 'creative and branding team')} in The Woodlands works on all six parts of the brand, the logo included, for businesses across Greater Houston. If you’d like a senior strategist to look at where your brand stands and lay out a custom plan, <a href="/contact/">get in touch</a>.</p>"""),
        ],
        "faq": [
            ("What is the difference between a brand and a logo for a small business?",
             "A logo is the mark that labels your business: a symbol, a wordmark or both. A brand is the expectation people hold about your business, built from your logo but also your name, prices, service, reviews and how you communicate. You can design a logo in a few weeks. A brand forms over years from every interaction, and customers have the final say on what it is."),
            ("Do I need a brand strategy before I hire a logo designer in Houston?",
             "You need a short one. Before a designer starts, be able to say who your best customers are, what you promise them, what makes you different from local competitors and how you want to sound. That fits on one page and takes an afternoon. Without it, you'll judge logo concepts on personal taste, which is how businesses end up with a logo that looks nice and says nothing."),
            ("How long does it take to build a brand for a local business in The Woodlands?",
             "Recognition builds faster than most owners expect if you're consistent: in our experience, a home service company with matching trucks, signs, profile and ads often starts hearing 'I see your trucks everywhere' within six to twelve months in a defined area like The Woodlands and Spring. Trust takes longer and comes mostly from reviews, referrals and doing what you promised, job after job."),
            ("Does filing a DBA in Texas protect my business name?",
             "No. An assumed name certificate filed with the Texas Secretary of State or a county clerk tells the public who is behind a trade name, but it gives you no rights to that name. Protection comes from trademark rights, which start with use and are much stronger with federal registration. Search the USPTO database and Texas records before you commit to a name, and consider a trademark attorney."),
            ("How can I measure brand awareness for a small business without a survey?",
             "Track branded searches in Google Search Console, which now has a filter that separates searches for your name from generic ones. Count calls and forms where people ask for you by name or mention your trucks or a referral. Read reviews for repeated phrases. And run a quick test: show a few customers your truck or sign with the name hidden and see whether they recognize it."),
        ],
        "figures": {
            "versus": {
                "type": "compare",
                "title": "A logo vs. a brand",
                "left": {"title": "A logo", "items": ["A mark you design once", "Lives on signs, trucks and screens", "You control it completely", "A project with an end date", "Can be copied by a competitor"]},
                "right": {"title": "A brand", "items": ["An expectation customers hold", "Lives in people’s heads and reviews", "You shape it, customers decide it", "Built every day, never finished", "Very hard for anyone to copy"]},
                "alt": "Comparison of a logo and a brand for small businesses in Houston and The Woodlands",
                "caption": "Owners in Houston often pay for the left column and expect the right one.",
            },
            "parts": {
                "type": "steps",
                "title": "The six parts of a small-business brand",
                "sub": "Each one has to say the same thing as the others",
                "steps": [["Promise", "One sentence customers can count on."], ["Name", "Easy to say, spell and search. Legally clear."], ["Look", "Logo, colors, fonts and photo style."], ["Voice", "How you sound in ads, texts and review replies."], ["Experience", "Response time, arrival, quote, invoice, follow-up."], ["Reputation", "Reviews, referrals and what AI answers say."]],
                "alt": "Six parts of a small business brand for companies in The Woodlands and Houston: promise, name, look, voice, experience, reputation",
                "caption": "The look gets the most attention. The experience does most of the work.",
            },
            "roads": {
                "type": "map",
                "title": "Where a service brand gets seen around The Woodlands",
                "sub": "Recognition is built on the road long before anyone visits the website",
                "highlight": ["The Woodlands", "Spring", "Conroe", "Tomball", "Magnolia", "Kingwood"],
                "note": "Illustrative example of a home service company’s territory. Consistent trucks and signs across it do the quiet recognition work.",
                "alt": "Map of a home service company brand territory around The Woodlands, Spring, Conroe, Tomball, Magnolia and Kingwood in Greater Houston",
                "caption": "In a car-bound market like Houston, the truck is often the first ad a customer sees.",
            },
            "journey": {
                "type": "funnel",
                "title": "How a stranger becomes a referral",
                "stages": [["Sees the truck or sign", "recognition"], ["Finds you on Google", "the 3-second test"], ["Calls or fills a form", "speed and tone"], ["Hires you", "the experience"], ["Reviews and refers", "reputation"]],
                "note": "Each stage either confirms what the last one promised or quietly breaks it.",
                "alt": "Funnel showing how a brand turns strangers into customers and referrals for a small business in Houston and The Woodlands",
                "caption": "Brand is the thread that runs through every stage, not a separate stage.",
            },
            "trust": {
                "type": "stats",
                "title": "What the 2025 brand trust research found",
                "stats": [["15,000", "people surveyed"], ["15", "countries in the survey"], ["80%", "trust the brands they use"]],
                "note": "Source: Edelman Trust Barometer 2025 Special Report: Brand Trust. Global data, not Houston-specific.",
                "alt": "Stats from the 2025 Edelman brand trust report relevant to small businesses in Houston and The Woodlands",
                "caption": f"Figures from {SRC['edelman']}.",
            },
            "branded": {
                "type": "columns",
                "title": "Branded searches as a share of Search Console clicks",
                "sub": "What steady brand-building can look like for a local business",
                "labels": ["Jan", "Mar", "May", "Jul", "Sep", "Nov"],
                "values": [18, 21, 24, 29, 33, 36],
                "highlight": [5],
                "y_label": "% of clicks",
                "note": "Illustrative example. Use Search Console’s branded queries filter to see your own split.",
                "alt": "Column chart of branded search share growing over a year for a small business in The Woodlands and Houston",
                "caption": "Rising branded search is the cheapest brand metric you’ll find, and it’s free.",
            },
            "audit": {
                "type": "checklist",
                "title": "One-hour brand consistency check",
                "sub": "Look at each with a customer’s eyes",
                "items": ["Same business name on Google, website, Yelp and trucks", "One current logo everywhere, old versions retired", "Same phone number on every listing and vehicle", "Colors match across signs, shirts and site", "Reviews mention the promise you make", "Every review gets a reply in your voice", "Quotes and invoices look like the same company", "Staff can say the promise in one sentence"],
                "alt": "Checklist for a brand consistency audit for small businesses in Houston and The Woodlands",
                "caption": "Most Houston small businesses fail two or three of these, and all are fixable this month.",
            },
        },
    },

    # ------------------------------------------------------------------ post 2: logo psychology myths
    {
        "slug": "psychology-of-logos",
        "date": "2025-10-02",
        "modified": "2026-11-28",
        "title": "The Psychology of Logos: 7 Myths and What Actually Works for Houston Businesses",
        "seo_title": "The Psychology of Logos: What Yours Says About You",
        "desc": "Logo psychology without the myths: what research says about shape, detail and recognition, plus a stress test for Houston and The Woodlands signs and screens.",
        "category": "Strategy",
        "icons": ["Google Business Profile", "Instagram", "Google"],
        "art": "b4",
        "hero": "layout",
        "hero_alt": "Illustration of a design layout for a guide to logo psychology for businesses in Houston and The Woodlands",
        "related": ["branding-logo-design-cost-houston", "business-sign-rules-the-woodlands-houston", "how-to-rebrand-without-losing-customers"],
        "sections": [
            (None, f"""<p>Myth: a good logo shows what you do. Search “roofer The Woodlands” and count the little houses with a chevron on top. Then try to remember any one of them.</p>
<p>Logo psychology attracts more confident nonsense than almost any marketing topic. Blue means trust, circles mean community, triangles mean energy, and a logo should tell your whole story. Some of that has a grain of research behind it. Most of it is a designer’s mood board dressed up as science.</p>
<p><b>Short answer:</b> the research says good logos are simple enough to recognize at a glance, distinctive enough not to be confused with competitors, and used the same way for years. Shape and style nudge first impressions a little. Recognition comes mostly from repetition. A logo can’t carry a weak business, but a muddy one makes a good business harder to remember.</p>
<p>Below are seven myths we hear from owners around Houston, what the evidence actually says, and a stress test for the places your logo really lives. For the bigger picture of what a brand is, see {L(BRAND, 'what a brand really is')}. For color specifically, the {L(COLOR, 'brand color guide')}. For prices, the {L(COST, 'logo and branding cost guide')}.</p>"""),

            ("What does logo psychology research actually say?", f"""<p>Less than the blog posts claim, and more useful. Three findings hold up well enough to design around.</p>
<p><b>Natural, harmonious and moderately detailed wins.</b> {SRC['hc']}, published in the Journal of Marketing in 1998, found that logos built for high recognition should be “very natural, very harmonious, and moderately elaborate.” Translation: recognizable forms, balanced shapes, enough detail to be interesting but not so much it turns to noise. They also found false recognition (people thinking they’d seen a logo they hadn’t) was driven by traits that made logos “less distinctive and more easily confused.” Generic logos get mixed up with each other.</p>
<p><b>Shape nudges judgments, a little.</b> In {SRC['jiang']} by Jiang, Gorn, Galli and Chattopadhyay, people shown a shoe ad with a circular logo rated the shoes more comfortable, and an angular logo made them seem more durable. The effect vanished when people’s visual memory was busy with another task. So shape matters at the margin, mostly when people are paying attention, and it won’t rescue a confusing name or a bad review profile.</p>
<p><b>Simple and familiar beats complex and novel.</b> {SRC['gfirst']} that people form an aesthetic first impression of a website in about 17 to 50 milliseconds, and rated highly complex designs and designs that looked unlike others in their category as less attractive. That study was about websites, not logos, but the lesson carries over: busy marks and wildly off-category designs both cost you in that first glance.</p>
<!--fig:research-->"""),

            ("Myth 1: Your logo has to show what you do", f"""<p>Partly true on day one, then mostly false. A wrench tells a stranger you’re a plumber, which helps a little when nobody knows your name. But the Map Pack for any trade in Houston is full of wrenches, teeth, roofs, paws and leaves. Henderson and Cote’s false-recognition finding describes exactly this: logos that look like their whole category get confused with each other.</p>
<p>Your business category is already written next to your name on Google, your truck says “Plumbing” in big letters, and your website headline says what you do. The logo’s job is to be yours. A distinctive wordmark or an unexpected symbol often does that better than a picture of the service.</p>
<p>If you do want a literal symbol, make it unusual. A plumber’s logo built around a specific Houston thing (a pine cone for a Woodlands company, a bayou line for one in the Heights) is literal and still distinctive.</p>"""),

            ("Myth 2: Shapes and fonts have fixed meanings", f"""<p>Circles feel soft, angles feel hard; the Jiang research supports that much. Serif fonts tend to read as established and traditional, rounded sans serifs as friendly. Those are tendencies, learned from what people have seen before, and they’re weak compared with context.</p>
<p>A law firm in Sugar Land with a rounded, friendly wordmark isn’t doomed. It just sends a different first signal, which might be exactly right if the firm’s whole pitch is “we’re not the stuffy downtown firm.” The mistake is treating a chart of “shape meanings” as rules. Pick the signal on purpose, then make everything else (copy, photos, service) agree with it.</p>"""),

            ("Myth 3: More detail looks more professional", f"""<p>It looks more expensive in a PDF presentation. It looks like a smudge everywhere else. Your logo will spend most of its life small: a favicon in a browser tab, a circle next to your Google reviews, an avatar in a Facebook comment, embroidered on a polo.</p>
<p>The specs are unforgiving. {SRC['favicon']} require a square image and recommend something larger than 48 by 48 pixels. Google’s {SRC['gbpphoto']} ask for JPG or PNG files of 10 KB to 5 MB, recommend 720 by 720 pixels and set a 250 by 250 minimum, and your logo gets highlighted on the profile once basic information is filled in. A horizontal wordmark with a tagline underneath fails all of those. You need a square version.</p>
<!--fig:sizes-->
<p>“Moderately elaborate” is the target. Enough detail to be ownable at full size, with a simplified version that holds up at the size of a fingernail.</p>"""),

            ("Myth 4: Does a good logo have to cost a lot?", f"""<p>No, and the opposite myth is just as common: “Nike paid $35 for the Swoosh, so a logo is worth $35.” Per {SRC['nike']}, Carolyn Davidson was a Portland State design student who invoiced Phil Knight $35 in 1971, and his verdict was “Well, I don’t love it, but it will grow on me.”</p>
<p>That second part matters more than the price. The Swoosh became valuable because Nike put it on everything for fifty years with enormous media budgets behind it. The mark was simple and distinctive; repetition did the rest. What you’re really paying a good designer for is thinking (positioning, competitor review, a full set of versions and rules) plus a logo you won’t need to replace. Our {L(COST, 'branding cost guide for Houston')} lays out what each price level usually includes.</p>"""),

            ("Myth 5: Refresh your logo every few years to look current", f"""<p>Owners get bored with their logo long before customers learn it. You see it every day on every invoice. A homeowner in Pearland sees it a few times a year, and it takes years of that to build real recognition.</p>
<p>Jenni Romaniuk’s work on distinctive assets scores a brand cue on fame (do category buyers link it to you) and uniqueness (do they link it only to you). Both build with consistent use, and both reset when you change the asset. Trend-chasing makes it worse: the gradient, the lowercase sans serif, the thin-line icon all date quickly and make you look like every other company that chased them the same year.</p>
<p>Good reasons to change a logo do exist: a merger, a legal conflict, a mark that genuinely fails at small sizes, a business that has outgrown what the old one says. Our post on {L('/blog/how-to-rebrand-without-losing-customers/', 'rebranding without losing customers')} covers how to keep what’s working. Often the fix is a careful redraw, not a new idea.</p>"""),

            ("Myth 6: The logo is the brand", f"""<p>A logo is a label on a jar. What’s in the jar is the experience, prices, reviews and promise. Customers who love you won’t leave over a dated logo, and a beautiful new logo won’t fix a reputation for not calling back.</p>
<p>The logo also never works alone. It sits next to your colors, fonts, photos and words, and customers read the whole set. A friendly rounded mark on a website full of stock photos of people in suits sends mixed signals. If you’re weighing a logo project, read {L(BRAND, 'what a brand really is')} first and make sure the logo is the actual problem.</p>"""),

            ("Myth 7: If it looks good on screen, it works", f"""<p>Most logos are approved on a 27-inch monitor in an air-conditioned office. Then they meet Houston: a vinyl wrap baking on a truck in August, a monument sign in The Woodlands, a black-and-white permit form, a polo shirt with thread that can’t do gradients.</p>
<p>The Woodlands has specific rules worth knowing before you finalize a mark. {SRC['cpds']} say a monument sign’s background should be one neutral color, text and background must contrast, and the logo can take up no more than 20% of the text area (section 6.6.J). Building-mounted sign logos should stay within about 20% of the tenant’s message area (6.6.K), and temporary signs need a single neutral background with colored logos capped at 20% of the sign (6.7.A). A logo that only works on its signature color background, or that loses its meaning without the full-color symbol, will be fighting the sign rules. Our {L('/blog/business-sign-rules-the-woodlands-houston/', 'sign rules guide for The Woodlands and Houston')} covers permits and placement.</p>
<!--fig:signs-->
<p>Run every finalist through the stress test below before anyone signs off.</p>
<!--fig:stress-->"""),

            ("What does my logo say about my business?", f"""<p>Customers can’t tell you why a logo feels cheap or established, but they react to a handful of visible signals. Here’s how we read them when we look at a local business’s mark for the first time.</p>
<div class="bp-tbl"><table>
<thead><tr><th>Signal</th><th>Tends to read as</th><th>Ask yourself</th></tr></thead>
<tbody>
<tr><td>Heavy, bold letters</td><td>Strong, dependable, practical</td><td>Does that suit a roofer better than a day spa?</td></tr>
<tr><td>Light, thin letters</td><td>Refined, premium, delicate</td><td>Will it survive embroidery and a truck panel?</td></tr>
<tr><td>All caps</td><td>Formal, solid, a bit loud</td><td>Do you want to sound like you’re raising your voice?</td></tr>
<tr><td>Lowercase</td><td>Casual, approachable, modern</td><td>Does it suit a business people trust with their health or money?</td></tr>
<tr><td>Hand-drawn or script</td><td>Personal, crafted, local</td><td>Can someone read it at 40 mph on Woodlands Parkway?</td></tr>
<tr><td>Many colors or effects</td><td>Busy, dated, sometimes amateur</td><td>Does it still work in one color?</td></tr>
<tr><td>Stock clip-art symbol</td><td>Generic, possibly cheap</td><td>Could a competitor have bought the same icon?</td></tr>
</tbody></table></div>
<p>None of these is wrong on its own. Problems start when the signal contradicts the business. A whisper-thin script logo on a towing company’s trucks reads like the wrong company showed up. A chunky all-caps mark on a med spa in Hughes Landing reads like a gym. Match the signal to the promise, then check it against the stress test above.</p>"""),

            ("Which type of logo is right for a local business?", f"""<p>Designers group logos into a handful of types. Each one suits some businesses better than others.</p>
<div class="bp-tbl"><table>
<thead><tr><th>Type</th><th>What it is</th><th>Good fit</th><th>Watch out for</th></tr></thead>
<tbody>
<tr><td>Wordmark</td><td>The name in a distinctive typeface</td><td>Short, unusual names; restaurants, boutiques, professional firms</td><td>Long names get tiny on a square avatar</td></tr>
<tr><td>Lettermark</td><td>Initials (think a monogram)</td><td>Long names people already shorten; law and accounting firms</td><td>Initials mean nothing to people who don’t know you yet</td></tr>
<tr><td>Symbol</td><td>An icon on its own</td><td>Businesses that will show it constantly: fleets, apparel, apps</td><td>Takes years and lots of exposure before it stands alone</td></tr>
<tr><td>Combination mark</td><td>Symbol plus name, usable together or apart</td><td>Most local service businesses</td><td>Needs horizontal, stacked and symbol-only versions</td></tr>
<tr><td>Emblem</td><td>Name inside a badge or crest</td><td>Breweries, schools, trades with a heritage feel</td><td>Small text inside the badge disappears at small sizes</td></tr>
</tbody></table></div>
<p>For most home service, medical and retail businesses around Houston, a combination mark is the practical choice. The full version goes on the truck and the website header, and the symbol alone goes in the favicon and the Google Business Profile circle.</p>"""),

            ("How to judge logo concepts without arguing about taste", f"""<p>The worst logo meetings are six people saying “I just like the blue one.” Give everyone the same questions and score each concept before anyone shares an opinion.</p>
<!--fig:judge-->
<p>Score each finalist 1 to 5 on recognition at small size, distinctiveness against local competitors, fit with your promise, one-color performance and legibility at a distance. The scores won’t make the decision for you, but they move the conversation from taste to job.</p>
<!--fig:score-->
<p>Before you fall in love with a winner, check it isn’t someone else’s. Search {SRC['tess']} for similar names and design elements in your category, and do an image search of the mark. A logo that looks like a national franchise’s is a legal problem and a distinctiveness problem at once.</p>
<p>If you’d like help getting from concepts to a mark that works on signs, trucks and screens, our {L('/services/creative-branding/', 'creative and branding team')} in The Woodlands does exactly this for businesses across Greater Houston. Tell us about the business and where the logo needs to live, and a senior strategist will put together a custom plan. <a href="/contact/">Get in touch</a>.</p>"""),
        ],
        "faq": [
            ("Do logo colors and shapes really affect what customers think?",
             "A little, at first glance. Research has found circular logos make products seem more comfortable and angular ones more durable, and that simple, familiar-looking designs make better first impressions. Those effects are small compared with repetition, reviews and the actual experience. Treat shape and style as a first signal you choose on purpose, then make sure your copy, photos and service say the same thing."),
            ("What size should my logo be for Google Business Profile?",
             "Google's Business Profile photo guidelines ask for a JPG or PNG between 10 KB and 5 MB, with 720 by 720 pixels recommended and 250 by 250 as the minimum. That means you need a square version of your logo, usually the symbol alone or a stacked layout. A long horizontal logo with a tagline will be unreadable in the small circle shown next to your reviews."),
            ("Can I use my logo in any color on a sign in The Woodlands?",
             "Not always. The Woodlands Township's commercial standards call for monument sign backgrounds in one neutral color, contrasting text, and a logo no larger than 20% of the text area. Colored logos may be allowed case by case, and temporary signs cap colored logos at 20% of the sign. Have a version of your logo that works in white or black on a neutral background, and get sign approval first."),
            ("Should a small business logo include what we do, like a tooth for a dentist?",
             "It can, but it's rarely the best choice. Your category already appears next to your name on Google and on your signs, and a Map Pack full of teeth or wrenches makes literal logos easy to confuse. A distinctive wordmark or an unexpected symbol is usually more memorable. If you want a literal image, give it a twist that's specific to you or to your part of Houston."),
            ("How often should a Houston business update its logo?",
             "Far less often than owners want to. Recognition builds through years of consistent use, and every change resets some of it. Good reasons to change include a merger, a trademark conflict, a mark that fails at small sizes or a business that has outgrown it. If the logo just feels dated to you, a careful redraw that keeps the core shape and color is usually smarter than a new design."),
        ],
        "figures": {
            "research": {
                "type": "stats",
                "title": "What logo research actually measured",
                "stats": [["195", "logos analyzed by Henderson and Cote"], ["109", "students in the reported shape study"], ["50 ms", "upper end for a first impression"], ["$35", "Nike’s 1971 Swoosh invoice"]],
                "note": "Sources: Journal of Marketing (1998); Association for Psychological Science on Jiang et al.; Google Research (2012); Nike.",
                "alt": "Stats from logo psychology research relevant to businesses in Houston and The Woodlands",
                "caption": "Real studies are narrower than the claims made about them, which is a reason to trust them more.",
            },
            "sizes": {
                "type": "bars",
                "title": "How small your logo has to work",
                "sub": "Published minimums and recommendations, in pixels wide",
                "items": [["Google Search favicon, recommended", 48, "48+ px"], ["Google Business Profile, minimum", 250, "250 px"], ["Google Business Profile, recommended", 720, "720 px"]],
                "highlight": [0],
                "note": "Sources: Google Search Central favicon guidelines; Google Business Profile photo guidelines. All three must be square.",
                "alt": "Bar chart of logo sizes for Google search favicons and Google Business Profile for businesses in Houston and The Woodlands",
                "caption": "If your logo doesn’t read at 48 pixels square, it needs a simplified version.",
            },
            "signs": {
                "type": "map",
                "title": "Sign rules change at The Woodlands line",
                "sub": "Inside the Township, sign design is reviewed against covenant standards",
                "highlight": ["The Woodlands", "Shenandoah", "Spring", "Conroe", "Houston"],
                "note": "In The Woodlands: one neutral monument sign background, contrasting text, logo capped at 20% of the text area. Houston and nearby cities apply their own sign codes.",
                "alt": "Map of The Woodlands and nearby Houston-area cities showing where Township sign standards affect how a logo appears",
                "caption": f"Rules from {SRC['cpds']}, sections 6.6 and 6.7.",
            },
            "stress": {
                "type": "checklist",
                "title": "The Houston logo stress test",
                "sub": "Every finalist should pass all of these",
                "items": ["Readable as a 48-pixel square favicon", "Works in the round Google profile and Facebook avatar", "Works in one color: all white and all black", "Holds up on a neutral sign background in The Woodlands", "Readable on a truck from 50 feet away", "Embroiders cleanly on a polo, no gradients", "Prints on a black-and-white invoice or permit", "Doesn’t resemble a local competitor or a national chain"],
                "alt": "Checklist to stress test a logo for signs, trucks and screens for businesses in Houston and The Woodlands",
                "caption": "Most logo problems show up here, months after approval, when they’re expensive to fix.",
            },
            "judge": {
                "type": "steps",
                "title": "Judging logo concepts without a taste fight",
                "sub": "Run this before anyone says which one they like",
                "steps": [["Restate the promise", "Read the one-sentence brand promise aloud."], ["Shrink them", "View every concept at favicon size on a phone."], ["Line up competitors", "Put each next to the top three local rivals."], ["Kill the color", "Look at each in one color only."], ["Score", "Everyone scores 1 to 5 on each test, privately."], ["Then talk", "Discuss the top scorer, then check trademarks."]],
                "alt": "Six steps for judging logo design concepts for a small business in The Woodlands or Houston",
                "caption": "Scoring first stops the loudest person in the room from picking the logo.",
            },
            "score": {
                "type": "bars",
                "title": "Scoring three logo concepts",
                "sub": "Total of five tests, each scored 1 to 5",
                "items": [["Concept A: detailed emblem", 14, "14 / 25"], ["Concept B: house-and-roof symbol", 16, "16 / 25"], ["Concept C: custom wordmark plus simple symbol", 22, "22 / 25"]],
                "highlight": [2],
                "note": "Illustrative example. The literal house symbol lost points on distinctiveness against local competitors.",
                "alt": "Bar chart scoring three logo concepts for a home service business in Houston and The Woodlands",
                "caption": "The pretty one and the winning one are often different concepts.",
            },
        },
    },

    # ------------------------------------------------------------------ post 3: brand colors
    {
        "slug": "brand-colors-that-build-trust",
        "date": "2025-09-25",
        "modified": "2026-11-28",
        "title": "Choosing Brand Colors That Build Trust: A Step-by-Step Guide for Houston and The Woodlands",
        "seo_title": "Choosing Brand Colors That Build Trust: A Houston Guide",
        "desc": "How to choose brand colors that build trust, step by step: competitor audit, palette, contrast rules, Houston sun, The Woodlands sign standards, spec sheet.",
        "category": "Strategy",
        "icons": ["Google", "Google Business Profile", "Meta"],
        "art": "b5",
        "hero": "shield",
        "hero_alt": "Illustration of a shield for a guide to choosing brand colors that build trust for businesses in Houston and The Woodlands",
        "related": ["website-accessibility-matters", "branding-logo-design-cost-houston", "business-sign-rules-the-woodlands-houston"],
        "sections": [
            (None, f"""<p>4.5 to 1. That’s the contrast ratio your website text needs against its background to meet the accessibility standard most US businesses are measured against, and it rules out more “on brand” color combinations than most owners expect. White text on a bright orange button, for example, usually fails.</p>
<p>That number is a better place to start than a color wheel, because trust has less to do with picking the “trustworthy” color and more to do with being readable, consistent and recognizably yours.</p>
<p><b>Short answer:</b> to choose brand colors that build trust, start by checking which colors your local competitors already own, pick one lead color you can make yours, add one accent and a set of neutrals, test every text pairing for at least 4.5:1 contrast, and then use the same exact colors everywhere for years. Consistency builds trust more than any particular hue.</p>
<p>This is the step-by-step version for Houston and The Woodlands businesses, including what happens to color on a truck in August and what The Woodlands sign standards allow. For the bigger picture, read {L(BRAND, 'what a brand really is')}; for marks, the {L(LOGO, 'logo psychology myth-buster')}; for budgets, the {L(COST, 'branding cost guide')}.</p>"""),

            ("Does color psychology actually work in marketing?", f"""<p>Some of it. The research is real but narrower than the infographics.</p>
<p>{SRC['lm']} in the Journal of the Academy of Marketing Science ran four studies on how hue, saturation and brightness shape brand personality, and its title sums up the best-known result: “exciting red and competent blue.” Color does shift what people assume about a brand they don’t know yet. It works through associations people have learned, which vary by category, culture and context. Blue reads as calm and competent partly because so many banks, hospitals and tech companies already use it.</p>
<p>You’ll also see stats like “color increases brand recognition by 80%.” We’ve looked for the original study behind that one and couldn’t find it, so we don’t use it. Be suspicious of any precise color statistic that comes without a link to the research.</p>
<p>What is well supported: first impressions are fast. {SRC['gfirst']} people judge how a website looks in roughly 17 to 50 milliseconds, and they prefer designs that are simple and look like they belong in their category. Color is a big part of that snap judgment. It tells people “this looks like a legitimate dentist” before they read a word.</p>
<p>So the honest version of color psychology for a local business is modest. Color sets a first expectation, and that expectation is mostly borrowed from your category. After that, consistency and contrast decide whether the color helps you or just decorates you.</p>"""),

            ("What do brand colors mean for Houston businesses?", f"""<p>Here are the usual associations, which local categories lean on them, and the risk each one carries. These are tendencies, not rules.</p>
<div class="bp-tbl"><table>
<thead><tr><th>Color</th><th>Common association</th><th>Who uses it heavily around Houston</th><th>The risk</th></tr></thead>
<tbody>
<tr><td>Blue</td><td>Calm, competent, dependable</td><td>Plumbers, HVAC, banks, clinics, insurance, IT</td><td>The default. Hard to stand out in a Map Pack full of blue.</td></tr>
<tr><td>Red</td><td>Urgency, energy, appetite</td><td>Restaurants, roofers, emergency services, auto</td><td>Can feel aggressive or cheap if overused</td></tr>
<tr><td>Orange</td><td>Friendly, affordable, active</td><td>Home services, fitness, value retail</td><td>White text on bright orange usually fails contrast</td></tr>
<tr><td>Green</td><td>Natural, healthy, growth, money</td><td>Lawn care, pest control, financial advisors, wellness</td><td>Very common in lawn and pest; red-green color blindness affects how it reads</td></tr>
<tr><td>Black, charcoal, deep neutrals</td><td>Premium, serious, modern</td><td>Custom builders, med spas, law firms, restaurants with a higher check</td><td>Can feel cold or heavy on a sunny storefront</td></tr>
<tr><td>Purple</td><td>Creative, premium, a bit unusual</td><td>Salons, boutiques, some dental and senior care</td><td>Less familiar in trade categories, which can be a strength or a stretch</td></tr>
<tr><td>Yellow</td><td>Optimistic, attention-grabbing</td><td>Pool service, movers, signage-heavy retail</td><td>Unreadable as text on white; needs dark text on top</td></tr>
</tbody></table></div>
<p>Notice how much depends on the category. A green that feels fresh for a pool cleaner in Katy feels generic for a lawn company, because six of its competitors are green.</p>"""),

            ("How do you choose brand colors? A six-step process", f"""<p>This is the order we work in. Skipping step one is the most common mistake.</p>
<!--fig:process-->
<h3>Step 1: Audit what your local competitors already own</h3>
<p>Search your main service plus your town (“plumber The Woodlands,” “dentist Cypress,” “roofing Katy”) on your phone. Screenshot the Map Pack, the ads and the first page of results. Write down the main color of each competitor’s logo, trucks and website. Then do the same on Facebook and Nextdoor.</p>
<!--fig:audit-->
<p>In most local trades you’ll find two or three colors doing most of the work. That’s the category look. You want to look like you belong in the category (Google’s research above says that helps) while owning a color nobody else nearby has claimed.</p>
<h3>Step 2: Pick one lead color you can own</h3>
<p>One. Big brands are recognized by a single color more than by a palette. Choose it based on your promise and the gap in step one, not on your favorite color or your spouse’s. If every HVAC company in Conroe is blue and red, a deep teal or a warm orange will be remembered. If you’re a law firm in a sea of navy, a dark green can still look serious and be yours.</p>
<h3>Step 3: Build the rest of the palette</h3>
<p>A simple, durable structure: one lead color, one accent for calls to action and highlights, and two or three neutrals for text and backgrounds. Designers often use a 60-30-10 split as a starting point (60% neutral, 30% lead, 10% accent). It isn’t a law, but it stops the “rainbow website” problem.</p>
<!--fig:split-->
<p>Pick the accent last, and pick it for contrast. Its job is to make the “Call now” and “Book online” buttons impossible to miss.</p>"""),

            ("Step 4: Test contrast before you fall in love", f"""<p>Under {SRC['wcag']}, normal text needs a contrast ratio of at least 4.5:1 against its background, and large text (18 point, or 14 point bold) needs 3:1. Buttons, form borders and icons that people need to see fall under the {SRC['nontext']}, also 3:1. Text that is part of a logo is exempt, but the exemption ends at the logo: your website buttons and headings still count.</p>
<p>Plug your colors into {SRC['webaim']} before anything gets printed. Here’s what some common brand colors score with white text on top, worked out with the same formula the standard uses:</p>
<!--fig:contrast-->
<p>Bright orange, mid blue and bright green, three of the most popular home service colors, all fail with white text at normal size. The usual fix is a darker shade of the same hue for text and buttons, and the bright version for big shapes and backgrounds.</p>
<p>Color blindness is the other test. {SRC['nei']} says about 1 in 12 men have some color vision deficiency, mostly red-green. So never use color alone to carry meaning (the {SRC['usecolor']} covers this): a red “closed” and green “open” on your hours need the words too, and a form error needs more than a red border. Our post on {L('/blog/website-accessibility-matters/', 'why website accessibility matters')} covers the legal and SEO side.</p>
<!--fig:access-->"""),

            ("Step 5: Check your colors in Houston sun, on trucks and on signs", f"""<p>Colors approved on a monitor behave differently on a white truck parked in a Pearland driveway in August. Sun and heat shorten the life of printed vinyl. {SRC['avery']} says expected durability drops 50% for non-vertical surfaces like hoods and roofs, horizontal applications aren’t warranted at all, and durability is reduced further in high heat or humidity. Houston has plenty of both.</p>
<p>In practice that means three things. Ask your wrap shop which film and laminate they recommend for full Texas sun and what the warranty says about color on hoods and roofs. Keep critical brand color and your phone number on vertical panels, where it lasts longest. And expect bright, saturated colors to look different after a few summers; budget for refreshing hood and roof panels before the sides.</p>
<p>Signs bring their own rules. Inside The Woodlands, {SRC['cpds']} call for one neutral background color on monument signs, with contrasting text and a logo no larger than 20% of the text area (6.6.J). New-business banners use a white, gray or black background with no more than two letter colors (6.7.H), and window lettering and suite numbers are white vinyl (6.6.M). If your brand only works as white text on your signature orange, it will feel off on Township signage. Plan a neutral version of the palette from the start. Our {L('/blog/business-sign-rules-the-woodlands-houston/', 'sign rules guide')} covers Houston and unincorporated Harris County too.</p>
<!--fig:township-->"""),

            ("Step 6: Write the color spec sheet", f"""<p>Colors drift when nobody writes them down. The printer matches your business card by eye, the wrap shop picks the closest vinyl in stock, the web developer grabs a hex code from a screenshot. Three years later you have four oranges.</p>
<p>Fix it with one page that every vendor gets:</p>
<div class="bp-tbl"><table>
<thead><tr><th>Format</th><th>Used for</th><th>Example entry (illustrative)</th></tr></thead>
<tbody>
<tr><td>HEX</td><td>Website, email, social graphics</td><td>#0F766E</td></tr>
<tr><td>RGB</td><td>Screens, video, presentation files</td><td>15, 118, 110</td></tr>
<tr><td>CMYK</td><td>Printed cards, door hangers, mailers</td><td>Values from your designer’s print file</td></tr>
<tr><td>Pantone (PMS)</td><td>Spot-color printing, embroidery thread matching, promo items</td><td>The closest Pantone your designer specifies</td></tr>
<tr><td>Vinyl film code</td><td>Truck wraps, window graphics, cut-vinyl signs</td><td>Manufacturer and color code your wrap shop confirms</td></tr>
<tr><td>Usage rules</td><td>Everyone</td><td>Which color for buttons, which for headings, which backgrounds the logo can sit on</td></tr>
</tbody></table></div>
<p>As for trends: Pantone named {SRC['pantone']}, a white, its 2026 Color of the Year, the first white it has ever picked. That tells you something about fashion and very little about what your plumbing company should paint its trucks. Choose colors you’ll still be happy with in ten years.</p>"""),

            ("Which colors build trust on a website?", f"""<p>There’s no magic button color. Every few years someone runs a test where a red button beats a green one, and the internet decides red converts. What actually happened is that the winning button stood out more from that particular page.</p>
<!--fig:trust-->
<p>Trust on a website comes from a palette that looks calm and consistent, text that’s easy to read on a phone in bright light, one accent color reserved for actions, and real photos that match your brand colors because they show your actual trucks and uniforms. Our post on {L('/blog/10-website-mistakes-costing-customers/', 'website mistakes that cost customers')} covers the rest of the page. And if your site needs a full rebuild to get there, our {L('/blog/how-much-does-a-website-cost-the-woodlands/', 'website cost guide')} has the numbers.</p>"""),

            ("Can I change my brand colors without a full rebrand?", f"""<p>Usually, yes, if you change them carefully. Most color problems we see are fixable without touching the logo’s shape or the business name.</p>
<p>The common fixes, from least to most disruptive:</p>
<ul>
<li><b>Darken the text shade.</b> Keep your bright orange for big shapes and add a deeper orange for buttons and text. Customers rarely notice, and the site passes contrast.</li>
<li><b>Cut the extras.</b> If the palette has grown to six colors, retire three. The brand gets more recognizable, not less.</li>
<li><b>Add a neutral version.</b> A white-on-charcoal or black-on-white logo for signs, forms and Township-reviewed monument signs.</li>
<li><b>Shift the lead color slightly.</b> A warmer or deeper version of the same hue keeps recognition while fixing a clash or a fading problem.</li>
</ul>
<p>A true color change, say from red to teal, is closer to a rebrand. It touches trucks, signs, uniforms, the website and every printed piece, and you’ll lose some recognition while people relearn you. Roll it out in a planned order (digital first, vehicles at their next wrap, signs last) and see our post on {L('/blog/how-to-rebrand-without-losing-customers/', 'rebranding without losing customers')}. For what palette work and full identity projects cost, the {L(COST, 'branding cost guide')} has Houston ranges, so we won’t duplicate them here.</p>"""),

            ("Brand color mistakes we see around Houston", f"""<ul>
<li><b>Choosing by personal taste.</b> The owner’s favorite color is a fine tiebreaker and a poor starting point.</li>
<li><b>Matching the category leader.</b> Your trucks get mistaken for theirs, and you pay to remind people of a competitor.</li>
<li><b>Too many colors.</b> Six “brand colors” means none of them is the brand.</li>
<li><b>Bright text colors that fail contrast.</b> Light gray body text and white on bright orange are the two we fix most.</li>
<li><b>No neutral version.</b> The logo falls apart on a Woodlands monument sign or a black-and-white form.</li>
<li><b>No spec sheet.</b> Every vendor guesses, and the brand slowly splits into shades.</li>
</ul>
<p>Our {L('/services/creative-branding/', 'creative and branding team')} in The Woodlands builds palettes that pass contrast, survive Houston summers and work on Township signs. If you want a senior strategist to look at your current colors and goals and put together a custom plan, <a href="/contact/">get in touch</a>.</p>"""),
        ],
        "faq": [
            ("What is the most trustworthy color for a business logo?",
             "Blue is the color most often linked with competence and dependability, which is why banks, clinics and many home service companies use it. That popularity is also its weakness: in a Houston Map Pack full of blue logos, yours may not be remembered. Trust comes more from consistent use, readable contrast and a good reputation than from any single color, so pick one you can own in your local category."),
            ("How many colors should a small business brand palette have?",
             "Usually one lead color, one accent and two or three neutrals for text and backgrounds. That's enough to build a website, trucks, signs and social graphics without everything looking busy. A common starting split is roughly 60% neutral, 30% lead color and 10% accent, with the accent saved for buttons and highlights. More colors make it harder for customers to recognize you."),
            ("What contrast ratio do brand colors need for website accessibility?",
             "Under WCAG 2.2, normal-size text needs at least 4.5:1 contrast against its background, and large text (18 point, or 14 point bold) needs 3:1. Buttons, icons and form borders people need to see need 3:1 as well. Logos themselves are exempt. Check your pairs with a free tool like WebAIM's contrast checker; many bright oranges, greens and mid blues fail with white text."),
            ("Do brand colors fade on truck wraps in Houston heat?",
             "Yes, over time, especially on hoods and roofs. Film manufacturers rate horizontal and angled surfaces for much shorter durability than vertical sides, and high heat and humidity reduce it further. Ask your wrap shop which film and laminate they recommend for Texas sun and what the warranty covers. Keep your phone number and key color on vertical panels, and plan to refresh horizontal panels first."),
            ("Can I use my brand colors on a business sign in The Woodlands?",
             "Partly. The Woodlands Township's commercial standards call for monument signs with one neutral background color, contrasting text and a logo no more than 20% of the text area, with colored logos considered case by case. Temporary signs and new-business banners need neutral backgrounds such as white, gray or black. Plan a neutral version of your palette and get Township approval before ordering signs."),
        ],
        "figures": {
            "process": {
                "type": "steps",
                "title": "Choosing brand colors in six steps",
                "sub": "The order matters: competitors first, favorites last",
                "steps": [["Audit competitors", "Screenshot the local Map Pack, ads and trucks."], ["Pick one lead color", "One you can own in your category nearby."], ["Build the palette", "One accent, two or three neutrals."], ["Test contrast", "4.5:1 for text, 3:1 for buttons and icons."], ["Test the real world", "Trucks, Houston sun, Township sign rules."], ["Write the spec sheet", "HEX, RGB, CMYK, Pantone, vinyl codes, rules."]],
                "alt": "Six steps to choose brand colors for a business in The Woodlands or Houston",
                "caption": "Most palettes go wrong at step one, by never looking at the competition.",
            },
            "audit": {
                "type": "bars",
                "title": "Lead colors in one local Map Pack audit",
                "sub": "Ten plumbing competitors around The Woodlands and Spring",
                "items": [["Blue", 5, "5 of 10"], ["Red", 2, "2 of 10"], ["Black or gray", 2, "2 of 10"], ["Orange", 1, "1 of 10"], ["Teal or green", 0.05, "0 of 10"]],
                "highlight": [4],
                "note": "Illustrative example of the exercise. Run it for your own trade and town; results vary.",
                "alt": "Bar chart of brand colors used by plumbing competitors in The Woodlands and Spring in an illustrative Map Pack audit",
                "caption": "The empty bar is the opportunity: a color nobody nearby has claimed.",
            },
            "split": {
                "type": "columns",
                "title": "A simple 60-30-10 palette split",
                "sub": "Share of a website or truck design each color usually covers",
                "labels": ["Neutrals", "Lead color", "Accent"],
                "values": [60, 30, 10],
                "highlight": [2],
                "y_label": "% of design",
                "note": "A starting rule of thumb, not a standard. Save the accent for calls to action.",
                "alt": "Column chart of a 60-30-10 brand color palette split for a business in Houston and The Woodlands",
                "caption": "The smallest slice, the accent, does the most selling.",
            },
            "contrast": {
                "type": "bars",
                "title": "White text on common brand colors",
                "sub": "Contrast ratio; 4.5:1 passes for normal text",
                "items": [["Navy #1F3A5F", 11.48, "11.5:1"], ["Teal #0F766E", 5.47, "5.5:1"], ["Burnt orange #C2410C", 5.18, "5.2:1"], ["Red #D62828", 5.01, "5.0:1"], ["Mid blue #2F80ED", 3.87, "3.9:1"], ["Green #2E9E44", 3.45, "3.5:1"], ["Bright orange #F26B21", 3.04, "3.0:1"]],
                "highlight": [0, 1, 2, 3],
                "note": "Calculated with the WCAG relative luminance formula. Highlighted bars pass 4.5:1; the rest only pass for large text.",
                "alt": "Bar chart of contrast ratios for white text on common brand colors for websites in Houston and The Woodlands",
                "caption": "Darker shades of the same hue usually fix a failing pair without changing the brand.",
            },
            "access": {
                "type": "checklist",
                "title": "Brand color accessibility check",
                "sub": "Run it on the website and every printed piece",
                "items": ["Body text pairs reach 4.5:1 or better", "Large headings and buttons reach 3:1", "Button borders and icons reach 3:1", "No meaning carried by color alone", "Links underlined or styled, not marked by color alone", "Palette checked in a color blindness simulator", "Text over photos has a solid or darkened backing", "Readable on a phone in bright Houston daylight"],
                "alt": "Checklist for brand color accessibility on websites and print for businesses in Houston and The Woodlands",
                "caption": "Accessible colors are easier for everyone to read, which is most of what trust looks like on a screen.",
            },
            "township": {
                "type": "map",
                "title": "Where neutral sign backgrounds apply",
                "sub": "The Woodlands Township reviews commercial sign colors",
                "highlight": ["The Woodlands", "Shenandoah", "Spring", "Conroe", "Tomball"],
                "note": "Inside The Woodlands: one neutral monument sign background, contrasting text, logo up to 20% of the text area, white vinyl window lettering. Nearby cities use their own codes.",
                "alt": "Map of The Woodlands and nearby Houston-area towns showing where Township sign color standards apply to brand colors",
                "caption": f"Details from {SRC['cpds']}.",
            },
            "trust": {
                "type": "compare",
                "title": "Colors that hurt trust vs. colors that build it",
                "left": {"title": "Hurts trust", "items": ["Six competing brand colors", "Light gray body text", "White text on bright orange", "Different shades on site, truck and sign", "Stock photos that clash with the palette"]},
                "right": {"title": "Builds trust", "items": ["One lead color used everywhere", "Dark, readable body text", "One accent saved for buttons", "A spec sheet every vendor follows", "Real photos of your own trucks and team"]},
                "alt": "Comparison of brand color choices that hurt or build trust for businesses in Houston and The Woodlands",
                "caption": "None of the right column requires a bigger budget, just more discipline.",
            },
        },
    },
]
