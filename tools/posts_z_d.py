"""Batch 26 (module z_d): three posts on turning customers into marketing: a customer case study template with
interview questions and a worked (invented) example, brand storytelling for small businesses, and customer
feedback surveys.

Research, case study post: FTC Consumer Reviews and Testimonials Rule Q&A (16 CFR Part 465, effective Oct. 21, 2024;
bans fake or false testimonials that misrepresent the testimonialist's experience, conditioned incentives, review
suppression by threats; civil penalties for knowing violations); eCFR Part 465; FTC Endorsement Guides FAQ ("What
People Are Asking", revised 2023: endorsement must reflect honest opinion; atypical results need generally expected
results made clear; disclose a benefit customers were led to expect); Federal Register notice of the 2023 revised
Guides (16 CFR Part 255). HIPAA authorization covered by linking our existing post instead of restating it.

Research, brand storytelling post: storybrand.com (Donald Miller, founder of StoryBrand); NPR/WUNC June 23, 2026
interview with Kenn Adams (invented the eight-sentence Story Spine in the late 1980s; taught at Pixar by Rebecca
Stockley); Google Business Profile help (description 750 characters max) and guidelines (no links of any type, no
focus on promotions, prices or sales); Google Ads help on responsive search ads (headlines 30 characters, descriptions
90, up to 15 headlines and 4 descriptions); FTC Advertising FAQs for small business (claims must be truthful).

Research, surveys post: Bain's Net Promoter System page (question wording, 0-10 scale, promoters 9-10, passives 7-8,
detractors 0-6, score = % promoters minus % detractors); HBR, Reichheld, "The One Number You Need to Grow" (2003);
Qualtrics on CSAT (1-5 scale, share of 4s and 5s); HBR, Dixon/Freeman/Toman, "Stop Trying to Delight Your Customers"
(2010, customer effort); Google Maps user contributed content policy ("Discourage or prohibit negative reviews, or
selectively solicit positive reviews" not allowed; no incentives for reviews); Google Business Profile help on review
links/QR codes (Read reviews > Get more reviews; QR from a computer browser only) and on review policy (incentives
strictly prohibited); FTC endorsement FAQ on selective solicitation (misleading if it substantially skews
favorability); FTC rule Q&A (no specific gating ban in Part 465, but may violate the FTC Act). Tool pricing pages as
of late December 2026: Google Forms (personal use free), Microsoft Forms support (Microsoft account sign-in; NPS,
Likert, Rating question types), Tally (free: unlimited forms and submissions under fair use; Pro $24/mo), Jotform
(Starter: 5 forms, 100 submissions/month; Bronze $34/mo yearly), Typeform (free: 10 responses/month), SurveyMonkey
(Basic shows a limited number of responses; limit shown at sign-up, so we don't state a number).
Left out: response-rate benchmarks and B2B "buyers trust case studies" stats we couldn't trace to a primary source.
"""

A = lambda url, name: f'<a href="{url}" target="_blank" rel="noopener">{name}</a>'  # noqa: E731

SRC = {
    # case study post
    "ftc465qa": A("https://www.ftc.gov/business-guidance/resources/consumer-reviews-testimonials-rule-questions-answers", "the FTC’s Q&A on its reviews and testimonials rule"),
    "ecfr465": A("https://www.ecfr.gov/current/title-16/chapter-I/subchapter-D/part-465", "16 CFR Part 465"),
    "ftcfaq": A("https://www.ftc.gov/business-guidance/resources/ftcs-endorsement-guides-what-people-are-asking", "the FTC’s Endorsement Guides FAQ"),
    "guides2023": A("https://www.federalregister.gov/documents/2023/07/26/2023-14795/guides-concerning-the-use-of-endorsements-and-testimonials-in-advertising", "the 2023 revised Endorsement Guides"),
    # brand story post
    "storybrand": A("https://storybrand.com/", "StoryBrand"),
    "spine": A("https://www.wunc.org/2026-06-23/meet-the-creator-of-the-story-spine-an-8-sentence-tool-to-create-and-analyze-stories", "NPR’s interview with Kenn Adams"),
    "gbpdesc": A("https://support.google.com/business/answer/3039617?hl=en", "Google’s Business Profile help"),
    "gbpguide": A("https://support.google.com/business/answer/3038177?hl=en", "Google’s guidelines for representing your business"),
    "rsa": A("https://support.google.com/google-ads/answer/7684791?hl=en", "Google Ads help"),
    "ftcads": A("https://www.ftc.gov/business-guidance/resources/advertising-faqs-guide-small-business", "the FTC’s advertising FAQ for small businesses"),
    # survey post
    "bain": A("https://nps.bain.com/about/measuring-your-net-promoter-score/", "Bain’s Net Promoter System page"),
    "hbrnps": A("https://hbr.org/2003/12/the-one-number-you-need-to-grow", "Harvard Business Review in 2003"),
    "csat": A("https://www.qualtrics.com/articles/customer-experience/what-is-csat/", "Qualtrics"),
    "hbrces": A("https://hbr.org/2010/07/stop-trying-to-delight-your-customers", "a 2010 Harvard Business Review article"),
    "mapspolicy": A("https://support.google.com/contributionpolicy/answer/7400114?hl=en", "Google’s Maps content policy"),
    "gbplink": A("https://support.google.com/business/answer/16816815?hl=en", "Google’s help page on review links"),
    "gbpreview": A("https://support.google.com/business/answer/3474122?hl=en", "Google’s review policy for businesses"),
    "gforms": A("https://www.google.com/forms/about/", "Google Forms"),
    "msforms": A("https://support.microsoft.com/office/4ffb64cc-7d5d-402f-b82e-b1d49418fd9d", "Microsoft’s Forms help page"),
    "tally": A("https://tally.so/pricing", "Tally’s pricing page"),
    "jotform": A("https://www.jotform.com/pricing/", "Jotform’s pricing page"),
    "typeform": A("https://www.typeform.com/pricing/", "Typeform’s pricing page"),
    "smonkey": A("https://www.surveymonkey.com/pricing/", "SurveyMonkey’s pricing page"),
}

