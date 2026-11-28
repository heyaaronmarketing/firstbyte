"""Refresh batch (wave 2, module m): three existing thin posts rewritten in depth for Houston and The Woodlands
business owners. Same slugs, different search intents so they don't compete with each other:
  1. ftc-rules-influencer-partnerships  -> rules guide for the BRAND side ("FTC influencer rules for businesses",
     "do I need to disclose free product", "is the paid partnership label enough", "can a business be fined")
  2. measuring-influencer-marketing-roi -> ROI how-to with formulas and a worked example ("how to measure
     influencer marketing ROI", "influencer ROI formula", "how to track influencer sales")
  3. social-proof-reviews-testimonials  -> website placement guide ("how to use reviews and testimonials on your
     website", "where to put testimonials", "can I put Google reviews on my website")
Fake-review law lives in /blog/fake-reviews-rule-local-businesses/ and getting reviews lives in
/blog/complete-guide-google-reviews/; both are linked here, not repeated.

Research:
- FTC, Disclosures 101 for Social Media Influencers: material connection includes personal, family, employment and
  financial ties (free or discounted products count); disclosure must be with the endorsement, not only on a
  profile, at the end, behind "more" or in a pile of hashtags; superimpose on Stories; say it and show it in video;
  repeat in live streams; "ad", "advertisement", "sponsored" work; avoid "sp", "spon", "collab", standalone
  "thanks" or "ambassador"; don't rely on platform tools alone; same language as the endorsement; can't claim to
  have tried a product you haven't or praise one you thought was bad.
- FTC Endorsement Guides FAQ (advertisers should train, monitor and act on noncompliance).
- Federal Register, July 26, 2023 final Endorsement Guides (16 CFR 255): "unavoidable" disclosures online; video
  disclosures in both visual and audible portions; tags can be endorsements; consumer review procurement,
  suppression, boosting and editing covered; disclosures of typical results must change the net impression.
- FTC, Oct 2021 Notice of Penalty Offenses on endorsements sent to 700+ companies.
- FTC press release, Aug 2024 final rule banning fake reviews and testimonials (16 CFR Part 465), including fake
  indicators of social media influence.
- Arnold & Porter (Jan 5, 2026) and Venable (Dec 29, 2025): Dec 22, 2025 warning letters to 10 companies under the
  Consumer Review Rule; civil penalties up to $53,088 per violation.
- Federal Register public inspection 2026-18853 (Sept 15, 2026): FTC keeps 2025 civil penalty amounts for 2026
  because OMB cancelled the 2026 inflation adjustment.
- Morgan Lewis (June 16, 2025): 2025 influencer class actions (Shein $500M+, Alo Yoga $75M+, Revolve $50M+, Beach
  Bunny $25M+), price-premium theory under state consumer protection law, brands and influencers named.
- Morgan Lewis (Oct 12, 2026): Alo Yoga settled and dismissed Nov 2025; Revolve sent to individual arbitration
  Sept 2025; Gymshark sued S.D.N.Y. June 16, 2026; FTC Publishing.com settlement $1.5M (April 2026) over undisclosed
  employee reviews and incentivized testimonials; NAD cases (Dr. Squatch, Reus Research, Tru Niagen audio+visual
  disclosure); BBB National Programs' Institute for Responsible Influence (April 2026); platform tools not a safe
  harbor.
- Instagram help: branded content policies require the paid partnership label to tag the brand.
- TikTok Ads help: Commercial Content Disclosure setting; undisclosed commercial content may be ineligible for For
  You feed; 24-hour response to flags.
- YouTube help: paid product placements, sponsorships and endorsements disclosure.
- Ballard Spahr (May 11, 2026): Instagram affiliate tagging in Reels; label doesn't necessarily satisfy disclosure.
- Texas Bus. & Com. Code 17.46 (DTPA laundry list: sponsorship, approval, affiliation).
- 22 Tex. Admin. Code 164.3 (Texas Medical Board): testimonials need credential disclaimer and compensation
  disclosure; models/actors must be identified.
- Influencer Marketing Hub, Influencer Marketing Benchmark Report 2026 (May 2026, 600+ respondents): promo codes
  45.9%, affiliate links 26.0%, native shop features 25.0% as measurement tools; ROI measurement 8.70% and
  attribution 7.14% of challenges; brand awareness the most selected KPI.
- Google Analytics help, URL builders: utm_source, utm_medium, utm_campaign always; values case sensitive;
  utm_content for creatives; missing params show (not set).
- Search Engine Roundtable (March 11, 2026): Search Console branded queries filter rolling out, top-level properties.
- eMarketer on Meta partnership ads: Meta says 19% lower average CPA and 13% higher CTR than standard formats.
- BrightLocal Local Consumer Review Survey 2026 (Feb 11, 2026; 1,002 US adults): 97% read reviews; 54% visit the
  website after positive reviews; 74% care about last three months, 32% last two weeks, 18% last week; 68% only use
  4+ stars, 31% 4.5+, 10% five-star only; 47% won't use under 20 reviews; 45% use AI tools for recommendations.
- Northwestern Spiegel Research Center, How Online Reviews Influence Sales: five reviews = 270% higher purchase
  likelihood; 190%/380% lower/higher priced; peak at 4.0-4.7 stars; verified badge +15%.
- Google Search Central, review snippet guidelines: self-serving reviews on LocalBusiness/Organization ineligible
  for stars, including third-party widgets; don't aggregate reviews from other sites.
- Google Maps Platform, Places API policies: author attribution, Google Maps logo, link to the review, no caching
  of review content.
Search phrasing read: "ftc influencer rules", "ftc disclosure rules for businesses", "is paid partnership label
enough", "do I have to disclose free products", "how to measure influencer marketing roi", "influencer roi formula",
"how to track influencer sales", "how to use testimonials on website", "where to put reviews on website",
"can I put google reviews on my website", "testimonial page examples".
"""

A = lambda url, name: f'<a href="{url}" target="_blank" rel="noopener">{name}</a>'  # noqa: E731

SRC = {
    # FTC post
    "ftc101": A("https://www.ftc.gov/business-guidance/resources/disclosures-101-social-media-influencers", "the FTC’s Disclosures 101 guide"),
    "ftc101b": A("https://www.ftc.gov/business-guidance/resources/disclosures-101-social-media-influencers", "Disclosures 101"),
    "ftcfaq": A("https://www.ftc.gov/business-guidance/resources/ftcs-endorsement-guides-what-people-are-asking", "the FTC’s Endorsement Guides FAQ"),
    "guides": A("https://www.federalregister.gov/documents/2023/07/26/2023-14795/guides-concerning-the-use-of-endorsements-and-testimonials-in-advertising", "the 2023 revision of the Endorsement Guides"),
    "guides2": A("https://www.federalregister.gov/documents/2023/07/26/2023-14795/guides-concerning-the-use-of-endorsements-and-testimonials-in-advertising", "Endorsement Guides"),
    "nopo": A("https://www.ftc.gov/news-events/news/press-releases/2021/10/ftc-puts-hundreds-businesses-notice-about-fake-reviews-other-misleading-endorsements", "Notices of Penalty Offenses to more than 700 companies"),
    "crr": A("https://www.ftc.gov/news-events/news/press-releases/2024/08/federal-trade-commission-announces-final-rule-banning-fake-reviews-testimonials", "the FTC’s 2024 rule on fake reviews and testimonials"),
    "letters": A("https://www.arnoldporter.com/en/perspectives/blogs/consumer-products-and-retail-navigator/2026/01/ftc-warning-letters-over-consumer-review-rule", "Arnold & Porter’s summary of the letters"),
    "pen26": A("https://public-inspection.federalregister.gov/2026-18853.pdf", "kept its 2025 penalty amounts for 2026"),
    "ml25": A("https://www.morganlewis.com/pubs/2025/06/influencer-marketing-class-actions-on-the-rise-common-themes-and-key-takeaways", "Morgan Lewis"),
    "ml26": A("https://www.morganlewis.com/pubs/2026/10/scrutiny-over-influencer-marketing-and-endorsements-continues-to-heat-up-in-2026", "Morgan Lewis’s October 2026 update"),
    "ml26b": A("https://www.morganlewis.com/pubs/2026/10/scrutiny-over-influencer-marketing-and-endorsements-continues-to-heat-up-in-2026", "the same Morgan Lewis update"),
    "igbc": A("https://help.instagram.com/android-app/1109894795810258", "Instagram’s branded content policies"),
    "ttccd": A("https://ads.tiktok.com/help/article/about-the-commercial-content-disclosure-setting-for-advertisers", "TikTok’s Commercial Content Disclosure setting"),
    "yt": A("https://support.google.com/youtube/answer/154235", "YouTube’s paid promotion disclosure"),
    "houstonia": A("https://www.houstoniamag.com/eat-and-drink/2026/03/houston-food-influencers-social-media", "Houstonia’s March 2026 look at Houston food influencers"),
    "houstonia2": A("https://www.houstoniamag.com/eat-and-drink/2026/03/houston-food-influencers-social-media", "Houstonia"),
    "aff": A("https://www.ballardspahr.com/insights/alerts-and-articles/2026/05/tag-you-are-liable-what-instagrams-new-affiliate-reels-mean-for-retailers", "Ballard Spahr’s note on Instagram’s affiliate Reels"),
    "dtpa": A("https://texas.public.law/statutes/tex._bus._&_com._code_section_17.46", "Texas Deceptive Trade Practices Act"),
    "tmb": A("https://www.law.cornell.edu/regulations/texas/22-Tex-Admin-Code-SS-164-3", "Texas Medical Board advertising rule"),
    # ROI post
    "imh": A("https://influencermarketinghub.com/influencer-marketing-benchmark-report/", "Influencer Marketing Hub’s 2026 benchmark report"),
    "imh2": A("https://influencermarketinghub.com/influencer-marketing-benchmark-report/", "Influencer Marketing Hub’s 2026 survey"),
    "utm": A("https://support.google.com/analytics/answer/10917952", "Google’s UTM guidance for GA4"),
    "brand": A("https://www.seroundtable.com/branded-queries-filter-rolling-out-in-search-console-41064.html", "rolled out a branded queries filter"),
    "pads": A("https://www.emarketer.com/content/meta-expands-partnership-ads-turn-creator-content-performance", "Meta’s own figures, reported by eMarketer"),
    # social proof post
    "bl": A("https://www.brightlocal.com/research/local-consumer-review-survey/", "BrightLocal’s 2026 Local Consumer Review Survey"),
    "bl2": A("https://www.brightlocal.com/research/local-consumer-review-survey/", "BrightLocal’s 2026 survey"),
    "spiegel": A("https://spiegel.medill.northwestern.edu/How-Online-Reviews-Influence-Sales", "Northwestern’s Spiegel Research Center"),
    "snip": A("https://developers.google.com/search/docs/appearance/structured-data/review-snippet", "Google’s review snippet guidelines"),
    "places": A("https://developers.google.com/maps/documentation/places/web-service/policies", "Google’s Places API policies"),
}

