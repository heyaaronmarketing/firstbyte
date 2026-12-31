"""Batch 25 (module y_g): video testimonials, replying to negative reviews, and Google Business Profile photos, for
Houston and The Woodlands businesses.

Research, video testimonials post: FTC Endorsement Guides, 16 CFR Part 255 on eCFR (255.1(b) no rewording that
distorts; 255.2(b) consumer endorsements read as typical results; 255.5 material connections such as payment or free or
discounted products must be disclosed clearly and conspicuously); FTC Consumer Reviews and Testimonials Rule Q&A (16 CFR
Part 465, effective Oct. 21, 2024; bans fake testimonials, undisclosed insider testimonials, incentives conditioned on
sentiment; courts can impose civil penalties for knowing violations; no private right of action); HHS guidance on
marketing under the HIPAA Privacy Rule (authorization needed to use PHI in marketing); Google Business Profile help on
photos and videos (video up to 30 seconds, up to 75 MB, 720p or higher).

Research, negative reviews post: Google Business Profile help, "Report inappropriate reviews" (Read reviews > Report;
Reviews Management Tool statuses; one-time appeal, up to 10 reviews at once; "Do not report a review just because you
disagree with it"; "Google doesn't get involved in conflict between businesses and customers"; evaluation typically
takes several days); Google help, "Read & reply to reviews" (reviewer is notified; replies usually take up to 10
minutes to review, sometimes up to 30 days; edit and delete paths); Google Maps user contributed content policy (fake
engagement, conflict of interest, off-topic, personal information, harassment); HHS OCR Dec. 14, 2022 release on New
Vision Dental ($23,000 settlement for disclosing patient names, treatment and insurance details in replies to reviews);
FTC Consumer Reviews and Testimonials Rule Q&A on review suppression (no unfounded legal threats, no knowingly false
accusations about reviewers); FTC on the Consumer Review Fairness Act.

Research, photos post: Google Business Profile help, "Manage photos & videos" (JPG or PNG, 10 KB to 5 MB, recommended
720 x 720 px, minimum 250 x 250, in focus and well lit, no significant alterations or excessive filters; video up to 30
seconds, up to 75 MB, 720p or higher; cover photo may not show up first; logo highlighted for profiles with basic info);
Google help, "Report inappropriate photos or videos" (Photos > View all photos > Report a problem; review can take
several business days; repeated requests may delay review); Google help, "About photo updates from customers" (you
can't stop customers posting photo updates, but can report them); Sterling Sky (Joy Hawkins) geotagging test (no
measurable ranking impact; GBP stripped the geotags on upload); Google's Business Profile photos and videos policy.

Left out: the widely repeated "42% more direction requests" photo stat (no longer on Google's help page), any FTC
penalty dollar figure (the FTC Q&A gives none), and claims about how many photos rank a profile higher.
"""

A = lambda url, name: f'<a href="{url}" target="_blank" rel="noopener">{name}</a>'  # noqa: E731

SRC = {
    # video testimonials
    "ftc255": A("https://www.ecfr.gov/current/title-16/chapter-I/subchapter-B/part-255", "the FTC’s Endorsement Guides"),
    "ftc465": A("https://www.ftc.gov/business-guidance/resources/consumer-reviews-testimonials-rule-questions-answers", "the FTC’s Q&A on its reviews and testimonials rule"),
    "hipaa": A("https://www.hhs.gov/hipaa/for-professionals/privacy/guidance/marketing/index.html", "HHS guidance on marketing under HIPAA"),
    "gbpmedia": A("https://support.google.com/business/answer/6103862", "Google’s photo and video guidelines"),
    # negative reviews
    "greport": A("https://support.google.com/business/answer/4596773?hl=en", "Google’s help page on reporting reviews"),
    "greply": A("https://support.google.com/business/answer/3474050", "Google’s help page on replying to reviews"),
    "gpolicy": A("https://support.google.com/contributionpolicy/answer/7400114", "Google Maps’ content policy"),
    "ocr": A("https://www.hhs.gov/about/news/2022/12/14/hhs-civil-rights-office-enters-settlement-with-dental-practice-over-disclosures-of-patients-protected-health-information.html", "HHS"),
    "crfa": A("https://www.ftc.gov/business-guidance/resources/consumer-review-fairness-act-what-businesses-need-know", "the FTC’s guide to the Consumer Review Fairness Act"),
    # photos
    "greportphoto": A("https://support.google.com/business/answer/6130451?hl=en", "Google’s help page on reporting photos"),
    "gupdates": A("https://support.google.com/business/answer/9867764?hl=en", "Google’s page on customer photo updates"),
    "gphotopolicy": A("https://support.google.com/business/answer/7213077", "Google’s photos and videos policy"),
    "geotag": A("https://www.sterlingsky.ca/geotagging-photos-impact-ranking/", "Sterling Sky’s geotagging test"),
}

L = lambda href, text: f'<a href="{href}">{text}</a>'  # noqa: E731