L = lambda href, text: f'<a href="{href}">{text}</a>'  # noqa: E731

POSTS = [
    # ------------------------------------------------------------------ post 1: case study
    {
        "slug": "how-to-write-a-customer-case-study",
        "title": "How to Write a Customer Case Study That Wins New Clients",
        "seo_title": "How to Write a Customer Case Study That Wins Clients",
        "desc": "A customer case study template, 24 interview questions, a worked example for a Houston B2B firm, and the FTC rules on testimonials you need to follow.",
        "category": "Strategy",
        "icons": ["LinkedIn", "Google", "Google Business Profile"],
        "art": "b2",
        "hero": "layout",
        "hero_alt": "Illustration of a page layout for writing a customer case study for Houston and The Woodlands businesses",
        "related": ["how-to-get-video-testimonials", "social-proof-reviews-testimonials", "b2b-marketing-houston-energy-industrial"],
        "sections": [
            (None, f"""<p>Most case studies lose the sale in the first paragraph, because the first paragraph is about the vendor. “Founded in 2009, Acme Services is a leading provider of…” The buyer you’re trying to win doesn’t care yet. They want to know if somebody like them, with a problem like theirs, came out better.</p>
<p><b>The short answer:</b> to write a customer case study that wins clients, pick a customer who looks like the buyers you want, get their written permission, interview them for 30 to 45 minutes about the before, the decision and the after, and write it in five parts: the customer, the problem, why they chose you, what you did, and the results in their own words.</p>
<p>That’s the whole method. The rest of this page is the detail: a template you can copy, the interview questions we’d use, the federal rules on testimonials, and a fully worked example for an invented Houston B2B company so you can see the finished thing.</p>
<!--fig:process-->"""),

            ("What should a customer case study include?", f"""<p>Five sections and a headline. Keep the whole thing between 600 and 1,200 words for a web page. Longer than that and the people who most need to read it (a facilities director in Katy reading on a phone between meetings, say) won’t finish.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Section</th><th>What goes in it</th><th>Length</th><th>Common mistake</th></tr></thead>
<tbody>
<tr><td>Headline</td><td>Who the customer is plus the result, in plain words</td><td>One line</td><td>Your company name first</td></tr>
<tr><td>Snapshot box</td><td>Industry, location, size, services used, timeframe, 2-3 headline numbers</td><td>6-8 short lines</td><td>Leaving out the location and size, which is how readers decide “that’s me”</td></tr>
<tr><td>The problem</td><td>What was going wrong, what it cost, what they’d tried</td><td>2-4 paragraphs</td><td>Making the old vendor a villain</td></tr>
<tr><td>Why they chose you</td><td>Who else they looked at and what tipped it</td><td>1-2 paragraphs</td><td>Skipping it. This is the part buyers use to justify you to their boss</td></tr>
<tr><td>What you did</td><td>The work, in order, with one or two specific details</td><td>3-5 paragraphs</td><td>A list of every service you offer</td></tr>
<tr><td>Results</td><td>Numbers they approved, plus a quote about how it feels now</td><td>2-3 paragraphs</td><td>Numbers without a timeframe or a starting point</td></tr>
<tr><td>Next step</td><td>One line on how a reader in the same spot can reach you</td><td>One line</td><td>Three different calls to action</td></tr>
</tbody></table></div>
<p>The snapshot box earns its space. Most readers skim it, decide whether the customer resembles them, and only then read the story. If you serve both a 12-person dental office in Tomball and a 400-employee plant on the Ship Channel, say which one this is, up top.</p>
<p>And write the headline as a result. “How a Conroe property manager cut tenant complaints in half” beats “Case study: Meridian Properties,” both for the reader and for Google, which treats the headline as the page’s title unless you tell it otherwise.</p>"""),

            ("Which customer should you pick for a case study?", f"""<p>Not your biggest client. Not your happiest one either, necessarily. Pick the customer who most resembles the next ten customers you want.</p>
<!--fig:pick-->
<p>Geography matters more than most owners expect. A buyer in Sugar Land reads a case study about a company in Sugar Land differently from one about a company in Ohio. If your growth plan is the Grand Parkway corridor out toward Cypress and Katy, a story set there does double duty: it proves the work and it proves you show up in that part of town.</p>
<!--fig:map-->
<p>Two kinds of customers make weak case studies. The one who loves you but can’t say why (“They’re just great people”) gives you nothing to quote. And the one whose results came mostly from something else, such as a new sales hire or a hot market, will tell that story in the interview. Better to know that before you publish.</p>"""),

            ("How do you ask a client to be in a case study?", f"""<p>Ask soon after a win, in writing, and make it easy to say no. The right moment is when they’ve just told you something good on their own: a thank-you email, a renewal, a referral. Ask within the week.</p>
<p>Here’s a request we’d send, which you can adjust:</p>
<blockquote><p>Hi [first name], thanks again for the note about [specific result]. Would you be open to us writing a short case study about the project? It would be a 30-minute call with me, you’d see and approve every word before anything goes live, and you can pull your name or any numbers you’re not comfortable sharing. If now isn’t a good time, no problem at all.</p></blockquote>
<p>Three things in that note do the work. It names the time (30 minutes), it promises approval, and it gives them a partial option, so a customer who can’t share revenue numbers can still say yes to the story.</p>
<p>Then get permission on paper. An email reply that says “yes” to a written description is the minimum. For anything larger (logos, photos of their people or site, video, paid ads), use a one-page release. It should cover:</p>
<ul>
<li>What you can use: company name, logo, the person’s name and title, quotes, photos, specific numbers.</li>
<li>Where: website, sales decks, social media, email, paid ads, print.</li>
<li>Approval: they see the final draft, and nothing changes after approval without another look.</li>
<li>Anything you gave them in return (more on that below).</li>
<li>How long, and how they can ask you to take it down later.</li>
</ul>
<p>Big companies often have a communications or legal team that has to sign off on any use of their name. Ask early whether that applies; it can add weeks. And if the customer is a medical practice or the story involves patients, stop and read our post on {L('/blog/hipaa-compliant-marketing-healthcare-houston/', 'HIPAA-compliant marketing')} first, because patient details need a different kind of authorization entirely. A lawyer should look at your release template once; after that you can reuse it.</p>"""),

            ("The interview: 24 questions that get usable quotes", f"""<p>Do it on a call or in person, record it with permission, and have someone take notes so you can listen. Send the questions in advance so nobody feels ambushed. You won’t use all 24. Pick about 12 and follow the interesting answers.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Stage</th><th>Questions</th></tr></thead>
<tbody>
<tr><td>Who they are</td><td>1. In a sentence, what does your company do, and for whom?<br>2. What’s your role, and what are you on the hook for?<br>3. How big is the team, and where are you located?</td></tr>
<tr><td>The before</td><td>4. What was going wrong before we started?<br>5. How did that show up day to day? Who felt it first?<br>6. What did it cost you, in money, time or customers?<br>7. What had you already tried?<br>8. What made you decide it couldn’t wait any longer?</td></tr>
<tr><td>The decision</td><td>9. Who else did you look at?<br>10. What almost stopped you from hiring us?<br>11. What made you pick us in the end?<br>12. Who else had to sign off, and what did they want to know?</td></tr>
<tr><td>The work</td><td>13. What was the first few weeks like?<br>14. Was there a moment you knew it was working?<br>15. Anything that went wrong, and how was it handled?<br>16. What would you tell us to do differently?</td></tr>
<tr><td>The after</td><td>17. What’s different now, specifically?<br>18. Which numbers changed, and over what time period?<br>19. What do you no longer have to think about?<br>20. What does your boss or your team say about it?</td></tr>
<tr><td>Advice</td><td>21. What would you tell someone in your position who’s on the fence?<br>22. Who should not hire us?<br>23. If you described us to a peer in one sentence, what would you say?<br>24. Anything I should have asked?</td></tr>
</tbody></table></div>
<p>The best quotes usually come from questions 8, 10, 15 and 22. A customer explaining what almost stopped them is answering your next prospect’s objection for you. And “who should not hire us” sounds risky, but an honest answer (“if you want the cheapest bid, this isn’t it”) makes everything else in the case study more believable.</p>
<p>Ask for numbers gently and write down exactly what they said, including the timeframe. “Complaints dropped a lot” isn’t a result. “We went from about 30 tickets a month to about 12 by month six” is, if they’ll stand behind it.</p>"""),

            ("FTC rules for case studies and customer testimonials", f"""<p>A case study is an endorsement in federal terms, so the Federal Trade Commission’s rules apply even to a small B2B company in The Woodlands that never runs a consumer ad. The practical version:</p>
<p><b>Quotes must be real and reflect real experience.</b> The FTC’s rule on consumer reviews and testimonials, {SRC['ecfr465']}, took effect Oct. 21, 2024, and bars writing or buying fake or false testimonials, including ones that misrepresent the experience of the person quoted, per {SRC['ftc465qa']}. Courts can impose civil penalties for knowing violations. So no composite customers, no “quotes” you wrote and attributed to someone who never said them, and no stretching a modest result into a big one.</p>
<p><b>An endorsement has to be the honest opinion of the person giving it,</b> per {SRC['ftcfaq']}. You can tidy up a quote for grammar and length. You can’t change what it means, and the customer should approve the final wording.</p>
<p><b>Exceptional results need context.</b> If your star customer’s numbers aren’t what most clients get, the FAQ says the ad has to make clear what the generally expected results are. The old “results not typical” line doesn’t cover you. Give a realistic range or say plainly what drove the outlier.</p>
<p><b>Disclose what you gave them.</b> If the customer got a discount, free months, or anything else for taking part, and they had reason to expect it, disclose it in the case study. {SRC['guides2023']} cover these material connections. A short line at the end (“Meridian received one month of service at no charge for participating in this case study”) handles it.</p>
<!--fig:rules-->
<p>None of this is legal advice, and regulated fields (medical, legal, financial) have their own layers. But it covers what trips up most small businesses.</p>"""),

            ("A worked example (invented company, invented customer)", f"""<p>Everything in this section is made up to show the format. The cleaning company, the property firm, the people and the numbers are fictional; any resemblance to a real business is accidental. Notice how each section maps to the template above.</p>
<div class="bp-example">
<p><b>Headline:</b> How a Shenandoah medical office landlord cut tenant cleaning complaints by more than half in six months</p>
<p><b>Snapshot:</b> Customer: Pinecrest Medical Properties (fictional), owner of three medical office buildings in Shenandoah and Conroe off I-45, about 140,000 square feet. Vendor: Brightline Commercial Cleaning (fictional), The Woodlands. Services: nightly janitorial, day porter, quarterly floor care. Timeframe: March to September. Headline numbers: complaint tickets down from about 30 a month to 13; zero failed tenant inspections; one tenant renewal credited partly to building condition.</p>
<p><b>The problem.</b> “We were getting a complaint ticket almost every day,” said Dana Ortiz (fictional), Pinecrest’s property manager. “Trash not pulled in the exam rooms, restrooms missed on Fridays. Medical tenants notice everything, and two of them had leases coming up.” Pinecrest had switched vendors twice in three years. Each change helped for about a month.</p>
<p><b>Why they chose Brightline.</b> Ortiz got three bids. Brightline’s was the middle price. “The other two quoted square footage. Brightline walked every suite with me and asked which tenants were doing procedures. Nobody had asked that before.” What almost stopped her: Brightline was smaller than the national firms. She called two of its current clients before signing.</p>
<p><b>What Brightline did.</b> A suite-by-suite checklist built around each tenant’s hours, with surgical and procedure suites cleaned first. A day porter on site from 10 a.m. to 2 p.m. at the busiest building. A shared log where tenants could flag an issue and see when it was closed. One rough patch: in the first month, the overnight crew lead quit, and Friday coverage slipped for two weeks. Brightline’s owner covered the shifts herself until a replacement started, and told Ortiz before tenants did.</p>
<p><b>Results.</b> By month six, tickets averaged 13 a month, down from about 30. All three buildings passed their tenants’ own inspections. One of the two tenants with an expiring lease renewed for five years and named building upkeep as one reason. “I don’t open my inbox dreading it anymore,” Ortiz said. “If somebody in my seat is on the fence, call their clients. That’s what I did.”</p>
<p><b>Disclosure:</b> Pinecrest received no payment or discount for participating. All quotes approved by Pinecrest.</p>
</div>
<!--fig:results-->
<p>What makes it work: the customer is the main character, the location and size are up top, the price position is honest (“the middle price”), there’s an objection (“smaller than the national firms”) and a problem that went wrong and got fixed. The rough patch is the most persuasive paragraph in the piece. Every B2B buyer has been burned by a vendor who hid a problem. Seeing one handled well is the thing they’re shopping for.</p>"""),

            ("Where should you publish a case study so buyers actually see it?", f"""<p>A case study that only lives on a “Resources” page gets read by your mother and your competitors. Put it where buyers make decisions.</p>
<!--fig:where-->
<ul>
<li><b>On your website,</b> as its own page with a descriptive URL, linked from the matching service page. A janitorial company’s medical-office case study belongs on the medical-office cleaning page, right under the pitch. Our post on {L('/blog/power-of-local-landing-pages/', 'local landing pages')} covers how those pages should be built.</li>
<li><b>In the sales follow-up.</b> The email you send after a first meeting, with one case study that matches their situation. Not a link to all of them.</li>
<li><b>In proposals,</b> as a one-page PDF version of the snapshot and the results.</li>
<li><b>On LinkedIn,</b> as a post from the owner in their own voice, and later as a retargeting ad to people who visited your site. Our guide to {L('/blog/linkedin-ads-b2b-houston/', 'LinkedIn ads for Houston B2B companies')} has the setup.</li>
<li><b>As a Google Business Profile update,</b> short, with a photo you have permission to use, linking to the full page.</li>
<li><b>As a video,</b> if the customer is willing. A 60-second clip of the client saying the line from question 21 is worth more than the whole written piece to some buyers. Our post on {L('/blog/how-to-get-video-testimonials/', 'getting video testimonials')} covers the shoot.</li>
</ul>
<p>Case studies sit at the top of the proof pile, above star ratings and short testimonials, which we cover in {L('/blog/social-proof-reviews-testimonials/', 'our guide to social proof')}. They take more work, which is why fewer of your competitors have them. For industrial and energy-sector firms around Houston, where deals are slow and committees are big, a good case study often does more than any ad. Our {L('/blog/b2b-marketing-houston-energy-industrial/', 'B2B marketing guide for Houston energy and industrial companies')} goes into that buying process. You can see how we present our own work on the {L('/case-studies/', 'First Byte case studies page')}.</p>
<p>One more thing to track: which case study each new lead saw before they called. Ask on your intake form, or use the {L('/blog/utm-parameters-explained/', 'UTM tags')} on the links you send. After six months you’ll know which stories sell, and which customer to ask next.</p>"""),

            ("How many case studies does a small business need?", f"""<p>Start with three: one for each of the two or three kinds of buyers you most want. A commercial roofer in Houston might want one for a property manager, one for a church or school, and one for a general contractor. That covers most of the sales conversations they’ll have this year.</p>
<p>Plan on two to four weeks per case study from the ask to publishing, most of it waiting on the customer’s approval. Writing takes a day. If you want help choosing which customers to feature and turning those interviews into pages and ads that bring in the right Houston buyers, <a href="/contact/">get in touch</a> and tell us who you’re trying to win.</p>"""),
        ],
        "faq": [
            ("How long should a customer case study be?",
             "For a web page, 600 to 1,200 words is enough for most small and mid-size businesses. Lead with a short snapshot box listing the customer’s industry, location, size and two or three headline results, so busy readers can decide quickly whether the story applies to them. Make a one-page PDF version for proposals and a 60-second video cut if the customer agrees to be filmed."),
            ("Do I need written permission to use a client’s name in a case study?",
             "Get it in writing every time. A clear email reply approving a written description of the use is the minimum, and a one-page release is better for logos, photos, video or paid ads. The release should list what you can use, where, for how long, how the client approves changes and how they can ask you to take it down. Have a lawyer review your template once."),
            ("Can I write a case study without naming the client?",
             "Yes. Anonymous case studies work when the client can’t be named, as long as everything else is true: describe the industry, size and general location, such as a 60-person manufacturer in north Houston. Don’t combine several clients into one invented customer or make up quotes. The FTC’s rules on testimonials apply whether or not the customer’s name appears."),
            ("Can I give a client a discount for doing a case study?",
             "You can, but disclose it. Under the FTC’s Endorsement Guides, a benefit the customer was led to expect is a material connection, and readers should be told about it in the case study itself. A short line at the end, such as noting that the client received one month of service at no charge for participating, covers it. Never make the benefit depend on saying something positive."),
            ("What’s the difference between a case study and a testimonial?",
             "A testimonial is a short quote or review about how a customer felt. A case study tells the whole story: the problem, why the customer chose you, what you did and what changed, usually with numbers and several quotes. Testimonials help a buyer trust you quickly. Case studies help a buyer, and the people they report to, justify a bigger purchase."),
        ],
        "figures": {
            "process": {
                "type": "steps",
                "title": "From the ask to a published case study",
                "sub": "Our usual sequence, about two to four weeks end to end",
                "steps": [["Pick the customer", "Closest match to the buyers you want next, with a clear result."], ["Ask in writing", "Within a week of a win. Promise approval and a 30-minute call."], ["Get the release", "Name, logo, quotes, numbers, where it runs, how to remove it."], ["Interview", "30 to 45 minutes, recorded with permission, questions sent ahead."], ["Draft and approve", "Five sections. Customer approves the final wording."], ["Publish and place", "Service page, sales emails, LinkedIn, proposals, video."]],
                "alt": "Six steps to write a customer case study for a Houston or The Woodlands business, from picking a customer to publishing",
                "caption": "The interview takes an hour. The approval step is where most case studies stall, so start it early.",
            },
            "pick": {
                "type": "checklist",
                "title": "Signs a customer will make a strong case study",
                "sub": "Check at least five before you ask",
                "items": ["Looks like the buyers you want more of", "Has a before-and-after you can measure", "Can explain why they chose you", "Located where you want to grow", "Will approve their name, or at least their industry and size", "Had a problem that went wrong and got fixed", "Results came from your work, not a hot market", "Still a customer, or left on good terms"],
                "alt": "Checklist for choosing a customer case study candidate for a business in Houston or The Woodlands",
                "caption": "Your biggest logo isn’t automatically your best story.",
            },
            "map": {
                "type": "map",
                "title": "Match the story to where you want to sell",
                "sub": "A case study set in the area you’re targeting does double duty",
                "highlight": ["The Woodlands", "Shenandoah", "Conroe", "Katy", "Cypress", "Sugar Land"],
                "alt": "Map of Greater Houston showing how a customer case study set in The Woodlands, Conroe, Katy or Sugar Land matches target areas",
                "caption": "Buyers in Katy read a Katy story as proof you work there. One case study per target area is a good goal.",
            },
            "rules": {
                "type": "compare",
                "title": "Case study claims: risky vs. safe",
                "left": {"title": "Gets you in trouble", "items": ["A composite customer with invented quotes", "Rewriting a quote to say more than they said", "Your best result shown as normal", "Free service for the story, not mentioned", "Quote approved only by your marketing team"]},
                "right": {"title": "Holds up", "items": ["One real customer, real words", "Edits for length only, client approves", "Best result plus what’s typical", "A one-line disclosure of any benefit", "Final draft signed off by the customer"]},
                "alt": "Comparison of risky and safe customer case study practices under FTC testimonial rules for Houston businesses",
                "caption": "Based on the FTC’s 2023 Endorsement Guides and its 2024 rule on reviews and testimonials. Not legal advice.",
            },
            "results": {
                "type": "bars",
                "title": "Worked example: monthly complaint tickets",
                "sub": "Fictional Pinecrest Medical Properties, after switching cleaning vendors",
                "items": [["Before (average)", 30, "30"], ["Month 1", 26, "26"], ["Month 2", 21, "21"], ["Month 3", 18, "18"], ["Month 4", 16, "16"], ["Month 5", 14, "14"], ["Month 6", 13, "13"]],
                "highlight": [6],
                "note": "Illustrative example. Invented company and numbers.",
                "alt": "Bar chart of complaint tickets falling over six months in an invented customer case study for a The Woodlands cleaning company",
                "caption": "A chart like this belongs in the results section. Always show the starting point and the timeframe.",
            },
            "where": {
                "type": "stats",
                "title": "Where a case study earns its keep",
                "stats": [["1", "matching case study per sales follow-up email"], ["3", "case studies to start, one per key buyer type"], ["60 sec", "video cut of the best quote"], ["2-4 wks", "typical time from ask to publish"]],
                "note": "Our working rules of thumb, not industry benchmarks",
                "alt": "Stats on how many customer case studies Houston and The Woodlands businesses need and where to use them",
                "caption": "One well-matched story sent at the right moment beats a library nobody opens.",
            },
        },
    },

    # ------------------------------------------------------------------ post 2: brand storytelling
    {
        "slug": "brand-storytelling-small-business",
        "title": "Brand Storytelling for Small Businesses: How to Tell Your Story Without the Fluff",
        "seo_title": "Brand Storytelling for Small Businesses, Minus the Fluff",
        "desc": "Brand storytelling for small businesses: three frameworks applied to three Houston-area examples, where each piece of the story goes, and the myths to skip.",
        "category": "Branding",
        "icons": ["Instagram", "Google Business Profile", "Meta"],
        "art": "b3",
        "hero": "speech",
        "hero_alt": "Illustration of a speech bubble for brand storytelling for small businesses in Houston and The Woodlands",
        "related": ["what-is-a-brand-really", "brand-voice-sound-like-you", "how-to-write-a-business-description"],
        "sections": [
            (None, f"""<p>The most common myth about brand storytelling is that you need an origin story. A garage, a grandmother’s recipe, a moment of clarity on a fishing trip. Plenty of good businesses don’t have one, and plenty that do tell it in a way no customer asked to hear.</p>
<p><b>The short answer:</b> a brand story for a small business is a short, true account of who you help, what changes for them, and why you’re the one to do it, told with details a customer can check. You use the same story everywhere, cut to fit: one sentence in an ad, a paragraph on Google, a full page on your website.</p>
<p>This post shows how to build that story with three simple frameworks, applied to three made-up Houston-area businesses so you can see the finished copy. Then where each piece goes, and the myths worth ignoring.</p>"""),

            ("What is a brand story, really?", f"""<p>It isn’t your history. History is a timeline: founded 2011, moved to a bigger shop 2016, added a second truck. A story has a person with a problem, a change, and a reason the change happened.</p>
<p>For a small business, the person is usually the customer, and the reason is you. That’s the shift most fluffy brand stories miss. They make the owner the hero of a story the customer is reading for one reason: to decide whether to call.</p>
<p>A usable brand story answers three questions in this order:</p>
<ol>
<li><b>Who do you help, and with what?</b> Specific enough that the right person recognizes themselves.</li>
<li><b>What changes for them?</b> The before and after, in their terms.</li>
<li><b>Why you?</b> Reasons a skeptical person can verify: how you work, who does the work, what you refuse to do.</li>
</ol>
<p>Your origin belongs in the story only if it answers question three. “My father ran this shop for 30 years and I still use his pricing sheet” explains why you quote the way you do. “I’ve always been passionate about excellence” explains nothing. We wrote more about the difference between a brand and a logo in {L('/blog/what-is-a-brand-really/', 'what a brand really is')}; the story is the part of the brand you can say out loud.</p>
<!--fig:fluff-->"""),

            ("Three story frameworks that work for local businesses", f"""<p>You don’t need a framework. But a blank page is hard, and these three give you a shape to fill in. Each fits a different kind of business.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Framework</th><th>Shape</th><th>Best for</th><th>Watch out for</th></tr></thead>
<tbody>
<tr><td>Story Spine</td><td>Eight sentence starters: once upon a time, every day, but one day, because of that (three times), until finally, ever since then</td><td>Owner-led businesses where the “why” is real and specific</td><td>Turning into a memoir</td></tr>
<tr><td>Customer as hero</td><td>A customer with a problem meets a guide with a plan, who calls them to act; failure is avoided, success described</td><td>Services where the buyer is nervous or overwhelmed</td><td>Sounding like a template if you fill it in too literally</td></tr>
<tr><td>Before / after / bridge</td><td>Here’s life now, here’s life after, here’s how you get there</td><td>Products and quick decisions: food, retail, simple services</td><td>Exaggerating the “after”</td></tr>
</tbody></table></div>
<p>The Story Spine was invented by Kenn Adams, an improv teacher, in the late 1980s, and it later made its way to Pixar’s writers, per {SRC['spine']}. The customer-as-hero shape is the core idea behind Donald Miller’s {SRC['storybrand']} framework, which a lot of agencies use; you don’t need to buy anything to borrow the basic idea that the customer is the main character and the business is the guide. Before/after/bridge is an old copywriting pattern with no single author.</p>
<p>Below, each one gets applied to an invented business. These aren’t clients. They’re examples built to show the method, with made-up names.</p>"""),

            ("Example 1: a family HVAC company in Spring (Story Spine)", f"""<p>Say you run a 9-truck heating and air company in Spring, started by your father, now run by you and your sister. Your competitors all say “family owned.” What’s actually different is that your dad hated surprise invoices and built the whole business around upfront pricing.</p>
<!--fig:spine-->
<p>Run through the Spine as a rough draft:</p>
<ul>
<li><b>Once upon a time,</b> our dad was an AC tech for a big Houston outfit.</li>
<li><b>Every day,</b> he watched customers get a bill that didn’t match the quote.</li>
<li><b>But one day</b> in 2004, he quoted a widow in Klein a repair, the office added $400 in “extras,” and he quit that week.</li>
<li><b>Because of that,</b> he started his own company with one rule: the price you’re quoted at the door is the price you pay.</li>
<li><b>Because of that,</b> he trained every tech to quote on a tablet before touching a tool.</li>
<li><b>Because of that,</b> customers started asking for “the guy who tells you the price first.”</li>
<li><b>Until finally,</b> it grew to nine trucks across Spring, The Woodlands and Tomball.</li>
<li><b>And ever since then,</b> we’ve kept the rule, even when it costs us.</li>
</ul>
<p>That’s too long for anywhere but the About page, and some lines will get cut. But now there’s a story with a villain (the surprise invoice), a rule, and proof (the tablet quote). The short versions write themselves:</p>
<ul>
<li><b>One line:</b> “The price at the door is the price you pay. Since 2004.”</li>
<li><b>Google Ads headline (30 characters max):</b> “Upfront AC Repair Pricing”</li>
<li><b>Truck wrap:</b> “Quoted first. Every time.”</li>
</ul>
<p>Note what’s missing: “passion,” “excellence,” “quality service.” Every HVAC company in Houston says those, which means none of them do anything.</p>"""),

            ("Example 2: a pilates studio in The Woodlands (customer as hero)", f"""<p>Now say you own a reformer pilates studio near Hughes Landing. Your customers are mostly women in their 40s and 50s, many of them nervous about walking into a class full of people who already know the machines.</p>
<p>The owner’s story here is weaker than the customer’s. So flip it, and fill in the customer-as-hero shape:</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Piece</th><th>For this studio</th></tr></thead>
<tbody>
<tr><td>The customer</td><td>A woman in The Woodlands who wants to get stronger and has a bad back or a busy schedule</td></tr>
<tr><td>Their problem</td><td>Outside: no time. Inside: feels out of place in a room of regulars</td></tr>
<tr><td>The guide</td><td>Instructors who start every new client with a private intro session</td></tr>
<tr><td>The plan</td><td>Book an intro, learn the reformer one-on-one, then join a beginner class</td></tr>
<tr><td>The call to act</td><td>Book your intro session</td></tr>
<tr><td>What they avoid</td><td>Another gym membership they stop using in March</td></tr>
<tr><td>What success looks like</td><td>Three classes a week, stronger back, a regular spot by the window</td></tr>
</tbody></table></div>
<p>Turned into copy for an Instagram or Facebook ad:</p>
<blockquote><p>Never been on a reformer? Good. Every new client starts with a private session, so your first class isn’t your first time.</p></blockquote>
<p>That ad tells a whole story in two sentences: problem (nervous), guide (instructor), plan (private session), success (walking in confident). The studio barely appears in it, which is the point. The ad is about her.</p>
<p>The voice matters as much as the structure. A studio with a dry sense of humor and one that’s warm and earnest can tell the same story and attract different people. If you haven’t pinned down how you sound, read our post on {L('/blog/brand-voice-sound-like-you/', 'finding a brand voice that sounds like you')} before writing a word of this.</p>"""),

            ("Example 3: a kolache bakery in Katy (before / after / bridge)", f"""<p>Last one. Say you run a kolache and coffee shop off the Grand Parkway in Katy. The quick decision here is breakfast on the way to work or school drop-off, so the story has to land in a glance.</p>
<ul>
<li><b>Before:</b> 7:20 a.m., stuck at a drive-thru on the Grand Parkway, eating something from a wrapper.</li>
<li><b>After:</b> a warm sausage-and-jalapeño kolache that was made at 4 a.m., eaten in the car with a decent cup of coffee.</li>
<li><b>Bridge:</b> order ahead on the app and it’s on a shelf by the door, no line.</li>
</ul>
<p>As an Instagram caption: “Made at 4. Ready by 7. On the shelf by the door if you ordered ahead.” As a sign in the window: “Baked here at 4 a.m.” As a Google Business Profile post on a Monday: the same line, with a photo of the 4 a.m. tray.</p>
<p>The owner’s grandmother may well have brought the recipe from Central Texas. Great. That goes on the About page and maybe the menu board. It doesn’t go in the ad people see at a red light.</p>
<!--fig:map-->"""),

            ("Where does each piece of your brand story go?", f"""<p>One story, cut to fit each place. Each channel has its own limits and its own reader.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Place</th><th>Room you get</th><th>What part of the story</th><th>Rules to know</th></tr></thead>
<tbody>
<tr><td>Website About page</td><td>As long as it stays interesting</td><td>The full story, the people, photos, the rule you live by</td><td>Real names and real photos beat stock</td></tr>
<tr><td>Homepage</td><td>A headline and two lines</td><td>Who you help and what changes</td><td>Lead with the customer, not your founding year</td></tr>
<tr><td>Google Business Profile description</td><td>750 characters</td><td>Who, where, what, and your proof points</td><td>No links; no focus on promotions or prices</td></tr>
<tr><td>Google search ads</td><td>30-character headlines, 90-character descriptions</td><td>The one-line promise</td><td>Up to 15 headlines and 4 descriptions per ad</td></tr>
<tr><td>Meta and Instagram ads</td><td>Two to three sentences shown before “more”</td><td>Customer problem and the change</td><td>Hook in the first line</td></tr>
<tr><td>Instagram bio</td><td>One short line plus a link</td><td>Who you help, where</td><td>Name the town</td></tr>
<tr><td>Hiring page</td><td>A page</td><td>How you work and what you refuse to do</td><td>Good hires read this closely</td></tr>
<tr><td>Trucks, signs, uniforms</td><td>Three to six words</td><td>The one line</td><td>Readable at 40 miles an hour</td></tr>
</tbody></table></div>
<p>The Business Profile limits come from {SRC['gbpdesc']} (“Do not exceed 750 characters”) and {SRC['gbpguide']}, which say no links of any type and no focus on special promotions, prices or sales. Search ad limits are from {SRC['rsa']}.</p>
<!--fig:room-->
<p>Here’s how Example 1, the invented Spring HVAC company, might read as a Business Profile description. It’s 553 characters, inside the limit, and every sentence is something a customer could check:</p>
<p><i>Family-owned heating and air company serving Spring, The Woodlands, Klein and Tomball. We repair and replace central AC, heat pumps and furnaces in homes, and your price is quoted at the door, before we touch a tool. That rule goes back to 2004, when our father started the company. Our technicians are employees, not subcontractors, and the person who quotes the job is the person who does it. We service most major brands and size new systems for Houston humidity, not just square footage. Licensed by the Texas Department of Licensing and Regulation.</i></p>
<p>No link, no “20% off this month,” no keyword list. The story is in the second sentence, and the proof follows it. Our guide on {L('/blog/how-to-write-a-business-description/', 'how to write a business description')} has the full template for Google, Apple and Bing. And our post on {L('/blog/website-copy-that-sells/', 'website copy that sells')} covers the About and homepage versions.</p>
<!--fig:cascade-->"""),

            ("Brand story myths we’d skip", f"""<p><b>“You need a dramatic origin.”</b> You need a reason. Plenty of the best local brands in Houston have origin stories that amount to “I was good at this and saw an opening.” That’s fine. Tell customers what you do differently and prove it.</p>
<p><b>“Your story is your About page.”</b> The About page is where the long version lives. Most customers never click it. The story has to show up in the ad, the Google profile and the first line of the homepage, or most people never meet it.</p>
<p><b>“Storytelling means emotional ads.”</b> Some of the best brand stories are dry. “The price at the door is the price you pay” has no music and no slow motion. It works because it’s specific and it’s a promise.</p>
<p><b>“Longer stories build more trust.”</b> Specific stories build trust. One true detail (a 4 a.m. bake, a tablet quote, a private intro session) beats three paragraphs of values.</p>
<p><b>“Your story has to be about the founder.”</b> Only if the founder is the reason to buy. In a lot of service businesses, the hero is the customer and the proof is the crew.</p>
<p><b>“A brand story is a one-time project.”</b> The core stays put for years. The proof gets updated: new photos, new numbers, new crew members, a new review that says the thing better than you can. When the core itself changes, because you merged, moved or changed what you sell, read {L('/blog/how-to-rebrand-without-losing-customers/', 'how to rebrand without losing customers')} first.</p>
<p>And one rule that isn’t a myth: every claim in the story has to be true. “Locally owned,” “since 1998,” “licensed,” “family-run,” “we never use subcontractors” are all factual claims, and {SRC['ftcads']} is clear that advertising claims must be truthful and backed up. If you sold to a private equity group in 2023, the “family-owned” line comes off the truck.</p>
<!--fig:proof-->"""),

            ("How do you write a brand story if you think you don’t have one?", f"""<p>Answer these five questions in writing, fast, without editing. Then look for the one answer that a competitor couldn’t say.</p>
<ol>
<li>What do customers thank you for most often? Look at your reviews; the same phrase usually comes up three or four times.</li>
<li>What do you refuse to do that others in your industry do?</li>
<li>What did you get fed up with before you started this business?</li>
<li>Who is your best customer, and what were they dealing with before they found you?</li>
<li>What would a customer miss if you closed tomorrow?</li>
</ol>
<p>Owners in The Woodlands and across Houston tend to find their story in question 2 or question 4. Rarely in question 3, even though that’s the one everyone starts with. Once you have it, write the long version first, then the paragraph, then the one line. Cutting down is easier than building up.</p>
<p>Our {L('/services/creative-branding/', 'creative and branding team')} does this work with Houston and The Woodlands businesses, from the one-liner through the About page, ads and Business Profile. If you’ve got a good business and a story that comes out as “quality service since 2011,” <a href="/contact/">get in touch</a> and we’ll help you find the version customers remember.</p>"""),
        ],
        "faq": [
            ("What should a small business About Us page say?",
             "Start with who you help and what changes for them, then explain why you’re the one to do it, using details customers can check: how you work, who does the work, what you refuse to do. Include real names and real photos. Add your history only where it explains how you work today. End with one clear next step, such as booking a visit or calling for a quote."),
            ("How long should a brand story be?",
             "Have three lengths of the same story. One sentence for ads, signs and social bios. A paragraph of about 100 words for your Google Business Profile description and homepage. A full page for your About page, typically 300 to 700 words. Write the long version first, then cut it down, so all three versions say the same thing in different amounts of space."),
            ("Is StoryBrand worth it for a small business?",
             "The core idea behind StoryBrand, that the customer is the hero and your business is the guide, is useful and free to borrow. Whether paid workshops or certified guides are worth it depends on your budget and whether you’d rather write it yourself. Many owners get most of the benefit by filling in the basic customer-as-hero shape and testing the copy in ads and on their site."),
            ("What can I put in my Google Business Profile description?",
             "Describe what you do, who you serve, where you work and what sets you apart, in 750 characters or fewer. Google’s guidelines don’t allow links of any type in the description, and it shouldn’t focus on special promotions, prices or sales. Keep it factual, mention the towns you actually serve, and update it when your services change."),
            ("Do customers actually care about a company’s story?",
             "They care about the parts that help them decide. Most customers don’t want your full history, but they do respond to specifics that reduce risk: who will show up, how pricing works, what happens if something goes wrong. A good brand story puts those specifics in a memorable order. A story that is all founder and no customer usually gets skipped."),
        ],
        "figures": {
            "fluff": {
                "type": "compare",
                "title": "Fluff vs. a story customers use",
                "left": {"title": "Fluffy brand story", "items": ["Founded in 2011 with a passion for quality", "Owner is the main character", "Adjectives: trusted, dedicated, premier", "Same paragraph on every channel", "Claims nobody could check"]},
                "right": {"title": "Useful brand story", "items": ["Who you help and what changes for them", "Customer is the main character", "Specifics: 4 a.m. bake, quote at the door", "Cut to fit: one line, a paragraph, a page", "Details a skeptic can verify"]},
                "alt": "Comparison of a fluffy brand story and a useful one for small businesses in Houston and The Woodlands",
                "caption": "Read your current About page against the left column. Most owners find at least three.",
            },
            "spine": {
                "type": "steps",
                "title": "The Story Spine, applied to an HVAC company",
                "sub": "Invented family HVAC business in Spring, TX",
                "steps": [["Once upon a time", "Dad was a tech for a big Houston outfit."], ["But one day", "The office added $400 to a quote he’d given. He quit."], ["Because of that", "One rule: the price at the door is the price you pay."], ["Because of that", "Every tech quotes on a tablet before touching a tool."], ["Until finally", "Nine trucks across Spring, The Woodlands and Tomball."], ["Ever since then", "The rule holds, even when it costs a job."]],
                "note": "Illustrative example. Fictional business.",
                "alt": "Story Spine brand storytelling framework applied to an invented HVAC company in Spring near The Woodlands",
                "caption": "A condensed version. The full spine has eight lines; the point is that each line leads to the next.",
            },
            "map": {
                "type": "map",
                "title": "Three invented businesses, three stories",
                "sub": "HVAC in Spring, pilates in The Woodlands, kolaches in Katy",
                "highlight": ["Spring", "The Woodlands", "Katy", "Tomball"],
                "alt": "Map of Greater Houston showing the three hypothetical brand storytelling examples in Spring, The Woodlands and Katy",
                "caption": "Naming the towns you serve is part of the story. It tells a reader in Tomball you mean them.",
            },
            "room": {
                "type": "bars",
                "title": "How much room each channel gives your story",
                "sub": "Maximum characters per field",
                "items": [["Google Business Profile description", 750, "750"], ["Search ad description", 90, "90"], ["Search ad headline", 30, "30"]],
                "highlight": [0],
                "note": "Sources: Google Business Profile help; Google Ads help on responsive search ads",
                "alt": "Bar chart of character limits for brand story copy on Google Business Profile and Google Ads for Houston businesses",
                "caption": "750 characters is the most room you’ll get anywhere but your own website. Use most of it.",
            },
            "cascade": {
                "type": "funnel",
                "title": "One story, cut to fit",
                "stages": [["About page", "300-700 words"], ["Google profile", "750 characters"], ["Social or Meta ad", "2-3 sentences"], ["Search ad headline", "30 characters"], ["Truck or sign", "3-6 words"]],
                "note": "Our working lengths; platform limits where noted in the post",
                "alt": "Funnel showing how a small business brand story shortens from About page to truck wrap for Houston and The Woodlands businesses",
                "caption": "Write the top first. Every line below it should be a cut of the one above, not a new idea.",
            },
            "proof": {
                "type": "checklist",
                "title": "Proof test for every line of your story",
                "sub": "If a line fails, cut it or fix it",
                "items": ["A customer could check it", "A competitor couldn’t say it as truthfully", "It names a person, place, number or rule", "It’s still true today, not five years ago", "Your staff would recognize it", "It answers why a customer should pick you", "It would survive a customer asking “really?”"],
                "alt": "Checklist for testing brand story claims for truth and specificity for small businesses in Houston and The Woodlands",
                "caption": "The FTC expects ad claims to be true and backed up. So do your customers.",
            },
        },
    },
]