FTC = "/blog/ftc-rules-influencer-partnerships/"
ROI = "/blog/measuring-influencer-marketing-roi/"
PROOF = "/blog/social-proof-reviews-testimonials/"
L = lambda href, text: f'<a href="{href}">{text}</a>'  # noqa: E731

POSTS = [
    # ------------------------------------------------------------------ post 1: FTC rules (rules guide)
    {
        "slug": "ftc-rules-influencer-partnerships",
        "date": "2025-11-06",
        "modified": "2026-11-28",
        "title": "FTC Influencer Rules for Businesses: What Houston and The Woodlands Brands Must Know in 2026",
        "seo_title": "FTC Influencer Rules: What Businesses Must Know (2026)",
        "desc": "FTC influencer disclosure rules from the brand’s side: what counts as a material connection, platform labels, contracts and Texas rules for Houston brands.",
        "category": "Paid social",
        "icons": ["Instagram", "TikTok", "YouTube"],
        "art": "b2",
        "hero": "shield",
        "hero_alt": "Illustration of a shield for a guide to FTC influencer disclosure rules for businesses in Houston and The Woodlands",
        "related": ["fake-reviews-rule-local-businesses", "beverage-supplement-marketing-creators-claims", "find-the-right-influencers"],
        "sections": [
            (None, f"""<p>$53,088. That’s the most the FTC can currently seek per violation of its rule on fake reviews and testimonials, and the agency {SRC['pen26']}. Most local businesses will never see a number like that. But plenty of them are one comped dinner and one undisclosed Reel away from the kind of problem that starts with a complaint and ends with a lawyer’s invoice.</p>
<p><b>Short answer:</b> if you give a creator anything of value (money, free product, a free service, a discount, a commission) the post has to say so, clearly, in the post itself, every time. The business is responsible for making that happen, not just the creator. Platform “Paid partnership” labels help but aren’t enough on their own. Put the rules in writing and check every post.</p>
<p>This is the rulebook from the brand’s side of the deal: what counts, what wording works on each platform, what the contract should say, how enforcement actually works in late 2026, and the Texas layer on top. It isn’t legal advice. For regulated products, show it to your attorney.</p>"""),

            ("Who do the FTC influencer rules apply to?", f"""<p>Everyone in the chain. The creator who posts, the business that pays or gifts, and any agency that runs the program. The FTC’s {SRC['guides2']} are written so that an advertiser can be liable for a deceptive endorsement even when the creator wrote every word.</p>
<p>Size doesn’t exempt you. A boutique in Hughes Landing that sends a dress to a 4,000-follower Woodlands mom account is in the same rulebook as a national brand with a 200-creator roster. So is a Spring HVAC company that knocks $300 off a tune-up for a neighbor with a big local TikTok following.</p>
<p>{SRC['ftcfaq']} is blunt about what that means in practice: advertisers should tell creators what’s required, monitor what they post, and act when they get it wrong. “We told them to disclose” is the start of a defense. It isn’t the whole thing.</p>"""),

            ("What counts as a material connection?", f"""<p>A material connection is any relationship the audience wouldn’t expect that might change how they read the post. Money is the obvious one. The less obvious ones are where local businesses trip.</p>
<!--fig:material-->
<p>{SRC['ftc101']} spells out that free or discounted products count, and so do personal, family and employment ties. Your sister-in-law’s glowing post about your med spa needs a disclosure. So does your front-desk manager’s TikTok about your gym, even if nobody asked her to make it. It doesn’t matter whether the creator would have posted anyway or whether they insist the review is unbiased.</p>
<p>Tags count too. The 2023 Guides say plainly that tags in social posts can be endorsements. If you pay a creator and they tag you in a Story without a word about the deal, that tag is the problem.</p>
<p>And the reverse: a customer who paid full price and posts on their own, with no contact from you, has no connection to disclose. Resharing their post is fine. Offering them a discount for posting is a different story.</p>"""),

            ("What does a compliant disclosure look like?", f"""<p>The FTC’s test is “clear and conspicuous,” and the 2023 Guides sharpened it: online disclosures should be <i>unavoidable</i>, and in video the disclosure should be in both what people see and what they hear. A reasonable viewer scrolling at normal speed shouldn’t be able to miss it.</p>
<!--fig:wording-->
<p>Words that work, per {SRC['ftc101b']}: “ad,” “advertisement,” “sponsored,” or a plain sentence like “Thanks to [your business] for the free facial.” On short formats, a partner label like “#WoodlandsSpaPartner” can work. Words to avoid: “sp,” “spon,” “collab,” or a bare “thanks” or “ambassador” with nothing else. Write the disclosure in the same language as the post, which matters for the Spanish-language and Vietnamese-language creators many Houston businesses work with.</p>
<p>Placement is half of it. A disclosure buried after the “more” cut on Instagram, stacked 14th in a pile of hashtags, said once at minute nine of a YouTube video, or tucked into a bio link doesn’t count. On Stories it has to be on the image itself, long enough to read. In a live stream, say it more than once, because people join late.</p>
<p>One more rule people forget: the content has to be honest. The FTC says creators can’t describe experience with a product they haven’t tried, and can’t call something great that they thought was bad. If you send a creator a gift and they hated it, the right outcome is no post, not a paid lie.</p>"""),

            ("Is the “Paid partnership” label enough?", f"""<p>No, and the platforms don’t claim it is. Use the tools, then add a plain-language disclosure on top. {SRC['ml26']} lists “platform disclosure tools are not a safe harbor” among its main takeaways, and the FTC says the same thing in its creator guidance.</p>
<div class="bp-tbl"><table>
<thead><tr><th>Platform</th><th>Built-in tool</th><th>What we’d add on top</th></tr></thead>
<tbody>
<tr><td>Instagram and Facebook</td><td>Paid partnership label, which {SRC['igbc']} require for organic branded content. Partnership ads run creator posts as ads from both handles.</td><td>“Ad” or “Sponsored” in the first line of the caption, before the “more” cut, and on screen in the first seconds of a Reel</td></tr>
<tr><td>TikTok</td><td>{SRC['ttccd']}, which adds a “Paid partnership” or similar label. Undisclosed commercial videos can lose For You feed eligibility.</td><td>A spoken “this is sponsored by…” early in the video, plus on-screen text</td></tr>
<tr><td>YouTube</td><td>{SRC['yt']} setting in YouTube Studio, which shows viewers a label at the start</td><td>Say it at the start of the integration, not only in the description; repeat in long videos</td></tr>
<tr><td>Instagram affiliate tags</td><td>Product tags with commission links in Reels</td><td>Commission disclosure in the post itself; {SRC['aff']} warns the label doesn’t necessarily satisfy the creator’s duty</td></tr>
<tr><td>Podcasts and livestreams</td><td>Usually none</td><td>Spoken disclosure at the start of the read and again in long streams</td></tr>
</tbody></table></div>
<p>There’s a practical reason creators resist the labels: many believe disclosed posts get less reach, and some Houston food creators told {SRC['houstonia']} they skip the paid-partnership label for exactly that reason. That belief is exactly why the burden sits with you. If your contract doesn’t require the label and the words, a fair number of creators will quietly skip both.</p>"""),

            ("Can a business actually be fined for an influencer’s post?", f"""<p>Yes, though the path is more specific than most articles admit. The Endorsement Guides themselves are guidance, not a rule with automatic fines. Money penalties come through three main doors.</p>
<ul>
<li><b>The Consumer Review Rule.</b> {SRC['crr']} carries civil penalties. It covers fake reviews and testimonials, undisclosed insider reviews, review suppression, and buying fake indicators of social media influence such as bot followers or views used for commercial purposes. On December 22, 2025, FTC staff sent warning letters to 10 companies under this rule, per {SRC['letters']}.</li>
<li><b>Notices of Penalty Offenses.</b> In October 2021 the FTC sent {SRC['nopo']} explaining that deceptive endorsement practices are unlawful. A company that has received a notice and keeps doing it can face civil penalties.</li>
<li><b>Orders and settlements.</b> In April 2026 the FTC announced a $1.5 million settlement with Publishing.com over employee-written reviews and incentivized testimonials that weren’t disclosed, according to {SRC['ml26b']}.</li>
</ul>
<!--fig:enforce-->
<p>The bigger near-term risk for most brands is private lawsuits. The FTC Act gives consumers no right to sue, so plaintiffs’ firms use state consumer protection laws with the Guides as the yardstick. In the first half of 2025 alone, class actions were filed against several national retail brands, naming the companies and the individual influencers, per {SRC['ml25']}.</p>
<!--fig:suits-->
<p>Results so far are mixed. Alo Yoga settled and the case was dismissed in November 2025; a court sent the Revolve case to individual arbitration; others are still pending, and a new suit against Gymshark was filed in New York in June 2026. Nobody’s won on the merits yet. Nobody wants to be the test case either. Meanwhile, BBB National Programs’ National Advertising Division keeps ruling on disclosure disputes between competitors, and in one 2026 case it recommended disclosures in both the audio and the visual of influencer videos.</p>"""),

            ("The Texas layer for Houston businesses", f"""<p>Federal rules aren’t the only ones. Texas adds its own, and some industries carry a second rulebook.</p>
<p>The {SRC['dtpa']} lists, among its prohibited practices, causing confusion about the sponsorship or approval of goods or services and representing that they have sponsorship or approval they don’t have. An undisclosed paid post that reads like an independent recommendation fits that description uncomfortably well, and the DTPA lets both consumers and the Texas Attorney General bring claims.</p>
<p>Healthcare is stricter still. Under the {SRC['tmb']}, a physician’s testimonial advertising needs a disclaimer about the credentials of the person giving the testimonial and a disclosure of any compensation, and models or actors must be identified as such. Med spas with a medical director, weight-loss clinics, IV therapy bars and dermatology practices in The Woodlands and Sugar Land should read that rule before handing a creator a free treatment. Patient-privacy rules add another layer; our {L('/blog/hipaa-compliant-marketing-healthcare-houston/', 'HIPAA marketing guide')} covers it.</p>
<p>Alcohol, supplements and energy drinks have their own federal claim and labeling rules. We covered those in our {L('/blog/beverage-supplement-marketing-creators-claims/', 'guide to creator claims for beverage and supplement brands')}, so we won’t repeat them here.</p>"""),

            ("What should an influencer contract say about disclosure?", f"""<p>Most local creator deals happen in DMs. That’s fine for the hello. The deal itself needs to be in writing, even if it’s a one-page agreement and a signed email.</p>
<!--fig:contract-->
<p>Two clauses do most of the work. The first is a review right: you see the post before it goes live, specifically to check the disclosure and any claims. The second is a fix-or-remove right: if a post goes up wrong, the creator corrects or deletes it within 24 hours, and payment depends on it.</p>
<p>Claims matter as much as disclosure. A creator saying your roof coating “cuts AC bills in half” is making your claim, and you need proof for it. Give them a short list of claims they can make, in plain words, and a short list they can’t. Our {L('/blog/find-the-right-influencers/', 'guide to finding and vetting local creators')} has a sample brief.</p>"""),

            ("How to run a compliant creator program, step by step", f"""<p>A process beats good intentions. Here’s the one we’d set up for a single-location business working with three to ten creators a quarter.</p>
<!--fig:workflow-->
<p>Keep a simple log: creator, date posted, link, screenshot of the disclosure, and any fix you requested. Screenshots matter because Stories vanish after 24 hours and captions get edited. If anyone ever asks what you did to monitor, the log is your answer.</p>
<p>Check old posts too. A creator who posted for you in 2024 without a label is still up on the feed today. You can’t always fix the past, but you can ask for an edit and stop boosting anything that isn’t compliant.</p>
<p>Reviews are the adjacent risk. Asking those same creators to leave you a Google review in exchange for a free service runs into the review rules, which we break down in our {L('/blog/fake-reviews-rule-local-businesses/', 'guide to the FTC fake reviews rule')}.</p>"""),

            ("Mistakes we see Houston brands make", f"""<p>Most problems we find aren’t schemes. They’re shortcuts.</p>
<ul>
<li><b>Gifting without a deal.</b> “We just sent product, we didn’t pay them” is the most common misunderstanding. Free product is a material connection.</li>
<li><b>Boosting an undisclosed post.</b> Turning a creator’s organic post into an ad without adding a disclosure puts your ad account and your name on it.</li>
<li><b>Staff advocacy without a label.</b> Employee posts about your business need “I work here” or similar. Encourage it; just add the disclosure.</li>
<li><b>Grand-opening blitzes.</b> Twenty comped creators at a soft opening, zero instructions. We’d hand each one a card with the disclosure wording on it.</li>
<li><b>Bought followers.</b> Buying or selling fake followers or views for commercial use is now explicitly covered by the 2024 rule. Vet creators for it, and never buy them for your own accounts.</li>
</ul>
<p>Disclosure rarely kills results, in our experience. The posts that underperform are the ones that sound like a script. A creator who says “they paid me to try this, here’s my honest take” often lands better than a vague rave. If you want to judge that with numbers rather than vibes, our {L(ROI, 'guide to measuring influencer marketing ROI')} shows how. For the on-site side of proof, see our {L(PROOF, 'guide to using reviews and testimonials on your website')}.</p>
<p>Our {L('/services/paid-social-advertising/', 'paid social team')} in The Woodlands runs creator programs and partnership ads with disclosure built in from the brief. If you’d like a senior strategist to look at your goals and build a custom plan, <a href="/contact/">get in touch</a>.</p>"""),
        ],
        "faq": [
            ("Do I need to disclose if I only gave an influencer a free meal or product?",
             "Yes. The FTC treats free or discounted products and services as a material connection, the same as cash. If a Houston creator eats free at your restaurant or gets a free service at your salon and posts about it, the post needs a clear disclosure such as “Thanks to [your business] for the free dinner” or “ad.” It applies even if they would have posted anyway and even if you didn’t ask for a post."),
            ("Is #ad at the end of a caption enough for the FTC?",
             "Usually not. The FTC wants disclosures that are hard to miss, so a tag at the end of a long caption, hidden behind the “more” cut or mixed into a group of hashtags is risky. Put “ad” or “sponsored” in the first line of the caption, use the platform’s partnership label, and for video say it and show it on screen near the start. Stories need the disclosure on the image itself."),
            ("Can my business be sued in Texas over an influencer’s undisclosed post?",
             "It can. The FTC Act doesn’t let consumers sue, but state consumer protection laws do, and plaintiffs’ firms have used the FTC’s Endorsement Guides as the standard in class actions against national retail brands since 2025. In Texas, the Deceptive Trade Practices Act covers misleading claims about sponsorship or approval. Requiring clear disclosure in your creator contracts and keeping records is the cheapest protection."),
            ("Do employees need to disclose when they post about their own company?",
             "Yes. The FTC lists employment as a material connection. A stylist posting about the salon where she works, or a technician sharing your HVAC company’s promotion, should make the relationship clear, for example “I work here” or “#employee” placed where people will see it. Employee advocacy is a good tactic for local businesses in The Woodlands and Houston; it just needs that one line."),
            ("Does the FTC fine small businesses for influencer disclosure mistakes?",
             "The FTC’s endorsement guidance doesn’t carry automatic fines, and enforcement has focused on larger companies. Penalties can apply under the Consumer Review Rule, after a company receives a Notice of Penalty Offenses, or through settlements, with maximums of $53,088 per violation in 2025 and 2026. For small businesses the more realistic risks are warning letters, private lawsuits, platform penalties and lost trust."),
        ],
        "figures": {
            "enforce": {
                "type": "stats",
                "title": "Enforcement numbers worth knowing",
                "stats": [["$53,088", "max civil penalty per violation, 2025 and 2026"], ["700+", "companies sent endorsement penalty notices, 2021"], ["10", "warning letters under the review rule, Dec. 2025"], ["$1.5M", "Publishing.com settlement, April 2026"]],
                "note": "Sources: FTC; Federal Register; Arnold & Porter; Morgan Lewis.",
                "alt": "Stats on FTC enforcement of endorsement and review rules relevant to influencer programs for businesses in Houston and The Woodlands",
                "caption": "The FTC hasn’t brought many influencer cases lately. The tools to do it are sitting on the shelf.",
            },
            "material": {
                "type": "checklist",
                "title": "Any of these means the post needs a disclosure",
                "sub": "Material connections the FTC recognizes, in local-business terms",
                "items": ["Cash payment or a flat fee", "Free product, meal, treatment or service", "A discount beyond what the public gets", "Affiliate commission or a cut of code sales", "Free event access, travel or a hosted night", "The creator works for you", "The creator is family or a close friend of the owner", "A chance to win a prize for posting"],
                "alt": "Checklist of material connections that require influencer disclosure for businesses in Houston and The Woodlands",
                "caption": "If you’d be uncomfortable with followers finding out about it later, it’s a material connection.",
            },
            "wording": {
                "type": "compare",
                "title": "Disclosures that fail vs. disclosures that work",
                "left": {"title": "Likely to fail", "items": ["#sp or #spon", "#collab or a bare “thanks”", "#ad as the 14th hashtag", "Disclosure only in the bio", "Mentioned once at minute nine", "Label on, nothing in the caption"]},
                "right": {"title": "Likely to work", "items": ["“Ad” in the first caption line", "“Thanks to [brand] for the free facial”", "Text on screen in the first seconds", "Said out loud and shown in video", "Repeated during a live stream", "Platform label plus plain words"]},
                "alt": "Comparison of weak and strong influencer disclosure wording for brands in Houston and The Woodlands",
                "caption": f"Based on {SRC['ftc101b']} and the 2023 Endorsement Guides.",
            },
            "suits": {
                "type": "bars",
                "title": "Damages sought in 2025 influencer disclosure class actions",
                "sub": "Selected suits naming brands and their influencers",
                "items": [["Shein (N.D. Ill.)", 500, "$500M+"], ["Alo Yoga (N.D. Ill.)", 75, "$75M+"], ["Revolve (C.D. Cal.)", 50, "$50M+"], ["Beach Bunny (C.D. Cal.)", 25, "$25M+"]],
                "highlight": [0],
                "note": "Source: Morgan Lewis, June 2025. Alo Yoga later settled; Revolve was sent to individual arbitration.",
                "alt": "Bar chart of damages sought in 2025 influencer disclosure lawsuits, context for brands in Houston and The Woodlands",
                "caption": "Amounts sought aren’t amounts won. The cost of defending one is real either way.",
            },
            "contract": {
                "type": "checklist",
                "title": "Disclosure clauses for a local creator agreement",
                "sub": "A one-page deal should still cover these",
                "items": ["What the creator gets: fee, product or service, and its value", "Required disclosure words and placement for each platform", "Use of the platform partnership label or disclosure setting", "Brand review of each post before it goes live", "Approved and off-limits claims, in plain language", "24-hour fix or removal if a post goes up wrong", "Payment tied to a compliant post", "Permission and term for running the post as an ad"],
                "alt": "Checklist of FTC disclosure clauses for influencer contracts used by businesses in Houston and The Woodlands",
                "caption": "Have your attorney turn this into contract language. The list is what to ask for.",
            },
            "workflow": {
                "type": "steps",
                "title": "A compliant creator program in six steps",
                "sub": "Built for a single-location business working with a handful of creators",
                "steps": [["Brief", "Deliverables, disclosure wording, claims list and posting dates in writing."], ["Agree", "Signed one-page agreement with review and fix-or-remove rights."], ["Review", "Check the draft for the label, the words and any claims."], ["Post", "Creator posts with label and plain disclosure up front."], ["Monitor", "Screenshot it the same day; log link and date."], ["Fix", "Ask for edits within 24 hours; don’t boost anything noncompliant."]],
                "alt": "Six-step workflow for running an FTC compliant influencer program for a business in Houston or The Woodlands",
                "caption": "Step five is the one most businesses skip, and the one the FTC asks about.",
            },
        },
    },

    # ------------------------------------------------------------------ post 2: influencer ROI (ROI how-to)
    {
        "slug": "measuring-influencer-marketing-roi",
        "date": "2025-10-30",
        "modified": "2026-11-28",
        "title": "How to Measure Influencer Marketing ROI: A Tracking Setup for Houston and The Woodlands Businesses",
        "seo_title": "How to Measure Influencer Marketing ROI (Local Guide)",
        "desc": "How to measure influencer marketing ROI for a local business: the formula, UTM links, codes, call tracking, branded search and a worked Houston example.",
        "category": "Paid social",
        "icons": ["Google Analytics", "Instagram", "Search Console"],
        "art": "b4",
        "hero": "growth",
        "hero_alt": "Illustration of a growth chart for measuring influencer marketing ROI for businesses in Houston and The Woodlands",
        "related": ["micro-influencers-vs-big-names", "ugc-vs-influencers-creator-content", "track-form-submissions-phone-calls-ga4-google-ads"],
        "sections": [
            (None, f"""<p>Myth: influencer marketing can’t be measured. It can. What usually can’t be measured is a campaign that was launched before anyone decided what to count.</p>
<p><b>Short answer:</b> influencer ROI is the gross profit from customers the campaign brought in, minus everything the campaign cost, divided by that cost. To get the inputs, give each creator a unique tracked link and code, route calls through a tracked number, ask new customers how they heard about you, and watch branded search and walk-ins against a baseline.</p>
<p>The guide below walks through what to count as cost, how to set up tracking in about an hour, how to catch the customers who never click, a worked example for a business in The Woodlands, and how to read the numbers without fooling yourself. It’s built for local businesses spending a few hundred to a few thousand dollars a month on creators. If you’re still choosing creators, start with our {L('/blog/micro-influencers-vs-big-names/', 'micro vs. big-name influencer guide')}, which covers pricing.</p>"""),

            ("What is the formula for influencer marketing ROI?", f"""<p>Use profit, not revenue. A $2,000 campaign that drives $4,000 in sales looks like a 100% return until you remember the cost of the product or the labor.</p>
<p><b>Influencer ROI = (attributed gross profit − total campaign cost) ÷ total campaign cost</b></p>
<p>For businesses with repeat customers (salons, gyms, med spas, pest control, restaurants), use first-year gross profit per customer instead of the first ticket. A $60 first visit at a lash studio in Spring is a terrible return. A client who comes back every three weeks for a year is a very different number.</p>
<p>Two companion numbers are often more useful week to week:</p>
<ul>
<li><b>Cost per acquired customer:</b> total cost ÷ new customers attributed. Compare it to what a customer costs you from Google Ads or Meta.</li>
<li><b>Payback period:</b> how many months of a customer’s gross profit it takes to cover what you spent to get them.</li>
</ul>
<p>If those are new to you, our post on {L('/blog/understanding-cost-per-lead/', 'cost per lead')} explains the basics, and our {L('/blog/measure-marketing-success-metrics/', 'marketing metrics guide')} covers lifetime value.</p>"""),

            ("What counts as the cost of an influencer campaign?", f"""<p>Owners undercount cost almost every time, which makes the ROI look better than it is. Add up all of it:</p>
<ul>
<li>Creator fees, including any bonus or commission paid on sales.</li>
<li>Product or service given away, at your cost. A comped $180 facial costs you the esthetician’s time plus product.</li>
<li>The discount itself. If the code gives 20% off, that discount comes out of every sale it tracks.</li>
<li>Paid usage rights and the ad spend behind any partnership ads.</li>
<li>Staff time: outreach, briefs, reviewing posts, hosting a creator visit. Even at a modest $25 an hour, eight hours a month is $200.</li>
<li>Shipping, event costs, the dinner for the creator’s plus-one.</li>
</ul>
<p>A campaign that “only cost $500” is often closer to $1,100 once it’s all in. That’s not a reason to skip it. It’s a reason to count it honestly so you can compare it to other channels.</p>"""),

            ("Pick the scoreboard before the campaign starts", f"""<p>Different goals need different numbers. Agree on one primary metric per campaign before anyone posts, so nobody goes looking for a flattering stat afterward.</p>
<div class="bp-tbl"><table>
<thead><tr><th>Goal</th><th>Primary metric</th><th>Where it comes from</th><th>Typical timeframe</th></tr></thead>
<tbody>
<tr><td>Sales or bookings</td><td>New customers and gross profit from codes and links</td><td>POS or booking system, GA4, Shopify</td><td>Post date to 30 days after</td></tr>
<tr><td>Leads (quotes, consults)</td><td>Qualified leads and booked appointments</td><td>Forms, call tracking, CRM</td><td>Post date to 45 days after</td></tr>
<tr><td>Local awareness</td><td>Views from your trade area, branded search lift</td><td>Creator insight screenshots, Search Console, Business Profile</td><td>Four weeks before vs. four weeks after</td></tr>
<tr><td>Ad creative</td><td>Cost per result of the creator content run as ads</td><td>Meta Ads Manager, TikTok Ads Manager</td><td>Two to four weeks of spend</td></tr>
<tr><td>Grand opening or event</td><td>Redemptions, RSVPs, first-week traffic</td><td>Door count, code redemptions, ticketing</td><td>The event window</td></tr>
</tbody></table></div>
<p>{SRC['imh']} found brand awareness was the most-selected KPI among its 600-plus respondents, with conversions and revenue picked less often. For a national brand, that’s defensible. For a single-location business in Katy, awareness that never turns into customers is a donation, and we’d push for a money metric on every campaign.</p>"""),

            ("How do you track influencer sales and leads?", f"""<p>You need a tracking method for every path a customer might take: click, code, call, or walk in. One method on its own will undercount.</p>
<!--fig:setup-->
<p><b>UTM links.</b> Give each creator their own link. Per {SRC['utm']}, always set utm_source, utm_medium and utm_campaign, and keep values lowercase because GA4 treats “Instagram” and “instagram” as different sources. A pattern that works: utm_source=instagram, utm_medium=influencer, utm_campaign=fall-facials-2026, utm_content=creator-handle. Use the link in bio, Story link stickers, and any swipe-up. In GA4, look under Reports, Acquisition, Traffic acquisition, then add “Session manual ad content” as a secondary dimension to split results by creator.</p>
<p><b>Unique codes.</b> One code per creator (“KATYKAYLA15”), set up in your POS, booking system or Shopify. Codes catch people who saw the post and typed your name into Maps later, which links never will. Keep the discount modest so you can tell real buyers from coupon hunters.</p>
<p><b>Call tracking.</b> For service businesses, a dedicated tracked number on the creator’s landing page or in their caption. Phones still close most local jobs; our {L('/blog/call-tracking-which-ads-make-phone-ring/', 'call tracking guide')} shows setup.</p>
<p><b>A landing page per campaign.</b> A short page on your site with the creator’s offer, not your homepage. It makes conversions in GA4 easy to isolate. Our {L('/blog/track-form-submissions-phone-calls-ga4-google-ads/', 'GA4 form and call tracking post')} covers marking forms as key events.</p>
<p><b>“How did you hear about us?”</b> On every form and at the front desk, with creator names as options during a campaign. It’s imperfect and still catches people the other methods miss.</p>
<!--fig:tools-->"""),

            ("Measuring the customers who never click", f"""<p>Plenty of influencer value never touches a link. Someone in Sugar Land watches a creator’s video on Tuesday, searches your business name on Saturday, and walks in. Your UTM report shows nothing. Three signals help you see it.</p>
<p><b>Branded search.</b> In March 2026 Google {SRC['brand']} in Search Console for eligible top-level properties. Compare branded clicks and impressions for the four weeks before a campaign with the four weeks after. Your Google Business Profile performance report (calls, direction requests, website clicks) is the local version of the same signal.</p>
<p><b>A geographic holdout.</b> If you serve several parts of Houston, run creators in some areas and not others, then compare new-customer counts by ZIP code. It’s a rough version of the lift studies big brands pay for, and it costs nothing but discipline.</p>
<!--fig:holdout-->
<p><b>Baseline and timing.</b> Pull the same week from last year and the four weeks before launch. If you ran a creator push the same week as the Houston rodeo or a Thanksgiving rush, the lift belongs partly to the calendar. Our {L('/blog/houston-marketing-calendar-2027/', 'Houston marketing calendar')} helps you avoid stacking campaigns on top of events that move the needle on their own.</p>
<p>Don’t claim all of the lift. If branded searches rose 30% and you can’t explain it any other way, call some share of it influencer-driven, write down the assumption, and use the same assumption every month.</p>"""),

            ("What is creator content worth as advertising?", f"""<p>Good creator video often earns more as an ad than as an organic post. When creators grant you usage rights, you can run their posts through Meta partnership ads or TikTok Spark Ads, and track those like any other ad: cost per lead, cost per booking, return on ad spend.</p>
<p>According to {SRC['pads']}, partnership ads average 19% lower cost per acquisition and 13% higher click-through rates than standard formats. Those are Meta’s averages across advertisers, not a promise for your account. They’re a reason to test, and the test is easy to read because Ads Manager reports each ad separately.</p>
<!--fig:pads-->
<p>There’s also replacement value: what you would have paid for that content otherwise. If three creator videos replace a $1,500 shoot you’d have booked anyway, that saving is real. Count it in its own line, at what you’d really have spent, and don’t let it swallow the sales number. Our {L('/blog/ugc-vs-influencers-creator-content/', 'UGC vs. influencer comparison')} goes deeper on content rights and pricing.</p>
<p>What we’d leave out: “earned media value.” It assigns a dollar figure to likes and impressions using formulas that vary by vendor, and it tends to produce big numbers nobody can spend. If a report leads with EMV and buries customers, ask for the customers.</p>"""),

            ("A worked example: a med spa in The Woodlands", f"""<p>Picture a med spa off Woodlands Parkway running a one-month push with four local micro-creators. Every number below is illustrative, chosen to show the math, not a benchmark. For a sense of real fees, {SRC['houstonia2']} reported Houston food micro-influencers charging roughly $100 to $600 per post in 2026.</p>
<div class="bp-tbl"><table>
<thead><tr><th>Line</th><th>Amount</th><th>Notes</th></tr></thead>
<tbody>
<tr><td>Creator fees</td><td>$1,600</td><td>Four creators at $400 each, inside the local micro range</td></tr>
<tr><td>Comped treatments (at cost)</td><td>$480</td><td>Four facials, staff time plus product</td></tr>
<tr><td>Partnership ad spend</td><td>$900</td><td>Two best videos run as ads for three weeks</td></tr>
<tr><td>Staff time</td><td>$300</td><td>Outreach, briefs, reviews, hosting</td></tr>
<tr><td><b>Total cost</b></td><td><b>$3,280</b></td><td></td></tr>
<tr><td>New clients attributed</td><td>22</td><td>Codes 13, tracked links 5, “how did you hear” 4</td></tr>
<tr><td>First-year gross profit per client</td><td>$420</td><td>From the spa’s own repeat-visit history</td></tr>
<tr><td><b>Attributed gross profit</b></td><td><b>$9,240</b></td><td>22 × $420</td></tr>
<tr><td><b>ROI</b></td><td><b>182%</b></td><td>($9,240 − $3,280) ÷ $3,280</td></tr>
<tr><td>Cost per new client</td><td>$149</td><td>$3,280 ÷ 22</td></tr>
</tbody></table></div>
<!--fig:funnel-->
<p>Notice what’s missing: branded search lift and the value of the videos as future ads. Both are real. Leaving them out keeps the number conservative, and conservative numbers survive a skeptical business partner.</p>
<p>Also notice the first-ticket math. On first-visit profit alone, say $90 a client, the campaign returned $1,980 against $3,280 spent. That’s a loss. Whether you call it a win depends entirely on knowing your repeat rate, which is why we ask for it before we ever run creators.</p>"""),

            ("How long should you wait before judging influencer ROI?", f"""<p>Longer than a weekend, shorter than a quarter. Most code redemptions and tracked clicks for local campaigns land in the first two weeks after a post. Calls and booked consults for higher-ticket services (remodeling, cosmetic procedures, private school tours) can trail by a month or more. We review at day 7 for problems, day 30 for a first read, and day 60 for the decision.</p>
<!--fig:report-->
<p>Score creators against each other, not against a perfect world. After two or three campaigns you’ll have a clear ranking by cost per customer. Rebook the top third, replace the bottom third, and keep testing in the middle. That ranking is worth more than any single month’s ROI.</p>"""),

            ("Mistakes that make influencer ROI look better or worse than it is", f"""<p>A few errors we see constantly in Houston-area campaign reports:</p>
<ul>
<li><b>Counting revenue as return.</b> Gross profit only, or the number is fiction.</li>
<li><b>One code for everyone.</b> “WOODLANDS20” shared by five creators tells you the campaign worked and nothing about who did the work.</li>
<li><b>Codes leaking to coupon sites.</b> A code that shows up on a deal site will rack up redemptions from people who never saw the creator. Cap uses or rotate codes.</li>
<li><b>Ignoring existing customers.</b> If half the code users were already clients, they’re a discount cost, not new revenue. Check against your customer list.</li>
<li><b>Paying for inflated audiences.</b> Bot followers make reach numbers meaningless, and buying or selling them for commercial use is covered by {SRC['crr']}. Check engagement against follower count before you book.</li>
<li><b>Judging on followers or likes.</b> A post with 40,000 views from out of state is worth less to a Cypress dental office than 3,000 views from inside its trade area. Ask creators for audience location screenshots before and after.</li>
<li><b>Skipping disclosure to “protect reach.”</b> It saves nothing and creates legal risk; {SRC['ftc101']} is clear that free product alone triggers the duty. Our {L(FTC, 'guide to FTC influencer rules')} covers what’s required.</li>
</ul>
<p>Measurement is a common sticking point industry-wide; in {SRC['imh2']}, ROI measurement and attribution together made up close to 16% of the challenges respondents named. A local business has an advantage there: a smaller, closer customer base you can actually ask. Once those customers arrive, their reviews become your next asset; our {L(PROOF, 'guide to reviews and testimonials on your website')} shows where to put them.</p>
<p>Our {L('/services/paid-social-advertising/', 'paid social team')} in The Woodlands sets up creator tracking, partnership ads and reporting for businesses across Greater Houston. If you’d like a senior strategist to build a custom plan around your goals, <a href="/contact/">get in touch</a>.</p>"""),
        ],
        "faq": [
            ("What is a good ROI for influencer marketing for a small business?",
             "There’s no universal number, because margins differ so much between a restaurant and a remodeler. A practical test: your cost per new customer from creators should be at or below what Google Ads or Meta ads cost you for the same kind of customer, measured on gross profit. If influencer customers also come back more often, a slightly higher acquisition cost can still be the better deal."),
            ("How do I track influencer sales if customers don’t use the link?",
             "Use several methods at once. Give each creator a unique discount code that works in your store or booking system, add a “how did you hear about us” question to forms and at the front desk, and track calls with a dedicated number. Then compare branded Google searches and Business Profile calls before and after the campaign. Together these catch most customers who saw the post but never clicked."),
            ("Should influencer discount codes be different for each creator?",
             "Yes. A unique code per creator is the only way to see who actually drove sales. Keep the names easy to remember and type, like the creator’s first name plus your discount amount. Set an expiration date and, if your system allows, a cap on uses so the code doesn’t spread to coupon sites. Shared codes make every creator look the same, which makes rebooking decisions guesswork."),
            ("How long after an influencer post should I measure results in Houston?",
             "Take a first look after seven days to catch broken links or codes, a real read at 30 days, and make rebooking decisions around 60 days. Restaurants, salons and retail usually see most redemptions in the first two weeks. Higher-ticket services in Houston and The Woodlands, like remodeling, cosmetic treatments or private school enrollment, can take a month or longer to turn views into booked appointments."),
            ("Is earned media value a good way to measure influencer marketing?",
             "We don’t recommend it as a primary metric. Earned media value puts a dollar figure on likes, views and comments using formulas that vary by vendor, so the numbers are hard to compare and can’t be deposited. It can be a loose secondary signal for awareness campaigns. For a local business, new customers, cost per customer and gross profit tell you much more about whether to spend again."),
        ],
        "figures": {
            "setup": {
                "type": "steps",
                "title": "Influencer tracking setup in about an hour",
                "sub": "One set per creator, before anything posts",
                "steps": [["UTM link", "source, medium, campaign and creator in content, all lowercase."], ["Unique code", "Creator name plus offer, with an end date and a use cap."], ["Landing page", "A short page for the offer, marked as a key event in GA4."], ["Tracked number", "A dedicated call tracking number in the caption or page."], ["Intake question", "“How did you hear about us?” with creator names listed."], ["Baseline", "Record branded search and Business Profile calls for the prior four weeks."]],
                "alt": "Six-step influencer marketing tracking setup for measuring ROI for businesses in Houston and The Woodlands",
                "caption": "Skip any one of these and that path to purchase goes dark in your report.",
            },
            "tools": {
                "type": "bars",
                "title": "How brands track influencer results",
                "sub": "Share of respondents using each method (multi-select)",
                "items": [["Promo or discount codes", 45.9, "45.9%"], ["Affiliate links", 26.0, "26.0%"], ["Native shop features", 25.0, "25.0%"]],
                "highlight": [0],
                "note": "Source: Influencer Marketing Hub, Influencer Marketing Benchmark Report 2026.",
                "alt": "Bar chart of influencer marketing tracking methods used by brands, context for businesses in Houston and The Woodlands",
                "caption": "Codes lead because they catch offline and in-app buyers. For local businesses, add calls and intake questions.",
            },
            "holdout": {
                "type": "map",
                "title": "A do-it-yourself geographic holdout test",
                "sub": "Creators target the highlighted areas; the rest of the trade area is the comparison",
                "highlight": ["The Woodlands", "Spring", "Shenandoah", "Conroe"],
                "note": "Illustrative example. Compare new customers by ZIP code for four weeks before and after.",
                "alt": "Map of a geographic holdout test for measuring influencer marketing lift in The Woodlands, Spring and Conroe versus other Houston areas",
                "caption": "Pick creators whose audiences sit mostly in the test area, and keep other marketing steady everywhere during the test.",
            },
            "pads": {
                "type": "stats",
                "title": "Creator content run as ads",
                "stats": [["19%", "lower average CPA for Meta partnership ads"], ["13%", "higher average click-through rate"], ["1", "report per ad, so creators compare cleanly"]],
                "note": "Source: Meta figures reported by eMarketer. Averages across advertisers; your results will vary.",
                "alt": "Stats on Meta partnership ads performance for creator content used by businesses in Houston and The Woodlands",
                "caption": "Paid amplification gives influencer content the cleanest ROI read you’ll get.",
            },
            "funnel": {
                "type": "funnel",
                "title": "Where the 22 new clients came from",
                "stages": [["Local views of creator posts and ads", "48,000"], ["Profile visits and link clicks", "1,900"], ["Bookings started", "61"], ["New clients attributed", "22"]],
                "note": "Illustrative example for a med spa in The Woodlands. Not a benchmark.",
                "alt": "Funnel of an illustrative influencer campaign for a med spa in The Woodlands, from local views to new clients",
                "caption": "The steep drop from clicks to bookings is normal. Fix the booking page before blaming the creator.",
            },
            "report": {
                "type": "checklist",
                "title": "A one-page monthly influencer report",
                "sub": "What we’d want to see for each creator",
                "items": ["Total cost, including product, discount and staff time", "Local views from audience screenshots", "Tracked clicks and landing page conversions", "Code redemptions, new vs. existing customers", "Tracked calls and booked appointments", "Branded search and Business Profile change vs. baseline", "Cost per new customer and gross profit", "Rebook, replace or retest decision"],
                "alt": "Checklist for a monthly influencer marketing ROI report for businesses in Houston and The Woodlands",
                "caption": "If the report doesn’t end in a decision, it’s a scrapbook.",
            },
        },
    },

    # ------------------------------------------------------------------ post 3: reviews and testimonials on your website (placement guide)
    {
        "slug": "social-proof-reviews-testimonials",
        "date": "2026-04-16",
        "modified": "2026-11-28",
        "title": "How to Use Reviews and Testimonials on Your Website: A Placement Guide for Houston and The Woodlands Businesses",
        "seo_title": "Using Reviews & Testimonials on Your Website: A Guide",
        "desc": "Where to put reviews and testimonials on your website, which formats persuade, how to embed Google reviews, and the rules for Houston and The Woodlands.",
        "category": "Websites",
        "icons": ["Google Business Profile", "Google", "Yelp"],
        "art": "b5",
        "hero": "stars",
        "hero_alt": "Illustration of review stars for a guide to using reviews and testimonials on websites for businesses in Houston and The Woodlands",
        "related": ["complete-guide-google-reviews", "fake-reviews-rule-local-businesses", "what-makes-a-homepage-convert"],
        "sections": [
            (None, f"""<p>54% of consumers visit a business’s website after reading positive reviews, according to {SRC['bl']}. That’s up from 32% in 2019. So the person reading your Google reviews in a parking lot in Pearland is about to land on your site, and the question is whether your site keeps the case going or drops it.</p>
<p><b>Short answer:</b> put short, specific testimonials next to every call to action, not on a separate reviews page. Match proof to the page: service reviews on service pages, local reviews on location pages. Use real names, photos and details, keep it recent, link back to the source, and never fake, edit or cherry-pick in misleading ways.</p>
<p>This guide is about the website side: where proof goes, which formats work, how to collect testimonials worth using, how to show Google reviews without breaking Google’s rules, and what the FTC and Texas require. If you need more reviews first, our {L('/blog/complete-guide-google-reviews/', 'complete guide to Google reviews')} covers getting them.</p>"""),

            ("Why reviews on your website matter more in 2026", f"""<p>Reviews used to do their work on Google and Yelp. Now they follow people to your site, and increasingly to AI tools. Some numbers from BrightLocal’s 2026 survey of 1,002 U.S. consumers:</p>
<!--fig:bl-->
<p>Two findings matter for your website in particular. First, 66% said they do more research after reading a positive review, while only 34% are ready to buy right then. Your site is where that research happens. Second, 45% now use AI tools like ChatGPT for local recommendations, up from 6% a year earlier. Those tools read your site. Specific, attributed testimonials give them something to quote; our {L('/blog/show-up-in-chatgpt-ai-search-aeo/', 'AI search guide')} explains how that works.</p>
<p>The older research still holds. {SRC['spiegel']} found a product with five reviews had a 270% higher purchase likelihood than one with none, with the biggest jump coming from the first few. It also found purchase likelihood peaked between 4.0 and 4.7 stars and fell as ratings approached a perfect 5.0. A wall of nothing but five-star raves looks curated, because it usually is.</p>"""),

            ("Where should you put testimonials on your website?", f"""<p>Next to decisions. The dedicated “Testimonials” page is the least-visited page on most small business sites we review. Proof works at the moment someone hesitates: beside the quote button, under the price, above the form.</p>
<div class="bp-tbl"><table>
<thead><tr><th>Page</th><th>What proof to show</th><th>Where on the page</th></tr></thead>
<tbody>
<tr><td>Homepage</td><td>Star rating and review count, two or three short quotes, recognizable client logos if B2B</td><td>Directly under the main headline and again near the final call to action</td></tr>
<tr><td>Service pages</td><td>Reviews that mention that specific service (“water heater,” “Botox,” “roof replacement”)</td><td>Right after the description, before the pricing or quote button</td></tr>
<tr><td>Location pages</td><td>Reviews from customers in that town or neighborhood</td><td>Near the address, map and service-area details</td></tr>
<tr><td>Pricing or quote page</td><td>Reviews that address value, honesty, “no surprise charges”</td><td>Beside the price or estimate request</td></tr>
<tr><td>Contact and booking forms</td><td>One short quote about responsiveness or ease</td><td>Immediately beside or above the submit button</td></tr>
<tr><td>Ad landing pages</td><td>Proof that matches the ad’s promise</td><td>Above the fold on mobile, within the first scroll</td></tr>
<tr><td>Thank-you page</td><td>A link asking happy customers to leave a review</td><td>After the confirmation message</td></tr>
</tbody></table></div>
<p>Match the proof to the doubt. People on a pricing page worry about cost, so a review about scheduling doesn’t help them. A quote that says “the estimate was exactly what we paid” does. We cover page structure in our {L('/blog/what-makes-a-homepage-convert/', 'homepage conversion guide')} and {L('/blog/landing-pages-101/', 'landing page basics')}.</p>"""),

            ("Local proof on location pages", f"""<p>Location pages are where Houston businesses have an easy edge that most don’t use. A roofer serving Katy, Cypress and Sugar Land should show reviews from Katy customers on the Katy page, mentioning Katy streets or subdivisions if the reviewer did. It reads as real, it gives the page unique content, and it answers the quiet question every buyer has: do they actually work around here?</p>
<!--fig:map-->
<p>Tag testimonials by town when you collect them, so building these pages takes minutes instead of an afternoon. If you only have reviews from two areas, don’t fake the others; use photos and project details from jobs there instead. Our {L('/blog/power-of-local-landing-pages/', 'local landing pages guide')} covers the rest of what goes on those pages.</p>"""),

            ("Which kinds of social proof work best?", f"""<p>Not all proof is equal, and the right mix depends on what you sell.</p>
<ul>
<li><b>Short review quotes</b> with a first name, last initial, town and date. The workhorse for every local business.</li>
<li><b>Video testimonials,</b> 30 to 60 seconds on a phone. Best for high-ticket or high-anxiety purchases: remodels, cosmetic procedures, senior living, private schools.</li>
<li><b>Case studies</b> with the problem, what you did, and a measured result. Best for B2B and larger projects.</li>
<li><b>Before-and-after photos.</b> Essential for remodeling, landscaping, pressure washing, dental and aesthetics, with consent and honest lighting.</li>
<li><b>Numbers:</b> years in business, jobs completed, star rating and count. Only if they’re true and current.</li>
<li><b>Logos and badges:</b> client logos for B2B, licenses (TDLR, TSBPE), manufacturer certifications, press mentions.</li>
</ul>
<!--fig:quality-->
<p>Specificity is what separates proof from decoration. “Great service!” could be about anyone. “Our AC died on a 102-degree Saturday in August and they had a tech at our house in Tomball by 2 p.m.” could only be about one kind of company, and it sells the next emergency call.</p>"""),

            ("How do you get testimonials worth using?", f"""<p>Asking “Can you write us a testimonial?” gets you three bland sentences. Asking better questions gets you a story. After a job goes well, ask for ten minutes on the phone or a short form with these prompts:</p>
<!--fig:interview-->
<p>Then write up their answers in their own words, trimmed for length, and send it back for approval. Changing meaning is off-limits; cutting filler is fine. Get written permission to use their name, photo, town and quote on your website and in ads. A simple consent line in an email reply works for most businesses; healthcare practices need more, covered in our {L('/blog/hipaa-compliant-marketing-healthcare-houston/', 'HIPAA marketing guide')}.</p>
<p>Keep this separate from your Google review requests. A review lives on Google and builds your Maps ranking; a testimonial lives on your site and can be longer and more detailed. The same happy customer can give you both. Don’t offer anything in exchange for either without disclosing it; see our {L('/blog/fake-reviews-rule-local-businesses/', 'FTC fake reviews rule guide')} for where the lines are.</p>"""),

            ("Can you put Google reviews on your website?", f"""<p>Yes, and you should. There are three ways to do it, with different rules.</p>
<p><b>Quoting reviews as testimonials.</b> Copy the text, attribute it (“Maria G., Spring, via Google”), and link to your Google profile so visitors can check. Ask the reviewer before using their full name or photo. It’s the simplest method and loads fast.</p>
<p><b>A review widget.</b> Third-party tools pull reviews from Google, Facebook and Yelp into a feed on your site. Many use Google’s Places API, and {SRC['places']} require showing each reviewer’s name or avatar, Google Maps attribution, a way to reach the review on Google, and a note on how reviews are sorted. They also bar storing review content, so a widget that scrapes and stores everything is cutting corners. Ask any vendor how they comply.</p>
<p><b>Review schema.</b> This is where owners get disappointed. Under {SRC['snip']}, “self-serving” reviews on a LocalBusiness or Organization page, meaning reviews of your business shown on your own site, aren’t eligible for star ratings in Google search results. That includes reviews pulled in through Google or Facebook widgets. The guidelines also say not to aggregate ratings from other websites into your markup. So any vendor promising “gold stars in Google for your business” is selling something Google won’t show.</p>
<!--fig:embed-->
<p>A note on speed: some widgets load heavy scripts that slow your page on phones, which costs you more than the reviews earn. Test the page before and after with our {L('/blog/how-fast-should-your-website-load/', 'site speed guide')} and lazy-load the widget below the first screen if needed.</p>"""),

            ("What are the rules for testimonials on a business website?", f"""<p>A testimonial on your site is advertising, so the FTC rules apply. The main ones, in plain terms:</p>
<ul>
<li><b>No fakes, no AI-written reviews, no reviews from people who weren’t customers.</b> The FTC’s 2024 Consumer Review Rule bans fake testimonials outright.</li>
<li><b>Disclose connections.</b> A testimonial from an employee, relative or someone you paid or gave a discount needs that connection stated next to it.</li>
<li><b>Don’t misrepresent the picture.</b> Choosing your best reviews to feature is normal. Claiming “what all our customers say” over a hand-picked set, or hiding negatives while implying you show everything, is a problem. The rule specifically targets suppressing reviews based on rating while presenting the rest as the full set.</li>
<li><b>Results claims need context.</b> If a testimonial says “I lost 40 pounds,” the 2023 {SRC['guides']} say you either need evidence that’s typical or a disclosure that actually changes the impression; a tiny “results not typical” no longer cuts it.</li>
<li><b>Texas healthcare.</b> Physician testimonial ads need a credentials disclaimer and a compensation disclosure, and models must be labeled as models, under the {SRC['tmb']}.</li>
</ul>
<!--fig:rules-->
<p>Edit for length, never for meaning. If you trim a review, don’t turn “good food, slow service” into “good food.”</p>"""),

            ("How many testimonials do you need, and how fresh should they be?", f"""<p>Fewer than you think on any one page, and newer than you think. Three to five short, relevant quotes per page outperform a scrolling wall of 40 in our experience. People read the first two and skim the rest.</p>
<!--fig:recency-->
<p>Recency matters more each year. In {SRC['bl2']}, 74% of consumers cared about reviews from the last three months and 32% looked for the last two weeks. Show dates on testimonials and refresh featured quotes at least quarterly. A homepage still quoting a 2021 review tells visitors nothing has happened since 2021.</p>
<p>Ratings matter too: 68% of consumers said they’d only use a business with four stars or more, and 47% wouldn’t use one with fewer than 20 reviews. If you’re below either line, put your effort into getting reviews before polishing how you display them.</p>"""),

            ("Mistakes we see on Houston business websites", f"""<p>Most sites we audit in Greater Houston have plenty of good reviews on Google and almost none of them working on the website. The usual patterns:</p>
<ul>
<li><b>A carousel that auto-rotates.</b> Nobody waits for slide four. Show two or three quotes statically instead.</li>
<li><b>Proof only at the bottom of the page.</b> On a phone, the footer is four thumb-swipes away from where the decision happens.</li>
<li><b>Generic stock photos beside real quotes.</b> It makes the real quotes look fake. Use the customer’s photo, a photo of the job, or no photo.</li>
<li><b>Reviews about the wrong service.</b> A glowing plumbing review on the drain-cleaning page is fine. The same review on your generator page isn’t helping anyone.</li>
<li><b>Outdated numbers.</b> “Over 200 five-star reviews” when the profile now shows 640 undersells you, and a stale count is the kind of detail visitors notice.</li>
<li><b>Hiding the source.</b> Unattributed quotes with no link read as invented. A “via Google” and a link costs nothing and adds a lot.</li>
</ul>
<p>If reviews have been vanishing from your profile, fix that first; our post on {L('/blog/why-are-my-google-reviews-disappearing/', 'why Google reviews disappear')} walks through the causes.</p>"""),

            ("A 30-day plan to put proof to work on your site", f"""<p>A realistic month for a small business with a working website:</p>
<ul>
<li><b>Week 1:</b> Export your best 30 Google, Facebook and Yelp reviews. Tag each by service and town. Ask permission from the ten you most want to use with full names or photos.</li>
<li><b>Week 2:</b> Add a rating summary and two quotes under the homepage headline. Put one service-specific quote beside every quote button and form.</li>
<li><b>Week 3:</b> Add local reviews to each location page. Interview two customers for longer testimonials or 45-second phone videos.</li>
<li><b>Week 4:</b> Add the review request link to your thank-you page. Compare form submissions and calls against the prior month.</li>
</ul>
<p>Track it properly. If form conversion rate on a service page goes from 3% to 4%, that’s a third more leads from the same traffic. Our {L('/blog/track-form-submissions-phone-calls-ga4-google-ads/', 'GA4 form and call tracking guide')} shows how to measure it.</p>
<p>Creator content can do double duty here: a local influencer’s honest video review, with the disclosure intact, works as on-site proof too. Our {L(FTC, 'FTC influencer rules guide')} covers the disclosure, and our {L(ROI, 'influencer ROI guide')} covers measuring what it brings in.</p>
<p>Our {L('/services/web-design-seo-pr/', 'web design team')} in The Woodlands builds sites for Houston businesses with proof placed where people decide. If you’d like a senior strategist to look at your site and goals and lay out a custom plan, <a href="/contact/">get in touch</a>.</p>"""),
        ],
        "faq": [
            ("Is it legal to put Google reviews on my business website?",
             "Yes. You can quote Google reviews as testimonials with attribution and a link to your Google profile, or use a widget that follows Google’s display rules. Ask permission before using a reviewer’s full name or photo prominently, never change a review’s meaning when trimming it, and don’t present a hand-picked selection as all of your reviews. Businesses in Houston and The Woodlands follow the same federal FTC rules as everyone else."),
            ("Why don’t my website’s review stars show up in Google search results?",
             "Google doesn’t show star ratings for “self-serving” reviews, meaning reviews of your own business displayed on your own site with LocalBusiness or Organization markup. That includes reviews pulled in from Google or Facebook widgets. Your stars appear on your Google Business Profile and in Maps instead. Review schema can still help for products or for reviews of other businesses, but local service businesses shouldn’t expect stars on their own pages."),
            ("Should I have a separate testimonials page on my website?",
             "It’s fine to have one as an archive, and some visitors do look for it, but don’t rely on it. Most people never click to a testimonials page. Put short, relevant quotes on your homepage, service pages, location pages and next to every form or quote button, then link to the full page for anyone who wants more. Proof placed where decisions happen does most of the work."),
            ("Can I use a customer testimonial in my ads in Houston?",
             "Yes, with permission and honest use. Get written consent from the customer to use their words, name and photo in ads, not just on your site. Disclose any connection, such as a discount or free service in exchange. Health claims and results claims need care: Texas physicians, med spas and clinics have extra state rules on testimonials, and results that aren’t typical need a meaningful disclosure."),
            ("How many reviews should a small business show on its homepage?",
             "Usually a star rating with your total review count plus two to five short quotes. More than that turns into a wall people skim past. Choose quotes that mention specific services, outcomes and local places, show the date, and rotate them at least every quarter so the homepage stays current. If you have hundreds of reviews, link to your Google profile for the full picture."),
        ],
        "figures": {
            "bl": {
                "type": "stats",
                "title": "What local consumers do with reviews",
                "stats": [["97%", "read reviews for local businesses"], ["54%", "visit the website after positive reviews"], ["66%", "keep researching after a positive review"], ["45%", "use AI tools for local recommendations"]],
                "note": "Source: BrightLocal Local Consumer Review Survey 2026, 1,002 US adults.",
                "alt": "Stats from BrightLocal 2026 on how consumers use reviews and websites, relevant to businesses in Houston and The Woodlands",
                "caption": "The review sends them to your site. The site has to finish the job.",
            },
            "map": {
                "type": "map",
                "title": "Match reviews to the location page",
                "sub": "Example: a home service company with a page for each area it serves",
                "highlight": ["The Woodlands", "Spring", "Katy", "Cypress", "Sugar Land", "Pearland"],
                "note": "Illustrative example. Tag reviews by town when you collect them.",
                "alt": "Map of Houston area location pages with matching local customer reviews for The Woodlands, Spring, Katy, Cypress, Sugar Land and Pearland",
                "caption": "A Katy review on the Katy page answers “do they work around here?” before anyone asks.",
            },
            "quality": {
                "type": "compare",
                "title": "Testimonials that blend in vs. ones that sell",
                "left": {"title": "Blends in", "items": ["“Great service, highly recommend!”", "Anonymous or initials only", "No date", "Could describe any company", "Stock photo of a smiling person"]},
                "right": {"title": "Sells", "items": ["Names the service and the problem", "First name, last initial, town", "Dated within the last few months", "Mentions a detail only you’d earn", "Real photo of the customer or job"]},
                "alt": "Comparison of weak and strong website testimonials for local businesses in Houston and The Woodlands",
                "caption": "Specific beats glowing. One concrete detail does more than five adjectives.",
            },
            "interview": {
                "type": "steps",
                "title": "Five questions that produce a real testimonial",
                "sub": "Ask by phone or a short form after a job goes well",
                "steps": [["The problem", "What was going on before you called us?"], ["The hesitation", "What almost stopped you from hiring us?"], ["The moment", "What part of working with us stood out?"], ["The result", "What’s different now? Any numbers?"], ["The advice", "What would you tell a neighbor considering us?"]],
                "alt": "Five interview questions for collecting customer testimonials for a business website in Houston or The Woodlands",
                "caption": "The hesitation answer is gold: it speaks directly to the next visitor’s doubt.",
            },
            "embed": {
                "type": "compare",
                "title": "Ways to show Google reviews on your site",
                "left": {"title": "What to avoid", "items": ["Screenshots with no link back", "Widgets that copy and store reviews", "Schema promising stars for your own business", "Heavy scripts at the top of mobile pages"]},
                "right": {"title": "What works", "items": ["Quoted reviews with name, town and link", "Widgets that follow Google’s attribution rules", "Rating summary linking to your profile", "Widgets lazy-loaded below the first screen"]},
                "alt": "Comparison of good and bad ways to embed Google reviews on a business website in Houston and The Woodlands",
                "caption": f"Based on {SRC['places']} and {SRC['snip']}.",
            },
            "rules": {
                "type": "checklist",
                "title": "Before a testimonial goes on your site",
                "sub": "A quick compliance check",
                "items": ["A real customer wrote or said it", "You have permission for name, photo and quote", "Edits shorten it without changing meaning", "Any discount, gift or relationship is disclosed beside it", "Results claims are typical or clearly qualified", "Healthcare: credentials and compensation disclosed per Texas rules", "Models or actors are labeled as such", "Source and date are shown"],
                "alt": "Compliance checklist for using customer testimonials on business websites in Houston and The Woodlands",
                "caption": "Ten seconds per testimonial. Much cheaper than a takedown request or worse.",
            },
            "recency": {
                "type": "columns",
                "title": "How recent reviews need to be",
                "sub": "Share of consumers who look for reviews from each window",
                "labels": ["Last week", "Last 2 weeks", "Last 3 months"],
                "values": [18, 32, 74],
                "highlight": [2],
                "y_label": "% of consumers",
                "note": "Source: BrightLocal Local Consumer Review Survey 2026.",
                "alt": "Column chart of how recent consumers want reviews to be, for businesses in Houston and The Woodlands updating website testimonials",
                "caption": "Rotate featured testimonials quarterly and show the date on each one.",
            },
        },
    },
]