POSTS = [
    # ------------------------------------------------------------------ post 1: video testimonials
    {
        "slug": "how-to-get-video-testimonials",
        "title": "How to Get Video Testimonials From Customers (Even If They’re Camera-Shy)",
        "seo_title": "How to Get Video Testimonials From Customers",
        "desc": "A step-by-step way to get video testimonials from Houston customers: the ask script, six interview questions, phone setup, consent and FTC rules.",
        "category": "Strategy",
        "icons": ["YouTube", "Google Business Profile", "Meta"],
        "art": "b1",
        "hero": "play",
        "hero_alt": "Illustration of a play button for a guide to getting video testimonials from customers in Houston and The Woodlands",
        "related": ["social-proof-reviews-testimonials", "complete-guide-google-reviews", "video-production-cost-houston"],
        "sections": [
            (None, f"""<p>Picture a pool builder in Spring with 140 five-star Google reviews and not one customer on camera. Every review says some version of “great crew, on time, beautiful pool.” A homeowner in Kingwood comparing three builders reads all three companies’ reviews and they blur together. Then one builder’s website has a 40-second clip of a dad standing in his backyard saying the crew finished two weeks before his daughter’s graduation party. That’s the builder who gets the call.</p>
<p><b>The short answer:</b> to get video testimonials, ask happy customers within a week of a good result, make the ask small (“two minutes, on your phone or mine”), interview them with a few open questions instead of handing them a script, film on a phone in good light with a cheap lapel mic, get a signed release, and cut the answers into 20 to 60 second clips.</p>
<p>The rest of this page is the step-by-step version, with the exact ask, the six questions we use, the filming setup and the FTC rules that apply.</p>
<!--fig:steps-->"""),

            ("Why video testimonials beat another 50 written reviews", f"""<p>Written reviews are table stakes. Your competitors have them, and buyers in Houston have learned that star ratings can be bought or padded (the FTC thinks so too, which is why it wrote a rule about it; more below). Video is harder to fake. A real person in a real kitchen in Cypress, talking a little awkwardly about the leak you fixed, carries a kind of proof a paragraph can’t.</p>
<p>Video testimonials also work harder than reviews because you control where they go. A Google review lives on Google. A video lives on your homepage, your service pages, your Meta ads, your follow-up emails and your proposal decks. We cover the broader case for social proof in our post on {L('/blog/social-proof-reviews-testimonials/', 'reviews and testimonials as social proof')}, and the review side in our {L('/blog/complete-guide-google-reviews/', 'complete guide to Google reviews')}. This page is just the video part.</p>
<!--fig:types-->"""),

            ("Step 1: Pick the right customers, and the right moment", f"""<p>Not every happy customer makes a good testimonial. You want three things: they got a result they can describe, they talk easily, and they look like the customers you want more of. If your best jobs are $40,000 outdoor kitchens in The Woodlands, a customer who bought a $200 tune-up is the wrong face for the ad, however kind they are.</p>
<p>Timing matters more than people think. Ask within a week of the good moment: the day the AC is blowing cold again in August, the first week after the move-in, the appointment where the patient sees the result. Wait two months and the feeling has faded into “yeah, they were fine.”</p>
<p>Good signals that someone will say yes:</p>
<ul>
<li>They already left a detailed Google review. Read it; it’s practically your script.</li>
<li>They referred someone, or thanked a staff member by name.</li>
<li>They texted a photo of the finished job without being asked.</li>
<li>Your crew lead or front desk says “she loved us.” Ask your team to flag these every week.</li>
</ul>"""),

            ("How do you ask a customer for a video testimonial?", f"""<p>Make the ask small, specific and easy to say no to. People decline video because they picture a film crew, a script and an hour of their afternoon. Take all three off the table in the first sentence.</p>
<p>Here’s the text we’d send, adjusted for your business:</p>
<blockquote><p>“Hi [first name], it’s [your name] from [company]. Really glad the [job] turned out the way you wanted. Would you be open to a two-minute video about it? No script, I’d just ask you a few questions and you answer however you like. We can do it at your place when we’re out for [follow-up / final walkthrough], or you can film it on your own phone. Totally fine if it’s not your thing.”</p></blockquote>
<p>And the version for in person, at the end of a job or appointment:</p>
<blockquote><p>“You seem really happy with how this came out. Would you say that on camera for 90 seconds? I’ll ask the questions, you just talk. If you hate it, we delete it.”</p></blockquote>
<p>Three things make this work. It names a short, specific time. It removes the script, which is what scares people. And “we delete it” is a real promise; keep it.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>What they say</th><th>What it usually means</th><th>What to say back</th></tr></thead>
<tbody>
<tr><td>“I’m terrible on camera.”</td><td>Worried about looking silly</td><td>“Most people are. You approve the final clip before anyone sees it.”</td></tr>
<tr><td>“I don’t know what I’d say.”</td><td>Afraid of a blank mind</td><td>“I’ll ask questions. You just answer like you’re telling a neighbor.”</td></tr>
<tr><td>“I don’t have time.”</td><td>Expects a long shoot</td><td>“Two minutes while we’re already here. Or film it on your phone tonight.”</td></tr>
<tr><td>“I don’t want my face online.”</td><td>Privacy</td><td>“Could we film your hands and the finished job while you talk? Or just audio?”</td></tr>
<tr><td>“Do I get anything?”</td><td>Fair question</td><td>Fine to thank them, but any perk must be disclosed (see the FTC section).</td></tr>
</tbody></table></div>"""),

            ("Step 2: The six interview questions", f"""<p>Don’t hand people a script. Scripted testimonials sound scripted, and viewers can tell in about three seconds. Ask open questions, let them talk, and edit afterward. These six cover the story every good testimonial needs: the problem, the hesitation, the decision and the result.</p>
<!--fig:questions-->
<p>A few interviewing habits that make a big difference:</p>
<ul>
<li><b>Ask them to repeat the question in the answer.</b> “What was going on before you called us?” should get “Before we called [your company], our water heater…” and not just “It was leaking.” Otherwise the clip makes no sense without your voice.</li>
<li><b>Stay quiet after they answer.</b> Count to three. People fill silence, and the second half of an answer is often the good part.</li>
<li><b>Ask for a specific number or moment.</b> “It was 96 degrees and you were here by 4” beats “they were fast.”</li>
<li><b>Don’t feed them lines.</b> “Would you say we were professional?” gets a yes and a useless clip. It also drifts toward the line the FTC draws on rewording endorsements.</li>
</ul>"""),

            ("Step 3: Film it on a phone, properly", f"""<p>A recent iPhone or Android phone is plenty. What ruins customer videos is almost never the camera. It’s audio, light and framing.</p>
<!--fig:setup-->
<p><b>Audio first.</b> A clip-on wireless lapel mic that plugs into the phone costs well under $100 and fixes most of what makes amateur video unwatchable. Turn off the AC unit or pool pump if you can (yes, in July in Houston that’s a short window), and avoid kitchens with the fridge humming right behind them.</p>
<p><b>Light from the front.</b> Face your customer toward a window or into open shade. Never put them in front of a bright window, which turns them into a silhouette. Outdoors, morning or late-afternoon shade beats the 1 p.m. sun that makes everyone squint.</p>
<p><b>Shoot vertical and horizontal, or shoot wide.</b> Vertical works for Instagram Reels, TikTok, YouTube Shorts and Google Business Profile. Horizontal works for your website and YouTube. If you can only do one, shoot horizontal with plenty of room around the person, and crop a vertical version in editing.</p>
<p><b>Grab B-roll.</b> Ten seconds of the finished patio, the new smile, the clean attic. It gives you something to cut to and covers the “um” edits.</p>
<p>If the customer prefers to film themselves, send them a short note: hold the phone at eye level, face a window, record in a quiet room, answer three questions, send it by text or email. Expect the result to be rougher. That’s often fine; a self-shot video can feel more honest than a polished one. When you want something more produced, our post on {L('/blog/video-production-cost-houston/', 'what video production costs in Houston')} lays out the price ranges.</p>"""),

            ("Step 4: Get permission in writing", f"""<p>Before a customer’s face, voice or name goes into an ad, get a signed release. A one-page form, signed on a phone, is enough for most businesses. It should say what you recorded, where you may use it (website, social, paid ads, Google, email), for how long, whether you can edit it, and whether they’re getting anything for it. Keep a copy tied to the video file.</p>
<!--fig:release-->
<p>We’re marketers, not lawyers. Have your attorney look over the release once, especially if you’re planning to run the video in paid ads for years. Using someone’s face and name to sell something without their consent is a legal risk in Texas as anywhere else, and a signed release is the simple way to avoid it.</p>
<p><b>Healthcare is different.</b> If you’re a dental office, med spa, clinic or therapist, the fact that someone is your patient is protected health information. Under {SRC['hipaa']}, using it in marketing generally requires the patient’s written HIPAA authorization, which has specific required elements beyond a normal photo release. Our {L('/blog/medical-practice-marketing-houston/', 'medical practice marketing guide')} goes into the rest of the healthcare rules.</p>"""),

            ("What the FTC says about testimonials", f"""<p>Two federal rules apply to every testimonial you publish, on video or not. Neither is complicated, and both are easy to break by accident.</p>
<p><b>The Endorsement Guides.</b> Under {SRC['ftc255']}, a testimonial can’t be edited or reworded so it distorts what the customer actually said or experienced (§ 255.1). Trimming “um” is fine. Cutting “it was fine, but they were late twice” down to “it was fine” is not. Second, viewers tend to read a customer’s result as what most customers will get (§ 255.2). If your weight-loss client lost 40 pounds and your typical client loses 12, you need to say what people generally achieve. Third, any connection the viewer wouldn’t expect has to be disclosed clearly (§ 255.5). That covers payment, a discount, a free service, a gift card, or the fact that the person is your cousin.</p>
<p><b>The Consumer Reviews and Testimonials Rule.</b> This rule took effect Oct. 21, 2024, according to {SRC['ftc465']}. It bans fake testimonials, including actors presented as customers, and testimonials from employees or relatives without disclosure. It also bans offering an incentive on the condition that the testimonial be positive. Courts can impose civil penalties for knowing violations. Our post on the {L('/blog/fake-reviews-rule-local-businesses/', 'FTC’s fake reviews rule')} covers the review side in more depth.</p>
<!--fig:ftc-->
<p>So, can you thank someone with a $50 gift card? Yes, as long as you’d have given it whatever they said, and the video discloses it. A line of on-screen text works: “[Name] received a gift card for sharing their experience.” The FTC’s guidance says a text disclosure in a video has to stand out so that viewers actually notice it. Small grey text in the last frame doesn’t count.</p>"""),

            ("Where should you use video testimonials?", f"""<p>Everywhere a buyer is deciding. Shoot once, cut many times.</p>
<ul>
<li><b>Service pages.</b> Put the clip next to the call-to-action, not buried at the bottom. A Katy roof-replacement page with a Katy homeowner on it is about as good as local proof gets. Our post on {L('/blog/what-makes-a-homepage-convert/', 'what makes a homepage convert')} shows where proof belongs on the page.</li>
<li><b>Google Business Profile.</b> Videos you upload there can be up to 30 seconds and 75 MB, at 720p or higher, per {SRC['gbpmedia']}. Cut a vertical 25-second version.</li>
<li><b>Meta and TikTok ads.</b> Customer video often outperforms polished brand creative in accounts we’ve run, especially for retargeting people who already visited your site. Our {L('/services/paid-social-advertising/', 'paid social team')} cuts 15-second and 30-second versions with captions burned in, since most people scroll with sound off.</li>
<li><b>Sales follow-up.</b> Text a relevant clip after an estimate. A homeowner in Pearland who just got a quote for foundation repair wants to hear from someone in Pearland who went through it.</li>
<li><b>YouTube.</b> Upload the long version with a descriptive title (“Kitchen remodel in The Woodlands: homeowner review”). It’s searchable and you can embed it anywhere.</li>
</ul>
<!--fig:where-->"""),

            ("Step 5: Make it a habit, not a project", f"""<p>The businesses with a wall of video testimonials didn’t do a testimonial shoot. They asked one or two customers a month, every month, for two years. Build it into how jobs close:</p>
<ul>
<li>Add “testimonial candidate?” as a checkbox in your CRM or job-completion form.</li>
<li>Give crew leads and front-desk staff the ask script and a lapel mic.</li>
<li>Set a goal of two a month. Track it on the same sheet you use for reviews.</li>
<li>Send each finished clip to the customer before you post it. Many will share it themselves, which is free reach among their neighbors, whether that’s a cul-de-sac in The Woodlands or a street in the Heights.</li>
</ul>
<p>If you already have a referral program, the same customers are usually your best testimonial candidates; our post on {L('/blog/referral-program-service-business-houston/', 'referral programs for service businesses')} covers how to set one up.</p>
<p>If you’ve got happy customers and no idea how to turn them into ads that bring in calls, tell us about your business and a senior strategist will put together a plan for collecting, cutting and running them. <a href="/contact/">Get in touch</a> and mention which jobs you’d most like more of.</p>"""),
        ],
        "faq": [
            ("How long should a customer video testimonial be?",
             "Record two to five minutes of conversation, then cut it down. For ads and social, 15 to 30 seconds works best. Google Business Profile caps uploaded videos at 30 seconds. For a website service page, 45 to 90 seconds is about right. Keep a longer two-minute version for YouTube and sales follow-up, where the viewer is already interested and will watch more."),
            ("Can I pay a customer for a video testimonial?",
             "Yes, with two conditions. The payment or perk can’t depend on the testimonial being positive, and you have to disclose it clearly in the video, for example with readable on-screen text. The FTC treats payment, discounts, free services and gift cards as material connections. A customer who got a free service in exchange should be labeled that way wherever the clip appears."),
            ("What should a video testimonial release form include?",
             "It should name the person and the recording, list where you can use it (website, social media, paid ads, email, Google), say how long you can use it, allow you to edit it, and state any compensation. Both of you sign and date it, and you keep it with the video file. Have an attorney review your template once, especially for long-running paid ads."),
            ("Do I need HIPAA authorization for a patient testimonial video?",
             "Generally yes. For dental offices, clinics, med spas that are covered entities and other healthcare practices, a patient appearing in your marketing reveals that they are your patient, which is protected health information. HHS guidance says marketing uses generally require written authorization. Use a HIPAA-compliant authorization form, not just a photo release, and check it with your compliance advisor."),
            ("What if my customer wants to film the testimonial themselves?",
             "Send short instructions: hold the phone at eye level, face a window, pick a quiet room, and answer three questions you list. Ask them to text the file or upload it through a link so it isn’t compressed. Self-filmed clips are rougher but often feel more believable. You still need a signed release before you use it in ads."),
        ],
        "figures": {
            "steps": {
                "type": "steps",
                "title": "Getting a video testimonial in five steps",
                "sub": "From a happy customer to a clip you can run",
                "steps": [["Pick and time it", "A customer with a clear result, asked within a week."], ["Ask small", "Two minutes, no script, okay to say no."], ["Interview", "Six open questions. Let them talk."], ["Film on a phone", "Lapel mic, light from the front, grab B-roll."], ["Release and cut", "Signed release, then 15, 30 and 60 second edits."]],
                "alt": "Five steps for getting video testimonials from customers in Houston and The Woodlands, from the ask to the final edit",
                "caption": "Steps four and five are where most attempts quietly die. Budget an hour of editing per customer.",
            },
            "types": {
                "type": "compare",
                "title": "Written review vs. video testimonial",
                "left": {"title": "Written Google review", "items": ["Lives on Google only", "Easy to fake, and buyers know it", "Short, often generic", "You can’t edit or reuse it in ads", "Costs nothing to collect"]},
                "right": {"title": "Video testimonial", "items": ["Runs on site, ads, email and Google", "A real face and voice are hard to fake", "Tells a story with specifics", "Cut into many lengths and formats", "Costs a mic and an hour of editing"]},
                "alt": "Comparison of written Google reviews and video testimonials for Houston and The Woodlands businesses",
                "caption": "You need both. Reviews help you rank and get chosen on Maps; video closes the sale after the click.",
            },
            "questions": {
                "type": "checklist",
                "title": "The six questions we ask",
                "sub": "Open-ended, in this order",
                "items": ["What was going on before you called us?", "What almost stopped you from hiring anyone?", "Why did you pick us over the others?", "What was it like while the work was happening?", "What’s different now? Give one specific example.", "What would you tell a neighbor thinking about it?"],
                "alt": "Six interview questions for customer video testimonials used by businesses in Houston and The Woodlands",
                "caption": "Question two is the one most people skip. The hesitation is what makes the rest believable.",
            },
            "setup": {
                "type": "stats",
                "title": "Phone filming setup",
                "stats": [["Mic", "Clip-on wireless lapel mic"], ["Window", "Light in front of them, never behind"], ["Eye", "Phone at eye level on a tripod"], ["10 sec", "B-roll of the finished result"]],
                "note": "Our working setup, not a spec",
                "alt": "Phone video testimonial filming setup for Houston and The Woodlands businesses: mic, light, tripod and B-roll",
                "caption": "Bad audio gets a video skipped faster than bad video. Buy the mic first.",
            },
            "release": {
                "type": "checklist",
                "title": "What a testimonial release covers",
                "sub": "Have your attorney approve the template once",
                "items": ["Customer name and date of recording", "Where you may use it: site, social, ads, email, Google", "How long you may use it", "Permission to edit for length", "Any compensation, stated plainly", "Signature from both sides", "HIPAA authorization instead, for patients"],
                "alt": "Checklist for a video testimonial release form for businesses in Houston and The Woodlands",
                "caption": "Store the signed form in the same folder as the raw footage. You will want both in two years.",
            },
            "ftc": {
                "type": "compare",
                "title": "Testimonials and the FTC",
                "left": {"title": "Not allowed", "items": ["Actors presented as customers", "Gift card only for 5-star praise", "Cutting answers to change meaning", "Staff or relatives, undisclosed", "Best-case result shown as normal"]},
                "right": {"title": "Fine to do", "items": ["Real customers, real words", "Thank-you perk, clearly disclosed", "Trimming for length and filler", "Staff or family, with disclosure", "Typical results stated plainly"]},
                "alt": "What the FTC allows and bans for customer video testimonials used by Houston and The Woodlands businesses",
                "caption": f"Based on {SRC['ftc255']} and the 2024 reviews and testimonials rule.",
            },
            "where": {
                "type": "bars",
                "title": "Cut lengths by placement",
                "sub": "Seconds, from one interview",
                "items": [["Meta and TikTok ads", 15, "15 sec"], ["Google Business Profile", 30, "≤30 sec"], ["Instagram Reels", 30, "30 sec"], ["Website service page", 60, "60 sec"], ["Sales follow-up text", 60, "60 sec"], ["YouTube, full story", 120, "2 min"]],
                "highlight": [1],
                "note": "Google’s 30-second cap is from its guidelines; other lengths are our defaults",
                "alt": "Bar chart of video testimonial lengths by placement for Houston and The Woodlands businesses, from ads to YouTube",
                "caption": "One 4-minute interview can feed six placements. Plan the cuts before you film.",
            },
        },
    },
    # ------------------------------------------------------------------ post 2: negative reviews
    {
        "slug": "how-to-respond-to-negative-reviews",
        "title": "How to Respond to Negative Reviews (12 Templates)",
        "seo_title": "How to Respond to Negative Reviews (12 Templates)",
        "desc": "12 reply templates for negative Google reviews: fair complaints, fake reviews, unknown customers, patients and rants, plus Google’s rules for flagging them.",
        "category": "Local marketing",
        "icons": ["Google Business Profile", "Google", "Yelp"],
        "art": "b2",
        "hero": "stars",
        "hero_alt": "Illustration of review stars for a guide to responding to negative reviews for Houston and The Woodlands businesses",
        "related": ["complete-guide-google-reviews", "why-are-my-google-reviews-disappearing", "fake-reviews-rule-local-businesses"],
        "sections": [
            (None, f"""<p>Our verdict, up front: reply to every negative review, publicly, within a day or two, in four sentences or fewer, and write it for the next customer reading it rather than the person who left it. Don’t argue facts in public, never reveal private details, and take the fix offline with a name and a direct number.</p>
<p>That’s the whole philosophy. The hard part is the wording at 10 p.m. when a one-star review just called your crew lazy and you know it isn’t true. So this page is a template library. Find your situation, copy the reply, change the brackets, and post it after you’ve calmed down.</p>
<p>It’s written for Houston and The Woodlands owners on Google, but the templates work on Yelp, Facebook and Nextdoor too. For getting more reviews in the first place, see our {L('/blog/complete-guide-google-reviews/', 'complete guide to Google reviews')}.</p>
<!--fig:triage-->"""),

            ("Who are you really replying to?", f"""<p>The reviewer is mostly a lost cause. Some will update their rating after a good reply and a real fix, and Google lets them change their review after reading your response, per {SRC['greply']}. But the person you’re actually writing for is the homeowner in Spring scrolling your profile next Tuesday, comparing you to two other companies. They’re reading the one-star reviews on purpose. They want to know what happens when something goes wrong.</p>
<p>A calm, specific reply tells them. A defensive one tells them too.</p>
<!--fig:reader-->
<p>A few mechanics worth knowing. You reply from your Business Profile: select <b>Read reviews</b>, then the reply icon under the review. The reviewer gets a notification when you reply. Replies usually go through Google’s review within 10 minutes, but some take up to 30 days, according to Google. You can edit or delete a reply later from the same place, so if you posted something in anger, fix it.</p>"""),

            ("The rules every reply follows", f"""<p>Before the templates, the five rules they’re built on:</p>
<ol>
<li><b>Short.</b> Three or four sentences. Long replies read as defensive, and nobody finishes them.</li>
<li><b>No private details.</b> No job details, invoice numbers, diagnoses or anything that identifies what happened, beyond what the reviewer already posted.</li>
<li><b>A real name and a real path.</b> “Call Maria at (281) 555-0100” beats “contact us.” Use your actual manager and a number that gets answered.</li>
<li><b>No keyword stuffing.</b> “Thanks for reviewing the best AC repair in The Woodlands” on a one-star review is embarrassing, and it doesn’t help rankings.</li>
<li><b>Sleep on it if you’re angry.</b> A reply at 8 a.m. reads better than one at 11 p.m. A day’s delay costs you nothing.</li>
</ol>
<!--fig:never-->"""),

            ("Templates 1-4: the complaint is fair", f"""<p>This is the most common case and the easiest to get right. Something went wrong. Own it, say what you changed, offer to fix it.</p>
<p><b>Template 1: late, slow or no-show</b></p>
<blockquote><p>“[Name], you’re right, and I’m sorry. We told you a window and missed it, and that cost you a morning. We’ve changed how we schedule [service] so the tech calls ahead if they’re running late. I’d like to make this right: please call me directly at [number]. [Your name], [title]”</p></blockquote>
<p><b>Template 2: the work wasn’t right</b></p>
<blockquote><p>“Thank you for telling us, [Name]. This isn’t the result we want anyone to have, and we stand behind our work. I’d like to send someone back out at no charge to look at it. Please call me at [number] or reply here and I’ll reach out. [Your name]”</p></blockquote>
<p><b>Template 3: “too expensive”</b></p>
<blockquote><p>“We appreciate the feedback, [Name]. We price [service] to include [warranty / licensed techs / same-day cleanup], and we should have explained that more clearly before you said yes. If anything on the invoice didn’t match what you were quoted, I want to know: [number]. [Your name]”</p></blockquote>
<p><b>Template 4: rude staff</b></p>
<blockquote><p>“[Name], I’m sorry. That’s not how we want anyone treated, and I’ve talked with our team about it. I’d appreciate the chance to hear more directly: [number] or [email]. [Your name], owner”</p></blockquote>
<p>Notice what isn’t there: no “we’ve never had this complaint before,” no explaining the supply delay, no “per our policy.” The reader doesn’t care, and it sounds like an excuse even when it’s true.</p>"""),

            ("Can you get a negative Google review removed?", f"""<p>Only if it breaks Google’s policies. Google is blunt about this. Its help page says, “Do not report a review just because you disagree with it or dislike it,” and adds that “Google doesn’t get involved in conflict between businesses and customers,” per {SRC['greport']}. A harsh, unfair, one-sided review from a real customer stays up.</p>
<p>What does qualify, per {SRC['gpolicy']}:</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Google policy</th><th>What it looks like on your profile</th><th>Worth flagging?</th></tr></thead>
<tbody>
<tr><td>Fake engagement</td><td>Review from someone who was never a customer, or one person posting from several accounts</td><td>Yes</td></tr>
<tr><td>Conflict of interest</td><td>A competitor, or a current or former employee, reviewing you</td><td>Yes</td></tr>
<tr><td>Off-topic</td><td>Political rant, or a complaint about a different business</td><td>Yes</td></tr>
<tr><td>Harassment or hate speech</td><td>Threats, slurs, attacks on a named staff member</td><td>Yes</td></tr>
<tr><td>Personal information</td><td>Posts an employee’s phone number or home address</td><td>Yes</td></tr>
<tr><td>Profanity and obscenity</td><td>Profanity-laden rant</td><td>Often</td></tr>
<tr><td>Unfair but genuine</td><td>A real customer who exaggerates or is simply wrong</td><td>No. Reply instead.</td></tr>
</tbody></table></div>
<p>How to report one: on your Business Profile, select <b>Read reviews</b>, select the report icon next to the review, choose a reason and send it. Or use Google’s <b>Reviews Management Tool</b>, which also shows the status: “Decision pending,” “Report reviewed - no policy violation,” or “Escalated.” Evaluation typically takes several days. If Google says no, you get one appeal, and you can appeal up to 10 reviews at once.</p>
<!--fig:flagflow-->
<p>Reply publicly even while a flag is pending. If the review comes down, your reply goes with it. If it stays, your reply is already there. And if reviews are vanishing from your profile that you didn’t report, that’s a different problem; see {L('/blog/why-are-my-google-reviews-disappearing/', 'why your Google reviews are disappearing')}.</p>"""),

            ("Templates 5-6: you think it’s fake", f"""<p>Flag it, then reply as though readers might believe it. Don’t accuse anyone. The FTC’s reviews rule lets you respond publicly but bars knowingly false accusations about reviewers and unfounded legal threats meant to get a review taken down, per {SRC['ftc465']}. You may be right that it’s a competitor. You probably can’t prove it, so don’t say it.</p>
<p><b>Template 5: looks like a competitor or a bot</b></p>
<blockquote><p>“We take every review seriously, and we’ve looked for this visit in our records without finding it. We’d genuinely like to understand what happened. Please contact [name] at [number] so we can look into it. [Your name]”</p></blockquote>
<p><b>Template 6: part of a sudden wave of one-star reviews</b></p>
<blockquote><p>“We’ve received several reviews today that don’t match any customer visits, and we’ve reported them to Google. If you were a customer and had a bad experience, we want to hear from you directly: [number]. [Your name]”</p></blockquote>
<p>Sudden waves sometimes come with a demand for money to stop. Google has a separate reporting path for review extortion, linked from its reporting page. Don’t pay, and don’t engage. We wrote up the related phone scams in our post on {L('/blog/google-business-listing-scam-calls/', 'Google business listing scam calls')}.</p>"""),

            ("Templates 7-8: you have no record of the customer", f"""<p>This happens more than owners think, and it isn’t always fake. The review may be under a nickname, a spouse’s account, or about a sister location. Say you run a Katy business with locations in Cypress and Fulshear: reviews meant for one store will regularly land on another.</p>
<!--fig:map-->
<p><b>Template 7: can’t find them, assume good faith</b></p>
<blockquote><p>“Thanks for the feedback. We couldn’t match this to a visit under this name, which may just mean it was booked under someone else’s. We’d like to fix it either way. Could you call [name] at [number] with the date and address? [Your name]”</p></blockquote>
<p><b>Template 8: likely the wrong business</b></p>
<blockquote><p>“Thanks for posting. We don’t offer [service mentioned], so we think this may have been meant for another company with a similar name. If we’ve got that wrong and you were our customer, please reach me at [number]. [Your name]”</p></blockquote>
<p>Template 8 is also a reasonable case to flag as off-topic if the review clearly describes a different business.</p>"""),

            ("Templates 9-10: healthcare, legal and other private matters", f"""<p>If you run a dental practice, a clinic, a med spa, a therapy practice or a law office, the rule is absolute: confirm nothing. Don’t even confirm the reviewer was a patient or a client. In December 2022, {SRC['ocr']} announced a $23,000 settlement with a California dental practice that disclosed patients’ names, treatment and insurance details while replying to online reviews. The OCR director’s summary: “Providers cannot disclose protected health information of their patients when responding to negative online reviews.”</p>
<p><b>Template 9: healthcare</b></p>
<blockquote><p>“Thank you for your feedback. Privacy rules prevent us from discussing anyone’s care here, but we take every concern seriously. Please call our practice manager, [name], at [number] so we can talk privately. [Practice name]”</p></blockquote>
<p><b>Template 10: legal, financial or other confidential services</b></p>
<blockquote><p>“We appreciate you taking the time to write. Because of our confidentiality obligations, we can’t discuss any client matter publicly. If you’d like to talk, please contact [name] directly at [number]. [Firm name]”</p></blockquote>
<p>Use these word for word even when the review is wildly unfair. The reader sees a professional who protects privacy, which is exactly what they want from a dentist in Sugar Land or a CPA in The Woodlands. More on healthcare marketing rules in our {L('/blog/medical-practice-marketing-houston/', 'medical practice marketing guide')}.</p>"""),

            ("Templates 11-12: the angry rant", f"""<p>All caps, profanity, “WORST COMPANY IN HOUSTON.” Flag it if it breaks the profanity or harassment policies. Then reply short and calm. The contrast does the work.</p>
<p><b>Template 11: rant with a real complaint inside</b></p>
<blockquote><p>“[Name], I can tell this was a really frustrating experience, and I’m sorry. I’d like to understand what happened with [the issue they mentioned] and fix it. I’m at [number] and will make time today. [Your name], owner”</p></blockquote>
<p><b>Template 12: rant from a former employee</b></p>
<blockquote><p>“We’re sorry to read this. We take feedback about our workplace seriously and it’s been shared with our leadership team. [Business name]”</p></blockquote>
<p>Template 12 says nothing about the person, and that’s on purpose. Reviews from former employees fall under Google’s conflict-of-interest policy, so flag them too. Then leave it alone.</p>
<!--fig:clock-->"""),

            ("What should you never say in a review reply?", f"""<p>The checklist near the top covers it, but three deserve a word.</p>
<p><b>Threats of legal action.</b> Beyond looking terrible, the FTC rule bars unfounded legal threats aimed at getting reviews removed. If a review is truly defamatory, talk to a lawyer privately; don’t announce it in a reply. Contract clauses that ban customers from reviewing you are also void under federal law; see {SRC['crfa']}.</p>
<p><b>Offers made in public.</b> “We’ll refund you if you take this down” reads like a bribe. Make the offer privately, and never make it conditional on changing the review. Paying for a better review, even with a refund, is exactly what the FTC rule targets. Our post on the {L('/blog/fake-reviews-rule-local-businesses/', 'FTC fake reviews rule')} has the details.</p>
<p><b>Anything about the customer.</b> “You didn’t pay your invoice.” “You were rude to our tech.” Even when it’s true, it reads badly, and you may be disclosing something you shouldn’t.</p>"""),

            ("Turn the reviews into a system", f"""<p>Replying well is damage control. The real fix is volume: a steady flow of recent positive reviews makes the occasional one-star a footnote. A profile with 300 reviews and a 4.7 average shrugs off a bad week. A profile with 22 reviews doesn’t. Review count, recency and replies all feed how you show up in the Map Pack, which we cover in {L('/blog/rank-in-google-map-pack-houston/', 'how to rank in the Google Map Pack in Houston')}.</p>
<p>Some practical habits:</p>
<ul>
<li>Turn on review notifications in your Business Profile so a one-star doesn’t sit unanswered for two weeks.</li>
<li>Give one person ownership of replies, with these templates saved where they can find them.</li>
<li>Reply to positive reviews too, briefly and in your own words.</li>
<li>Look for patterns monthly. Three reviews mentioning the same scheduling problem is an operations issue, not a marketing one.</li>
</ul>
<!--fig:pattern-->
<p>Our {L('/services/search-marketing/', 'local search team')} handles review response and Business Profile management for Houston-area businesses. If a run of bad reviews is costing you calls and you want a senior strategist to build a plan for the profile, the replies and the review flow behind it, <a href="/contact/">get in touch</a>.</p>"""),
        ],
        "faq": [
            ("Should I respond to a one-star review with no text?",
             "Yes, briefly. A star-only review has nothing to address, so keep it to two sentences: thank them, say you’d like to hear what went wrong, and give a direct number or email. It shows readers you pay attention. If you can’t match the rating to any customer, flag it to Google, though star-only reviews from real accounts are rarely removed."),
            ("How long does Google take to remove a reported review?",
             "Google says review evaluation typically takes several days. You can check the status in the Reviews Management Tool, which shows decision pending, no policy violation, or escalated. If Google decides the review doesn’t break its policies, you can submit a one-time appeal for that review, and you can appeal up to ten reviews at a time. Reporting the same review repeatedly doesn’t speed it up."),
            ("Can I sue someone for a fake Google review in Texas?",
             "Defamation claims over reviews are possible, but they are expensive, slow, and can draw more attention to the review. Talk to a Texas attorney privately before doing anything, and never threaten legal action in a public reply. The FTC’s reviews rule bars unfounded legal threats meant to get reviews removed, so any threat needs a real legal basis behind it."),
            ("Should I offer a refund in my reply to a bad review?",
             "Don’t make the offer in public. Say you want to make it right and give a direct contact, then discuss a refund or redo privately. Never tie a refund to the customer changing or deleting the review. Offering something of value in exchange for a better review is the kind of conditional incentive the FTC’s consumer reviews rule prohibits."),
            ("Does replying to Google reviews help my ranking?",
             "Google lists responding to reviews among the ways to improve your local presence, and replies show readers you are active. The bigger ranking factors are the number, recency and rating of your reviews, plus relevance and distance. Replies are still worth doing because they affect whether someone who finds your profile actually calls you."),
        ],
        "figures": {
            "triage": {
                "type": "steps",
                "title": "Which template do you need?",
                "sub": "Work down the list and stop at the first yes",
                "steps": [["Patient or client matter?", "Use templates 9-10. Confirm nothing."], ["Breaks a Google policy?", "Flag it, then use 5-6 or 11-12."], ["No record of them?", "Use templates 7-8."], ["Fair complaint?", "Use templates 1-4 and fix the problem."], ["Unfair but real?", "Use 1-4 anyway. Readers can tell."]],
                "alt": "Decision steps for choosing a negative review reply template for Houston and The Woodlands businesses",
                "caption": "Privacy comes first because a bad reply there can cost real money, not just stars.",
            },
            "reader": {
                "type": "compare",
                "title": "Same review, two replies",
                "left": {"title": "Written for the reviewer", "items": ["Disputes the timeline point by point", "Mentions their unpaid invoice", "“We’ve never had a complaint before”", "Three paragraphs long", "Signed “Management”"]},
                "right": {"title": "Written for the next buyer", "items": ["Apologizes for the missed window", "Says what changed in scheduling", "Offers a direct fix by phone", "Four sentences", "Signed by the owner, by name"]},
                "alt": "Comparison of a defensive and a customer-focused negative review reply for Houston and The Woodlands businesses",
                "caption": "The person reading the right-hand reply is deciding whether to call you. Write for them.",
            },
            "never": {
                "type": "checklist",
                "title": "Never put these in a reply",
                "sub": "Each one has backfired on someone",
                "items": ["Patient, client or job details", "The customer’s invoice or payment history", "Accusations that the reviewer is a competitor", "Threats of a lawsuit", "Public offers tied to removing the review", "Keyword-stuffed city and service names", "Copy-pasted replies on every review", "Anything typed while you’re angry"],
                "alt": "Checklist of what never to say when responding to negative reviews for Houston and The Woodlands businesses",
                "caption": "The first five can create legal trouble. The last three just make you look bad.",
            },
            "flagflow": {
                "type": "funnel",
                "title": "Reporting a review to Google",
                "stages": [["Report: Read reviews", "Pick a policy reason"], ["Decision pending", "Typically several days"], ["Removed or not", "Check the tool"], ["One-time appeal", "Up to 10 at once"], ["Final decision", "By email"]],
                "note": f"Source: Google Business Profile help",
                "alt": "Funnel of Google’s review reporting and appeal process for Houston and The Woodlands business owners",
                "caption": "One appeal per review. Spend it on reviews that clearly break a named policy.",
            },
            "clock": {
                "type": "stats",
                "title": "Google’s timing, in numbers",
                "stats": [["10 min", "Usual time for a reply to post"], ["30 days", "Longest a reply can take"], ["1", "Appeals per reported review"], ["10", "Reviews you can appeal at once"]],
                "note": "Source: Google Business Profile help pages",
                "alt": "Google review reply and appeal timing figures for Houston and The Woodlands business owners",
                "caption": "If your reply hasn’t appeared after a day, don’t post it again. Duplicates just add to the queue.",
            },
            "pattern": {
                "type": "bars",
                "title": "Sort a year of complaints by cause",
                "sub": "Example: one-star reviews for a home service company",
                "items": [["Late or missed appointment", 9, "9"], ["Price higher than expected", 6, "6"], ["Work needed a return trip", 4, "4"], ["Rude or unclear staff", 3, "3"], ["Not our customer or fake", 2, "2"]],
                "highlight": [0],
                "note": "Illustrative example",
                "alt": "Bar chart sorting negative reviews by cause for a Houston and The Woodlands home service company",
                "caption": "When one cause leads by this much, fixing scheduling does more than any reply template.",
            },
            "map": {
                "type": "map",
                "title": "Multi-location mix-ups",
                "sub": "Where reviews often land on the wrong profile",
                "highlight": ["Katy", "Cypress", "Fulshear", "The Woodlands", "Spring", "Sugar Land"],
                "alt": "Map of Greater Houston showing Katy, Cypress, Fulshear, The Woodlands, Spring and Sugar Land, where multi-location businesses get misplaced reviews",
                "caption": "Similar names in nearby suburbs are the usual cause of no-record reviews. Template 8 handles them.",
            },
        },
    },
    # ------------------------------------------------------------------ post 3: GBP photos
    {
        "slug": "google-business-profile-photos",
        "title": "Google Business Profile Photos: What to Upload and How Often",
        "seo_title": "Google Business Profile Photos: What to Upload & How Often",
        "desc": "What photos to upload to your Google Business Profile, Google’s size and format rules, cover and logo tips, the geotag myth and how to report bad photos.",
        "category": "Local marketing",
        "icons": ["Google Business Profile", "Google", "Instagram"],
        "art": "b3",
        "hero": "pins",
        "hero_alt": "Illustration of map pins for a guide to Google Business Profile photos for Houston and The Woodlands businesses",
        "related": ["google-business-profile-number-one-asset", "rank-in-google-map-pack-houston", "google-business-profile-posts-do-they-work"],
        "sections": [
            (None, f"""<p>720 by 720 pixels. That’s Google’s recommended size for a Business Profile photo, and most owners have never heard it. They upload whatever the phone produced, or a logo someone screenshotted from the website, and wonder why the profile looks worse than the competitor’s down the road.</p>
<p><b>The short answer:</b> upload real, well-lit JPG or PNG photos between 10 KB and 5 MB, at least 720 x 720 pixels: your exterior from the street, your interior, your team, your work and your products. Set a logo and a cover photo. Add a handful of new photos every month, and short videos up to 30 seconds. Skip geotagging; it doesn’t help.</p>
<p>The rest is the detail: a shot list for your type of business, the exact specs, how often to add more, and what to do when a customer posts something you hate.</p>
<!--fig:specs-->"""),

            ("Why photos matter more than you think on Google", f"""<p>On a phone, your photos are the first thing someone sees when they tap your listing in the Map Pack. Before the reviews. Before the hours. A homeowner in Kingwood comparing three fence companies looks at the photos, and if yours are a blurry logo and a stock image of a handshake, the decision is already leaning the other way.</p>
<p>We can’t give you a verified number for how much photos lift calls. The old “42% more direction requests” figure that gets passed around is no longer on Google’s help pages, so we won’t repeat it. What we can say from profiles we manage is that photos are one of the few parts of your profile you fully control, and the gap between a well-photographed profile and a neglected one is obvious at a glance. For the rest of the profile, start with our guide to why your {L('/blog/google-business-profile-number-one-asset/', 'Google Business Profile is your number one asset')}.</p>"""),

            ("What are Google’s photo requirements?", f"""<p>These come straight from {SRC['gbpmedia']}:</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Item</th><th>Google’s guideline</th><th>What we actually do</th></tr></thead>
<tbody>
<tr><td>Format</td><td>JPG or PNG</td><td>JPG for photos, PNG for the logo</td></tr>
<tr><td>File size</td><td>10 KB to 5 MB</td><td>Export around 1-3 MB</td></tr>
<tr><td>Resolution</td><td>Recommended 720 x 720 px; minimum 250 x 250 px</td><td>1,200 px or more on the short side</td></tr>
<tr><td>Quality</td><td>In focus, well lit, no significant alterations or excessive filters</td><td>Phone photo, light edit, no heavy filters</td></tr>
<tr><td>Video length</td><td>Up to 30 seconds</td><td>15-30 seconds</td></tr>
<tr><td>Video file</td><td>Up to 75 MB, 720p or higher</td><td>1080p, vertical or square</td></tr>
</tbody></table></div>
<p>Two more rules from Google’s {SRC['gphotopolicy']}: your photos are subject to the same prohibited and restricted content policies as everything else on Maps, and you’re responsible for making sure your imagery complies with the law. In practice that means no photos you don’t own the rights to, and no customers’ faces without their permission.</p>
<p>Stock photos aren’t named as banned, but they’re a bad idea. They tell the buyer nothing about you, and anyone who has seen the same smiling technician on four other Houston HVAC profiles knows it.</p>"""),

            ("Cover photo and logo", f"""<p>Set both. Google says the logo helps customers recognize your business and is highlighted on profiles that have basic information like a phone number and hours filled in. For the logo, use a square PNG with plenty of padding so it doesn’t get clipped in the circle crop.</p>
<p>The cover photo is the one you set to represent the business. Google is upfront that it may not show up as the first image; its systems sometimes choose a different photo for a given search. That’s one more reason every photo on the profile should be good enough to lead.</p>
<p>What makes a good cover: a wide, bright shot that says what you do in one look. For a restaurant on Market Street in The Woodlands, the dining room at golden hour or the signature dish. For a roofer in Conroe, a finished roof with the truck in the driveway. For a dental office in Sugar Land, the front of the building with the sign readable, so a first-time patient knows what to look for when they pull in.</p>
<!--fig:cover-->"""),

            ("The shot list by business type", f"""<p>Think in groups: exterior, interior, products, people at work, and the team. Here’s what that means for the kinds of businesses we see most around Houston and The Woodlands.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Business type</th><th>Must-have shots</th><th>Shots most skip</th></tr></thead>
<tbody>
<tr><td>Restaurant or café</td><td>Exterior with sign, dining room, 8-10 signature dishes, the bar or patio</td><td>Menu board, kids’ area, parking, private room</td></tr>
<tr><td>Home services (HVAC, plumbing, roofing)</td><td>Branded trucks, techs at work, finished jobs, team</td><td>Before-and-after pairs, the office, equipment you install</td></tr>
<tr><td>Medical or dental practice</td><td>Building with sign, entrance, waiting room, a treatment room, the team</td><td>Parking and suite number, accessibility features</td></tr>
<tr><td>Retail shop</td><td>Storefront, wide interior, best-selling products, checkout</td><td>Seasonal displays, gift wrap, curbside pickup spot</td></tr>
<tr><td>Salon, spa or fitness studio</td><td>Interior, stations or equipment, staff, results with consent</td><td>Locker rooms, class in progress, front desk</td></tr>
<tr><td>Professional services (law, CPA, insurance)</td><td>Office exterior, reception, team headshots, meeting room</td><td>The building directory, the parking garage entrance</td></tr>
</tbody></table></div>
<p>Service-area businesses that don’t have a storefront should lean hard on work photos. A pool company that serves Magnolia, Tomball and Cypress should show finished pools in those places. You can’t rank somewhere just by photographing it, but a buyer in Tomball will notice a backyard that looks like theirs.</p>
<!--fig:map-->
<p>If people appear in a photo, get their permission. That goes for customers and for staff who might leave. A team photo with someone who quit two years ago is worse than no team photo.</p>"""),

            ("How often should you add photos to Google Business Profile?", f"""<p>Google doesn’t publish a recommended frequency, and anyone who tells you “Google rewards 10 photos a week” is guessing. Our working rule, from profiles we manage: add a few new photos every month, and add more around anything that changes. New menu, renovated lobby, new truck wrap, new service line, new staff, the first cool front when patio season starts in Houston.</p>
<!--fig:cadence-->
<p>Why monthly instead of a big batch once a year? Freshness shows customers you’re open and active, and the habit means your profile always shows the current version of the business. A photo of your old storefront, or a menu with prices from 2023, causes real friction when someone shows up expecting what they saw.</p>
<p>A habit that works: every time a crew finishes a job worth showing off, the lead takes three photos and texts them to whoever runs the profile. A restaurant shoots the special every Friday. A clinic updates the team photo every January. Pair photo uploads with {L('/blog/google-business-profile-posts-do-they-work/', 'Business Profile posts')}, which can carry a photo of their own.</p>
<!--fig:checklist-->"""),

            ("Does geotagging photos help Google rankings?", f"""<p>No. This is one of the most persistent myths in local SEO, and it gets sold as a service. The idea is that adding GPS coordinates to a photo’s EXIF data before uploading tells Google where the business is and boosts rankings there.</p>
<p>{SRC['geotag']} put it to the test: geotagged images on five Business Profiles had no measurable impact on local pack rankings, and geotags on website photos didn’t move organic or local rankings either. The bigger point: Google Business Profile stripped the geotags off the photos after upload. You can’t send a signal Google throws away.</p>
<!--fig:myth-->
<p>What actually moves Map Pack rankings is relevance, distance and prominence: your categories, your reviews, your website, links and the profile details. We cover those in our post on {L('/blog/rank-in-google-map-pack-houston/', 'ranking in the Google Map Pack in Houston')}. If someone is selling you geotagging, ask what else on their list is in the same category.</p>"""),

            ("Video on your Business Profile", f"""<p>Videos can be up to 30 seconds and 75 MB, at 720p or higher, per Google. Short and simple is fine: a 20-second walk from the front door to the dining room, a tech explaining a repair, a quick before-and-after of a lawn. Shoot it on a phone, vertical, with steady hands or a small gimbal.</p>
<p>Customer video testimonials are some of the best things to put here; our post on {L('/blog/how-to-get-video-testimonials/', 'how to get video testimonials')} covers the ask and the permission. And if Google ever asks you to verify your business by video, that’s a different process with its own rules; see our guide to {L('/blog/google-business-profile-video-verification/', 'Google Business Profile video verification')}.</p>"""),

            ("Customers posted bad photos. Now what?", f"""<p>Anyone can add photos to your profile, and you can’t stop it, according to {SRC['gupdates']}. Customers can also post “photo updates” with text from the Google Maps app, which show up in your Photos tab. Most are fine. Some are a dark, blurry shot of your parking lot, a picture of a different business, or a photo that shows an employee’s face or a customer’s license plate.</p>
<p>You can’t delete a customer’s photo yourself. You can report it. On Google Search, go to your Business Profile, select <b>Photos</b>, then <b>View all photos</b>, open the photo and select <b>Report a problem</b>. In the Google Maps app, tap <b>Business</b>, then <b>See Business Profile</b>, then <b>Photos</b>, open it, tap <b>More</b> and <b>Report</b>. Pick a reason, such as privacy concern, not a photo of the place, spam or personal information, per {SRC['greportphoto']}.</p>
<!--fig:report-->
<p>Google says review can take several business days and that sending several requests for the same photo can slow things down. So report once and wait.</p>
<p>A photo that’s simply unflattering but accurate (your dining room on a slow Tuesday, your truck with dust on it after a job in Montgomery County) probably won’t come down. The fix there is volume: upload enough good, recent photos that one bad customer photo is buried. The same logic applies to reviews, which we cover in our posts on {L('/blog/complete-guide-google-reviews/', 'Google reviews')} and {L('/blog/how-to-respond-to-negative-reviews/', 'responding to negative reviews')}.</p>"""),

            ("A first-month photo plan for a thin profile", f"""<p>If your profile has a logo and four old photos, don’t try to fix it in one afternoon. Spread it over four weeks so the work actually gets done and the profile keeps changing.</p>
<ul>
<li><b>Week 1: the basics.</b> Replace the logo with a clean square PNG. Shoot the exterior from the street and from the parking lot, in daylight, with the sign readable. Set a cover photo. Delete any of your own uploads that show the old storefront, old prices or people who no longer work there.</li>
<li><b>Week 2: inside and team.</b> A wide interior shot, two or three detail shots, and a team photo. For home service companies, the trucks lined up and a tech in uniform at a job.</li>
<li><b>Week 3: the work.</b> Your best five jobs, dishes or products. Before-and-after pairs if you do visible work. Write a one-line caption in your notes for each so you can reuse them in posts.</li>
<li><b>Week 4: video and habit.</b> One 20-second walkthrough or tech explainer. Then pick the person who owns photos going forward and put the monthly upload on their calendar.</li>
</ul>
<p>Houston weather gives you extra reasons to post. After a freeze or a storm, photos of your crew out working (with permission from the homeowner) show you’re open and busy when people are searching. After a renovation or a hurricane repair to your own building, replace the old exterior shots right away so nobody drives past you on I-45 looking for a building that no longer looks that way.</p>"""),

            ("Should you hire a photographer?", f"""<p>For your cover, logo and team photo, often yes. A half-day shoot gives you enough for the profile, your website and a year of social posts. For the ongoing monthly photos, a phone and a habit beat a photographer you book once a year.</p>
<p>Basic phone rules: wipe the lens, shoot in daylight or open shade (not under a Houston noon sun), turn off the flash, hold it level, and take ten so you can keep two. Skip filters. Google’s guidelines specifically discourage significant alterations and excessive filters.</p>
<p>Our {L('/services/creative-branding/', 'creative team')} shoots and edits for Houston and The Woodlands businesses, and our {L('/services/search-marketing/', 'local search team')} keeps profiles current. If your profile looks thin next to the competitor who keeps beating you in the Map Pack, tell us about your business and a senior strategist will put together a plan for the photos and everything around them. <a href="/contact/">Get in touch</a>.</p>"""),
        ],
        "faq": [
            ("What size should Google Business Profile photos be?",
             "Google recommends 720 by 720 pixels, with a minimum of 250 by 250 pixels. Files should be JPG or PNG and between 10 KB and 5 MB. We export at 1,200 pixels or more on the short side, around one to three megabytes, which stays well inside the limit and still looks sharp on large phone screens. Keep photos in focus, well lit, and free of heavy filters."),
            ("Why is Google showing a different photo than my cover photo?",
             "Google says the cover photo you set may not show up as the first image on your profile. Its systems can choose a different photo depending on the search. You can’t force a specific image to lead, so the practical fix is making sure every photo on the profile is good enough to be the first thing a customer sees, and removing or replacing weak ones you uploaded."),
            ("Can I delete photos customers post on my Google Business Profile?",
             "No. Business owners can delete photos they uploaded themselves, but customer photos can only be reported. Open the photo from your profile, choose Report a problem, and pick a reason such as privacy concern, spam, or not a photo of the place. Google reviews the request, which can take several business days, and decides whether to remove it."),
            ("Should I use stock photos on my Google Business Profile?",
             "We advise against it. Google’s guidelines call for photos that represent your business, and stock images tell a customer nothing about your actual location, team or work. Buyers often recognize the same stock images on other profiles. A plain, well-lit phone photo of your real storefront, truck or team does more than a polished image of strangers."),
            ("Do Google Business Profile videos help?",
             "They give customers a quick, honest look at your place or work, which helps them decide to call or visit. Google allows videos up to 30 seconds and 75 MB at 720p or higher. Good candidates are a short walkthrough of your space, a technician explaining a repair, or a customer testimonial filmed with their written permission. Keep them simple and shoot vertically on a phone."),
        ],
        "figures": {
            "specs": {
                "type": "stats",
                "title": "Google’s photo and video specs",
                "stats": [["720 px", "Recommended width and height"], ["5 MB", "Largest photo file (10 KB min)"], ["30 sec", "Longest video"], ["75 MB", "Largest video file, 720p+"]],
                "note": "Source: Google Business Profile help",
                "alt": "Google Business Profile photo and video size requirements for Houston and The Woodlands businesses",
                "caption": "Phone photos easily clear these. The usual problem is a logo saved too small.",
            },
            "cover": {
                "type": "compare",
                "title": "Cover photo: weak vs. strong",
                "left": {"title": "Weak cover", "items": ["Logo on a white background", "Stock image of a handshake", "Dark interior at night", "Building from across the parking lot", "Shot from three years ago"]},
                "right": {"title": "Strong cover", "items": ["Wide, bright shot of the real place", "Your team, your trucks, your work", "Daylight or warm evening light", "Sign readable from the photo", "Matches what customers find today"]},
                "alt": "Comparison of weak and strong Google Business Profile cover photos for Houston and The Woodlands businesses",
                "caption": "Your logo already has its own slot. Don’t spend the cover on it.",
            },
            "map": {
                "type": "map",
                "title": "Show work where you work",
                "sub": "A service-area business photographing jobs across its area",
                "highlight": ["Magnolia", "Tomball", "Cypress", "The Woodlands", "Spring", "Conroe"],
                "alt": "Map of Greater Houston highlighting Magnolia, Tomball, Cypress, The Woodlands, Spring and Conroe for Google Business Profile job photos",
                "caption": "Photos don’t change where you rank, but a buyer in Tomball trusts a Tomball backyard.",
            },
            "cadence": {
                "type": "bars",
                "title": "Suggested new photos per month",
                "sub": "Our working targets by business type",
                "items": [["Restaurant or café", 8, "8+"], ["Home services", 6, "6"], ["Retail shop", 6, "6"], ["Salon, spa or studio", 4, "4"], ["Medical or dental", 2, "2-3"], ["Professional services", 2, "2"]],
                "highlight": [0],
                "note": "Our experience, not a Google guideline",
                "alt": "Bar chart of suggested monthly Google Business Profile photo uploads by business type in Houston and The Woodlands",
                "caption": "Businesses whose product changes weekly, like menus and jobs, have the most to show.",
            },
            "checklist": {
                "type": "checklist",
                "title": "Before you hit upload",
                "sub": "Ten seconds per photo",
                "items": ["In focus and well lit", "No heavy filters or text overlays", "At least 720 x 720 pixels", "JPG or PNG under 5 MB", "No faces without permission", "No license plates or addresses", "Shows the business as it is today", "Not a duplicate of one already there"],
                "alt": "Pre-upload checklist for Google Business Profile photos for Houston and The Woodlands businesses",
                "caption": "Text overlays aren’t named in Google’s rules, but a photo of a coupon isn’t a photo of your business.",
            },
            "myth": {
                "type": "compare",
                "title": "Geotagging: the pitch vs. the test",
                "left": {"title": "What gets sold", "items": ["GPS data boosts local rank", "Tag photos for each suburb", "Upload weekly geotagged batches", "Works for service-area businesses", "Worth a monthly fee"]},
                "right": {"title": "What the test found", "items": ["No measurable ranking change", "Google stripped the tags on upload", "Website photo tags didn’t help either", "No traffic increase", "Spend the time on reviews instead"]},
                "alt": "Comparison of geotagging myths and Sterling Sky test results for Google Business Profile photos in Houston and The Woodlands",
                "caption": f"Results from {SRC['geotag']}.",
            },
            "report": {
                "type": "steps",
                "title": "Reporting a customer photo",
                "sub": "On Google Search, from your profile",
                "steps": [["Open Photos", "Business Profile, then View all photos."], ["Open the photo", "Find the one you want removed."], ["Report a problem", "Bottom right of the photo."], ["Pick a reason", "Privacy, spam, not the place, personal info."], ["Wait", "Several business days. Don’t resubmit."]],
                "alt": "Steps to report an inappropriate customer photo on a Google Business Profile for Houston and The Woodlands businesses",
                "caption": "Reporting once and waiting gets a faster answer than reporting five times.",
            },
        },
    },
]
