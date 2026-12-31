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
    "titlelink": A("https://developers.google.com/search/docs/appearance/title-link", "Google’s Search Central documentation"),
    "gbpposts": A("https://support.google.com/business/answer/7342169?hl=en", "Google’s help page on Business Profile posts"),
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
<p><b>The short answer:</b> pick a customer who looks like the buyers you want, get written permission, interview them for 30 to 45 minutes about the before, the decision and the after, then write it in five parts: the customer, the problem, why they chose you, what you did, and the results in their own words.</p>
<p>That’s the whole method. The rest of this page is the detail: a template you can copy, the interview questions we’d use, the federal rules on testimonials, and a fully worked example for an invented B2B company in The Woodlands, so you can see the finished thing before you write your own.</p>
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
<p>And write the headline as a result. “How a Conroe property manager cut tenant complaints in half” beats “Case study: Meridian Properties,” both for the reader and for Google, which looks at a page’s main visible headline (along with the title tag and headings) when it writes the clickable title in search results, per {SRC['titlelink']}.</p>"""),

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
<li><b>As a Google Business Profile update,</b> short, with a photo you have permission to use and a “Learn more” button to the full page. Updates can carry a description, photo or video and an action button with a link, per {SRC['gbpposts']}. Buyers searching your name from an office park in The Woodlands or Katy see it right on your profile.</li>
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
<p>Note what’s missing: “passion,” “excellence,” “quality service.” Nearly every HVAC company in Houston says those, which is why they do nothing for you.</p>"""),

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
<tr><td>Meta and Instagram ads</td><td>Short is safer; long text gets cut off</td><td>Customer problem and the change</td><td>Put the hook in the first line</td></tr>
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

            ("Brand story myths we’d skip", f"""<p><b>“You need a dramatic origin.”</b> You need a reason. Plenty of good local businesses in Houston have origin stories that amount to “I was good at this and saw an opening.” That’s fine. Tell customers what you do differently and prove it.</p>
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
                "items": [["Business Profile description", 750, "750"], ["Search ad description", 90, "90"], ["Search ad headline", 30, "30"]],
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

    # ------------------------------------------------------------------ post 3: feedback surveys
    {
        "slug": "customer-feedback-surveys-small-business",
        "title": "Customer Feedback Surveys for Small Businesses: What to Ask and What to Do With the Answers",
        "seo_title": "Customer Feedback Surveys for Small Businesses",
        "desc": "What to ask in a small business customer survey (NPS, CSAT, open-ended), when to send it, free tools, and how to use answers without breaking Google’s rules.",
        "category": "Strategy",
        "icons": ["Google Business Profile", "Google", "Google Analytics"],
        "art": "b6",
        "hero": "stars",
        "hero_alt": "Illustration of review stars for customer feedback surveys for small businesses in Houston and The Woodlands",
        "related": ["how-to-get-repeat-customers", "complete-guide-google-reviews", "how-to-respond-to-negative-reviews"],
        "sections": [
            (None, f"""<p>Picture a pool service in Cypress with about 200 weekly accounts. In October, eleven customers cancel. The owner assumes it’s the season. Some of it is. But if anyone had asked, four of them would have said the same thing: the tech changed three times since spring and nobody told them.</p>
<p>That’s what a feedback survey is for. Not a score to frame on the wall, but the reason behind the cancellations you were about to blame on the weather.</p>
<p><b>The short answer:</b> ask two or three questions: one score (Net Promoter Score or a satisfaction rating), one “why,” and an optional “what should we fix.” Send it within a day or two of the job, read every answer, call unhappy customers back within a business day, and ask every customer for a public review separately, never only the happy ones.</p>
<p>Below: a question bank with the standard definitions, timing by business type, free tool options with their real limits, and how feedback feeds your reviews and marketing without breaking Google’s rules. The examples are set around Houston, but the method works for any local business.</p>"""),

            ("What should you ask in a customer feedback survey?", f"""<p>Pick one score question. Add one open question that asks why. Stop there, or add one more question you’ll actually act on. Every extra question costs you responses, and in our experience the third open-ended question is where most people quit.</p>
<p>The three standard score questions, with their usual wording:</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Metric</th><th>Question</th><th>Scale</th><th>What it tells you</th></tr></thead>
<tbody>
<tr><td>Net Promoter Score (NPS)</td><td>“How likely are you to recommend us to a friend or colleague?”</td><td>0 to 10</td><td>Loyalty and referral potential overall</td></tr>
<tr><td>Customer satisfaction (CSAT)</td><td>“How would you rate your overall satisfaction with the service you received?”</td><td>1 to 5, very unsatisfied to very satisfied</td><td>How a specific job, visit or purchase went</td></tr>
<tr><td>Customer effort (CES)</td><td>“How easy was it to [book, get your question answered, get the problem fixed]?”</td><td>Usually 1 to 5 or 1 to 7, very difficult to very easy</td><td>Friction in a specific process</td></tr>
</tbody></table></div>
<p>NPS comes from Fred Reichheld and Bain &amp; Company, introduced in {SRC['hbrnps']}; the wording and scoring above are from {SRC['bain']}. The CSAT wording and scale follow {SRC['csat']}. The effort idea comes from {SRC['hbrces']} that argued reducing customer effort builds more loyalty than trying to delight people; the exact effort wording varies, so the version above is ours.</p>
<p>Which one? For most Houston-area service businesses, use CSAT after each job and NPS once or twice a year to your whole customer list. CSAT tells you about Tuesday’s install in Magnolia. NPS tells you whether people would put their name behind you to a neighbor, which, for a business that lives on referrals, is the number that matters most.</p>
<!--fig:nps-->"""),

            ("Open-ended questions worth asking", f"""<p>The score tells you something moved. The open answer tells you what. Choose one or two from this bank, depending on what you need to learn.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Goal</th><th>Question</th></tr></thead>
<tbody>
<tr><td>Understand the score</td><td>What’s the main reason for your score?</td></tr>
<tr><td>Find fixes</td><td>What’s one thing we could have done better?</td></tr>
<tr><td>Find what to keep</td><td>What almost made you choose someone else?<br>What made you pick us in the first place?</td></tr>
<tr><td>Find marketing language</td><td>How would you describe us to a friend?<br>What were you worried about before we started?</td></tr>
<tr><td>Find where leads come from</td><td>How did you first hear about us?</td></tr>
<tr><td>Find new services</td><td>Is there anything you wish we also did?</td></tr>
<tr><td>Check a specific process</td><td>Was anything about scheduling, pricing or the invoice confusing?</td></tr>
<tr><td>Spot churn early</td><td>Is there anything that would make you stop using us?</td></tr>
<tr><td>Permission</td><td>May we quote your answer on our website? (yes/no, with name or first name only)</td></tr>
</tbody></table></div>
<p>Don’t ask questions you could answer from your own records (“When was your service?”), and don’t ask for a rating on every single thing you do. A 12-row grid of “rate our punctuality, cleanliness, courtesy…” gets you a column of 5s from people clicking through to the end.</p>
<!--fig:rules-->"""),

            ("How do you calculate NPS and CSAT?", f"""<p>NPS sorts people into three groups: promoters (9 or 10), passives (7 or 8) and detractors (0 to 6). Your score is the percentage of promoters minus the percentage of detractors, per {SRC['bain']}. Passives count in the total but don’t add or subtract. Because it’s one percentage minus another, NPS runs from -100 to +100.</p>
<p>A worked example with made-up numbers. Say a Pearland dental office gets 50 responses in a quarter: 30 promoters, 12 passives, 8 detractors. That’s 60% promoters and 16% detractors, so the NPS is 44.</p>
<!--fig:calc-->
<p>CSAT is simpler: the share of responses that are a 4 or 5 on the 1-to-5 scale, per {SRC['csat']}. If 46 of 50 customers pick 4 or 5, CSAT is 92%.</p>
<p>Two warnings about the numbers. First, small samples swing hard. With 20 responses, two people changing their minds moves NPS by 10 points. Watch the trend over a few quarters, not the month. Second, don’t compare your score to national benchmarks you find online. Different industries, survey methods and timing make those comparisons close to meaningless for a single Houston business. Compare yourself to yourself.</p>"""),

            ("When should you send a customer feedback survey?", f"""<p>Soon. The best time is when the experience is still fresh and before the customer has a reason to be annoyed by your follow-ups. For most businesses that’s within 24 to 48 hours. Here’s how we’d time it by business type:</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Business type</th><th>Per-job survey (CSAT)</th><th>Relationship survey (NPS)</th></tr></thead>
<tbody>
<tr><td>HVAC, plumbing, electrical</td><td>Same evening or next morning after the job</td><td>Once a year, before maintenance-plan renewals</td></tr>
<tr><td>Installs and remodels</td><td>At completion, then a short check at 30 to 60 days</td><td>Once a year to past customers</td></tr>
<tr><td>Restaurants</td><td>QR code on the receipt; for online orders, an email within a few hours</td><td>Twice a year to your email list</td></tr>
<tr><td>Dental and medical</td><td>Within a day of the visit, through a HIPAA-appropriate tool</td><td>Once a year</td></tr>
<tr><td>Gyms and studios</td><td>After the first visit and at day 30</td><td>Twice a year to members</td></tr>
<tr><td>Retail and ecommerce</td><td>A few days after delivery or pickup</td><td>Once or twice a year</td></tr>
<tr><td>B2B and professional services</td><td>After each milestone or project</td><td>Quarterly or twice a year, by phone for top accounts</td></tr>
</tbody></table></div>
<!--fig:timing-->
<p>Houston adds a few timing quirks. Don’t send surveys during a hurricane, a freeze or a citywide power outage; nobody in Kingwood wants a satisfaction survey while they’re waiting on CenterPoint. HVAC and pool companies should expect fewer and angrier responses during the July and August crunch, when wait times stretch. That isn’t noise. It’s a record of where your capacity broke, and it’s useful when you plan next summer’s hiring.</p>
<p>Healthcare practices: a survey tied to a patient visit involves patient information, so check the tool and the wording against our post on {L('/blog/hipaa-compliant-marketing-healthcare-houston/', 'HIPAA-compliant marketing')} before you send anything. And if you’re sending by text message, consent rules apply; our guide to {L('/blog/sms-marketing-small-business-texas-rules/', 'SMS marketing rules in Texas')} covers them.</p>"""),

            ("Which survey tool should a small business use?", f"""<p>For a survey of two or three questions, free tools are plenty. The limits below are from each company’s own page as of late December 2026; they change, so check before you commit.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Tool</th><th>Free option</th><th>Good for</th><th>Paid starts at</th></tr></thead>
<tbody>
<tr><td>Google Forms</td><td>Free for personal Google accounts; responses can go straight to Google Sheets</td><td>The simplest option if you already use Gmail or Sheets</td><td>Included in Google Workspace plans</td></tr>
<tr><td>Microsoft Forms</td><td>Sign in with a personal Microsoft account (Outlook.com, Hotmail) or a work account; has a built-in Net Promoter Score question type</td><td>Microsoft 365 shops; easy NPS</td><td>Included in Microsoft 365 plans</td></tr>
<tr><td>Tally</td><td>Unlimited forms and submissions under fair-use limits</td><td>Nicer-looking forms with logic, at no cost</td><td>Pro, $24/month</td></tr>
<tr><td>Jotform</td><td>5 forms and 100 submissions a month</td><td>Small volume; lots of templates</td><td>Bronze, $34/month billed yearly</td></tr>
<tr><td>Typeform</td><td>10 responses a month</td><td>Testing a survey before you pay</td><td>Basic plan; check the page, which listed two different prices when we looked</td></tr>
<tr><td>SurveyMonkey</td><td>Basic plan shows a limited number of responses per survey</td><td>Familiar brand, strong reporting on paid plans</td><td>Team Advantage, $30/user/month, 3-user minimum</td></tr>
</tbody></table></div>
<p>Sources: {SRC['gforms']}, {SRC['msforms']}, {SRC['tally']}, {SRC['jotform']}, {SRC['typeform']} and {SRC['smonkey']}.</p>
<p>Many field-service, booking and practice-management platforms have a feedback or review-request feature built in. Check yours before adding another tool. If it has one, use it: the response lands next to the customer record, which makes the follow-up easier. Wherever responses go, they should end up in one place you look at weekly. A {L('/blog/crm-for-small-business/', 'basic CRM')} is the natural home.</p>"""),

            ("Can you use a survey to get more Google reviews?", f"""<p>Yes, but not the way a lot of review software used to work. The old trick, called review gating, sends a survey first, then shows the Google review link only to people who scored you a 4 or 5 and routes everyone else to a private complaint form. Don’t do it.</p>
<p>Google’s own policy is blunt. Merchants may not “discourage or prohibit negative reviews, or selectively solicit positive reviews from customers,” per {SRC['mapspolicy']}. The FTC says the same thing in its own terms: asking only customers you expect to be happy is misleading if it substantially skews how favorable your reviews look, per {SRC['ftcfaq']}. Its rule on reviews and testimonials doesn’t ban gating by name, but {SRC['ftc465qa']} notes the practice can still violate the FTC Act.</p>
<!--fig:gating-->
<p>What works, and stays inside the rules:</p>
<ul>
<li><b>Ask everyone for a review,</b> on its own, not conditioned on a survey score. Same message to every customer.</li>
<li><b>Run the survey separately,</b> or put the review link on the thank-you screen for everyone who finishes it, whatever they scored.</li>
<li><b>Never offer anything for a review.</b> Google treats discounts or free goods in exchange for reviews as fake engagement and strictly prohibits it, per {SRC['gbpreview']}. If you offer a drawing for completing your private survey, keep it completely separate from any review request, and never word it as a reward for a review.</li>
<li><b>Use Google’s own link.</b> In your Business Profile, choose Read reviews, then Get more reviews, and copy the link or download the QR code. Google notes the QR code can only be generated from a computer browser, per {SRC['gbplink']}.</li>
</ul>
<p>The survey still helps your reviews, just legitimately. You catch problems before they become one-star reviews, because the unhappy customer already had a place to be heard and got a call back. Our {L('/blog/complete-guide-google-reviews/', 'complete guide to Google reviews')} covers the ask itself, and {L('/blog/fake-reviews-rule-local-businesses/', 'our post on the FTC’s fake review rule')} covers the federal side in detail.</p>"""),

            ("What should you do with the answers?", f"""<p>Here’s where most surveys die. The responses pile up in a spreadsheet and nobody opens it after March. A simple routine fixes that.</p>
<!--fig:loop-->
<p><b>Same day or next business day:</b> call or personally email every detractor or anyone who scored 1 or 2 on CSAT. Not a template. Ask what happened, fix it if you can, and say what you changed. Some of them will update a review they already posted, on their own; don’t ask them to (the FTC flags pressuring unhappy customers to change reviews as potentially misleading). If they’ve already posted publicly, our post on {L('/blog/how-to-respond-to-negative-reviews/', 'responding to negative reviews')} has the wording.</p>
<p><b>Monthly:</b> read every open answer and tag it with a theme: scheduling, price, communication, quality, a specific staff member. Count the tags. The top theme is your next fix. In the pool-service picture from the top of this post, “tech keeps changing” would have shown up as a theme in May.</p>
<p><b>Quarterly:</b> look at the trend in your score and decide on one operational change and one marketing change.</p>
<p>The marketing side is where feedback pays twice:</p>
<ul>
<li><b>Ad and website copy.</b> Customers describe you in words you’d never think to use. If five people say “they actually showed up when they said they would,” that line belongs in your Google Ads and on your homepage. Our guide to {L('/blog/how-to-write-google-ads-that-get-clicks/', 'writing Google Ads that get clicks')} shows where it fits.</li>
<li><b>Testimonials.</b> With the customer’s permission (the yes/no question in the bank above), a strong open answer can go on your site word for word. Don’t edit it into something they didn’t say.</li>
<li><b>Case studies.</b> Your most detailed promoters are your best case-study candidates. Our guide on {L('/blog/how-to-write-a-customer-case-study/', 'writing a customer case study')} picks up from there.</li>
<li><b>Lead sources.</b> “How did you first hear about us?” answers are often more honest than your analytics, especially for word of mouth and Nextdoor.</li>
<li><b>Repeat business.</b> Passives are your best retention list. A 7 or 8 is someone who might leave for a slightly better offer; a check-in call or a maintenance-plan reminder keeps them. Our post on {L('/blog/how-to-get-repeat-customers/', 'getting repeat customers')} has more ways to bring them back.</li>
</ul>
<p>All of this flows into {L('/blog/social-proof-reviews-testimonials/', 'the social proof on your site')}: more honest reviews, better testimonials, and copy that sounds like your customers instead of like a marketing agency.</p>"""),

            ("How many responses do you need before the results mean anything?", f"""<p>For spotting problems, one is enough. A single customer in Humble saying the invoice didn’t match the quote is worth a phone call today. For trusting a score, you want enough responses that one or two people don’t swing it. In our experience that means at least 30 to 50 per period before you read much into an NPS or CSAT change, and for many small businesses that means looking quarterly, not monthly.</p>
<p>If your volume is low (a remodeler in The Woodlands doing 25 jobs a year, say), skip the scores and call every customer at completion with the same three questions. You’ll learn more from 25 conversations than from 25 numbers.</p>
<p>We help Houston and The Woodlands businesses turn what customers say into ads, landing pages and review programs through our {L('/services/search-marketing/', 'search marketing')} and {L('/services/web-design-seo-pr/', 'web and SEO')} work. If you’ve got feedback piling up and leads that don’t match it, <a href="/contact/">get in touch</a> and tell us what your customers keep saying.</p>"""),
        ],
        "faq": [
            ("What is a good Net Promoter Score for a small business?",
             "Any positive score means you have more promoters than detractors, and many service businesses aim well above zero. But published benchmarks vary widely by industry, survey method and timing, so they rarely apply cleanly to one local business. The more useful comparison is your own score over time. Track it quarterly, with at least 30 to 50 responses per period, and focus on the reasons behind it."),
            ("How many questions should a customer satisfaction survey have?",
             "Two or three for most small businesses: one score question such as a 1-to-5 satisfaction rating or the 0-to-10 recommend question, one open question asking why, and an optional question about what to improve. Short surveys get more responses and more honest answers. Save longer surveys for occasional deep dives with your best customers, ideally by phone."),
            ("Is review gating against Google’s rules?",
             "Yes. Google’s Maps content policy says businesses may not discourage negative reviews or selectively solicit positive reviews, which is what review gating does when it only sends happy survey respondents to Google. The FTC has also said selective solicitation can be misleading if it skews how favorable reviews appear. Ask every customer for a review the same way, regardless of their survey answer."),
            ("Can I offer a discount for filling out a customer survey?",
             "A small incentive for completing a private feedback survey is generally fine, but keep it completely separate from any review request. Google prohibits offering discounts, free goods or services in exchange for reviews. If a survey incentive and a review link appear together, it can look like payment for a review. When in doubt, skip incentives; short surveys sent at the right time get responses anyway."),
            ("What is the difference between CSAT and NPS?",
             "CSAT measures satisfaction with a specific interaction, usually on a 1-to-5 scale, and is reported as the share of 4s and 5s. NPS asks how likely someone is to recommend you on a 0-to-10 scale and subtracts the percentage of detractors from the percentage of promoters. Use CSAT after individual jobs or visits and NPS once or twice a year for the overall relationship."),
        ],
        "figures": {
            "nps": {
                "type": "stats",
                "title": "How NPS sorts your customers",
                "stats": [["9-10", "Promoters: loyal, likely to refer"], ["7-8", "Passives: satisfied, could leave"], ["0-6", "Detractors: unhappy"], ["±100", "Range: % promoters minus % detractors"]],
                "note": "Source: Bain & Company’s Net Promoter System",
                "alt": "Net Promoter Score categories for customer feedback surveys at Houston and The Woodlands small businesses",
                "caption": "Passives count in the total but don’t move the score. They’re still the customers most worth a check-in call.",
            },
            "rules": {
                "type": "checklist",
                "title": "Survey design rules we follow",
                "sub": "For a per-job or per-visit survey",
                "items": ["One score question, not three", "One open “why” question right after it", "Three questions total, at most", "Works on a phone with one thumb", "Sent within 24 to 48 hours", "No questions you can answer from your records", "Says who reads the answers", "Review link shown to everyone or no one"],
                "alt": "Checklist of customer feedback survey design rules for small businesses in Houston and The Woodlands",
                "caption": "Short surveys get honest answers. Long ones get a column of 5s.",
            },
            "calc": {
                "type": "columns",
                "title": "Worked example: calculating NPS",
                "sub": "50 responses: 30 promoters, 12 passives, 8 detractors",
                "labels": ["Promoters", "Passives", "Detractors"],
                "values": [60, 24, 16],
                "highlight": [0, 2],
                "y_label": "Percent",
                "note": "Illustrative example. 60% minus 16% = NPS of 44.",
                "alt": "Column chart showing how to calculate Net Promoter Score for an invented Pearland dental office near Houston",
                "caption": "Only the two highlighted bars count. A passive becoming a promoter raises the score as much as a detractor becoming a passive.",
            },
            "timing": {
                "type": "steps",
                "title": "Feedback sequence after a service call",
                "sub": "For an HVAC, plumbing or pool company",
                "steps": [["Job done", "Tech closes the ticket; customer gets a thank-you text or email."], ["Same evening", "Two-question survey: 1-to-5 rating, then “what’s the main reason?”"], ["Next morning", "Owner or manager reviews every 1 or 2 and calls back."], ["Day 2 or 3", "Separate review request, same message to every customer."], ["Monthly", "Tag open answers by theme; fix the top one."]],
                "alt": "Timeline for sending customer feedback surveys after a service call for Houston and The Woodlands home service companies",
                "caption": "The review request goes to everyone, on its own schedule, no matter what the survey said.",
            },
            "gating": {
                "type": "compare",
                "title": "Review gating vs. a clean review flow",
                "left": {"title": "Review gating", "items": ["Survey first, review link only for 4s and 5s", "Unhappy customers routed to a private form", "Discount offered for leaving a review", "Asking detractors to delete their review", "Breaks Google’s policy"]},
                "right": {"title": "Clean flow", "items": ["Same review request to every customer", "Survey kept separate, or link shown to all", "No incentives tied to reviews", "Fix the problem, let them decide", "Within Google and FTC guidance"]},
                "alt": "Comparison of review gating and a compliant customer survey and review process for Houston and The Woodlands businesses",
                "caption": "Gating used to be a feature of review software. Now it’s a policy violation.",
            },
            "loop": {
                "type": "funnel",
                "title": "Where survey answers should end up",
                "stages": [["All responses", "Read weekly"], ["Low scores", "Called back in 1 day"], ["Themes", "Tagged monthly"], ["One fix", "Picked quarterly"], ["Marketing", "Copy, quotes, case studies"]],
                "note": "Our working routine, not a standard",
                "alt": "Funnel showing how customer feedback survey answers turn into fixes and marketing for Houston and The Woodlands businesses",
                "caption": "Every stage narrows. If nothing reaches the bottom, the survey isn’t doing its job.",
            },
        },
    },
]
