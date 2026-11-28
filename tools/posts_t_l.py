"""Refresh batch (module t_l): three existing thin posts on words and identity, rewritten in place, same slugs.

The three posts are related, so each targets a different search intent:
1. brand-voice-sound-like-you: "how to define brand voice / brand voice guide template / examples" (worksheet:
   build a one-page voice guide, then apply it channel by channel, including review replies and AI tools).
2. website-copy-that-sells: "how to write website copy that sells" (page-by-page formulas for a local service
   business: homepage, service pages, about, contact, buttons, with before/after rewrites).
3. how-to-rebrand-without-losing-customers: "how to rebrand / change business name without losing customers"
   (rollout checklist and timeline: equity audit, Texas filings, Google Business Profile, redirects, signs, launch).

Research:
- Nielsen Norman Group, Kate Moran, "The Four Dimensions of Tone of Voice" (July 17, 2016; reviewed Aug 16, 2023):
  formal/casual, serious/funny, respectful/irreverent, matter-of-fact/enthusiastic; built from 37 tone words.
- NN/g, Kate Moran, "The Impact of Tone of Voice on Users' Brand Perception" (Aug 7, 2016; reviewed Jan 30, 2024):
  trustworthiness explained 52% of variability in desirability, friendliness about 8% more; casual, conversational,
  moderately enthusiastic tones did best; the playful insurance sample was friendlier but less trustworthy.
- NN/g, Jakob Nielsen, "How Little Do Users Read?" (May 5, 2008): at most 28% of words, more likely about 20%.
- NN/g, "Concise, Scannable, and Objective: How to Write for the Web" (1997 studies): concise 58%, scannable 47%,
  objective 27%, combined 124% better usability than the promotional control.
- Google Search Central, guidance on using generative AI content (last updated Oct 1, 2026): allowed, but scaled
  low-value pages risk the scaled content abuse policy; fact-check and review all AI output including titles,
  meta descriptions, structured data and alt text.
- Google Search Central, title links documentation (sources Google uses; unique, descriptive, concise, no stuffing).
- Google Business Profile Help, Manage customer reviews: replies appear as from the business, reviewer is notified
  and may change the review, replies reviewed against content policies.
- Google Maps prohibited content policy (no incentives for reviews, no selective solicitation).
- FTC press release, Aug 14, 2024: final rule banning fake reviews and testimonials, including AI-generated ones;
  insider reviews must disclose; review suppression banned; civil penalties for knowing violations.
- Census QuickFacts (via our Hispanic marketing post's source): 45.0% of Harris County residents age 5+ speak a
  language other than English at home.
- Texas Secretary of State, Form 424 instructions: certificate of amendment filing fee $150 (LLC and for-profit corp).
- Texas SOS Form 503 instructions: assumed name certificate $25, up to ten years (as used in our branding cost post).
- IRS, Business name change: sole props write to IRS; corporations and partnerships check the name change box on
  the current return or write; a name change alone doesn't automatically require a new EIN (see Pub 1635).
- USPTO summary of 2025 trademark fee changes ($350 per class base application, effective Jan 18, 2025).
- Google Business Profile guidelines: name must reflect real-world name and signage; minor name changes where proper
  nouns, services and category stay the same can be a rebrand; otherwise treated as a new business (close old
  profile, create new). Verification help: don't edit name, address or category while a postcard code is pending.
- Google Search Console Change of Address tool: keep redirects at least 180 days (longer if traffic remains), keep
  the old domain registered at least a year, notice shows for 180 days, must own both properties.
- Packaging Strategies on Tropicana (Jan 2009 redesign; sales down 20% in two months; reverted, announced Feb 23).
- NPR, Oct 12, 2010: Gap dropped its new logo after about a week of backlash.
Blocked during research (left out): Census QuickFacts direct fetch, Mailchimp style guide, GOV.UK writing guide.
"""

A = lambda url, name: f'<a href="{url}" target="_blank" rel="noopener">{name}</a>'  # noqa: E731

SRC = {
    # voice
    "nn_dims": A("https://www.nngroup.com/articles/tone-of-voice-dimensions/", "Nielsen Norman Group’s four dimensions of tone"),
    "nn_tone": A("https://www.nngroup.com/articles/tone-voice-users/", "a Nielsen Norman Group study on tone and brand perception"),
    "gai": A("https://developers.google.com/search/docs/fundamentals/using-gen-ai-content", "Google’s guidance on generative AI content"),
    "greviews": A("https://support.google.com/business/answer/3474050?hl=en", "Google’s help page on managing reviews"),
    "gpol": A("https://support.google.com/contributionpolicy/answer/7400114?hl=en", "Google’s prohibited content policy"),
    "census": A("https://www.census.gov/quickfacts/fact/table/harriscountytexas,montgomerycountytexas,houstoncitytexas/PST045224", "Census QuickFacts"),
    # copy
    "nn_read": A("https://www.nngroup.com/articles/how-little-do-users-read/", "Jakob Nielsen’s analysis of how little people read"),
    "nn_csw": A("https://www.nngroup.com/articles/concise-scannable-and-objective-how-to-write-for-the-web/", "Nielsen Norman Group’s writing-for-the-web studies"),
    "title": A("https://developers.google.com/search/docs/appearance/title-link", "Google’s title link documentation"),
    "ftc": A("https://www.ftc.gov/news-events/news/press-releases/2024/08/federal-trade-commission-announces-final-rule-banning-fake-reviews-testimonials", "the FTC’s 2024 rule on reviews and testimonials"),
    # rebrand
    "sos424": A("https://www.sos.texas.gov/corp/instructions/424.shtml", "the Secretary of State’s Form 424 instructions"),
    "sos503": A("https://www.sos.texas.gov/corp/instructions/503.shtml", "Form 503"),
    "irs": A("https://www.irs.gov/businesses/small-businesses-self-employed/business-name-change", "the IRS business name change page"),
    "uspto": A("https://www.uspto.gov/trademarks/fees-payment-information/summary-2025-trademark-fee-changes", "the USPTO’s 2025 fee summary"),
    "gbpname": A("https://support.google.com/business/answer/3038177?hl=en", "Google’s guidelines for representing your business"),
    "gverify": A("https://support.google.com/business/answer/7107242?hl=en", "Google’s verification help"),
    "coa": A("https://support.google.com/webmasters/answer/9370220?hl=en", "Search Console’s Change of Address tool"),
    "trop": A("https://www.packagingstrategies.com/articles/91264-managing-risk-in-a-package-redesign-what-can-we-learn-from-tropicana", "Packaging Strategies"),
    "gap": A("https://www.npr.org/2010/10/12/130505526/gap-drops-new-logo-back-to-white-on-navy-blue", "NPR"),
}

VOICE = "/blog/brand-voice-sound-like-you/"
COPY = "/blog/website-copy-that-sells/"
REBRAND = "/blog/how-to-rebrand-without-losing-customers/"
L = lambda href, text: f'<a href="{href}">{text}</a>'  # noqa: E731

POSTS = [
    # ------------------------------------------------------------------ post 1: brand voice
    {
        "slug": "brand-voice-sound-like-you",
        "date": "2025-10-09",
        "modified": "2026-11-28",
        "title": "Brand Voice: How to Sound Like You Everywhere (a One-Page Guide for Houston Businesses)",
        "seo_title": "Brand Voice: How to Sound Like You Everywhere",
        "desc": "Build a one-page brand voice guide for your Houston or The Woodlands business: voice traits, word lists, review replies, AI prompts and a 30-day rollout.",
        "category": "Websites & branding",
        "icons": ["Google Business Profile", "Instagram", "Facebook"],
        "art": "b1",
        "hero": "speech",
        "hero_alt": "Illustration of speech bubbles for a brand voice guide for Houston and The Woodlands businesses",
        "related": ["what-is-a-brand-really", "complete-guide-google-reviews", "branding-logo-design-cost-houston"],
        "sections": [
            (None, f"""<p>Pull up four things your business wrote this month: the homepage, your last Facebook post, a reply to a Google review, and the text your scheduling software sends after a booking. Read them in a row.</p>
<p>For most small companies around Houston, that’s four different people talking. The homepage was written by a web designer in 2021 and says “solutions.” The Facebook post was written by whoever had a minute. The review reply was typed by the owner at 11 p.m. after a bad day. The text message was never written by anyone; it’s the software default.</p>
<p>None of them are wrong, exactly. They just don’t add up to one business a customer can recognize, and recognition is most of what a small brand has going for it.</p>
<p>This guide is the practical version: a one-page voice guide you can build in an afternoon, then the channel-by-channel rules for keeping it. It’s for owners and small teams in The Woodlands, Spring, Conroe, Katy and the rest of Greater Houston who write their own stuff or hand it to someone who does.</p>"""),

            ("What is brand voice, and how do you define yours?", f"""<p><b>The short answer:</b> brand voice is the consistent personality in everything your business writes and says. You define it by collecting how you already talk to good customers, picking three traits, writing each as “this, not that,” and listing words you use and avoid. Fit it on one page so anyone writing for you can follow it.</p>
<p>Voice stays the same. Tone changes with the moment. Your voice might be plain-spoken and a little dry, and that holds when you’re announcing a new location and when you’re apologizing for a missed appointment. The tone shifts: lighter in the announcement, more serious in the apology. Same person, different day.</p>
<p>{SRC['nn_dims']} is the most useful way we know to make that concrete. Kate Moran’s team started from 37 tone words used on websites and boiled them down to four dials: formal vs. casual, serious vs. funny, respectful vs. irreverent, and matter-of-fact vs. enthusiastic. Every brand sits somewhere on each one.</p>
<!--fig:dials-->
<p>Set the dials before you pick adjectives. “Friendly” means something different to a pediatric dentist in Sugar Land than it does to a bar on Market Street, and the dials force you to say how friendly.</p>"""),

            ("Why voice matters more for a local business than a national one", f"""<p>A national brand can buy recognition with a TV budget. A roofer in Tomball buys it one estimate at a time, and the words on that estimate, the voicemail and the review replies are most of the brand.</p>
<p>There’s research on what the right voice buys you. In {SRC['nn_tone']}, people rated the same site content written in different tones. Trustworthiness explained 52% of the variation in how desirable people found a brand, and friendliness added only about 8% more. Casual, conversational, moderately enthusiastic copy did best. The playful version of an insurance site came across friendlier but less trustworthy, and it didn’t make anyone likelier to recommend it.</p>
<!--fig:nn-->
<p>That matches what we see writing for service businesses. Customers calling a plumber at 7 p.m. with water on the floor aren’t looking for a personality. They want to feel the person on the other end knows what they’re doing and won’t gouge them. A voice that sounds competent and human wins that call. Jokes can come later, once you’ve earned them.</p>
<p>Voice also does quiet work in search. When your site, profile and replies all describe your work the same way, in the words customers use, Google and AI assistants get a consistent picture of what you do and where. More on that in our {L('/blog/show-up-in-chatgpt-ai-search-aeo/', 'guide to showing up in ChatGPT and AI search')}.</p>"""),

            ("Build your one-page voice guide in an afternoon", f"""<p>Skip the brand workshop with sticky notes. You already have a voice; it’s just scattered. The job is to find it and write it down.</p>
<!--fig:build-->
<p><b>1. Collect 20 real samples.</b> Your best five Google reviews, the replies you’re proudest of, a few emails that got a great response, your most-liked social posts, and the part of the website you’d actually say out loud. Mark the lines that sound like you on a good day.</p>
<p><b>2. Record yourself explaining the job.</b> Have someone ask you, on a phone recording, “What do you do, and why should I hire you over the other guy?” Then “How much does it usually cost?” Transcribe it (any phone does this now). The way you answer a customer out loud is closer to your real voice than anything on your website.</p>
<p><b>3. Pick three traits, each with a “not.”</b> One-word traits are useless on their own, because everybody picks “friendly, professional, trustworthy.” The “not” is what makes a trait usable.</p>
<div class="bp-tbl"><table>
<thead><tr><th>Trait</th><th>Means</th><th>Doesn’t mean</th><th>Sounds like</th></tr></thead>
<tbody>
<tr><td>Plain-spoken</td><td>Short sentences, everyday words, prices in numbers</td><td>Dumbed down or sloppy</td><td>“Most water heater swaps take about three hours.”</td></tr>
<tr><td>Warm</td><td>We talk to people, use names, say thanks like we mean it</td><td>Gushing, exclamation points everywhere</td><td>“Thanks for having us out, Maria. Call if that breaker trips again.”</td></tr>
<tr><td>Confident</td><td>We give a recommendation and the reason for it</td><td>Pushy, or trashing competitors</td><td>“We’d repair this one. Replacing it now would be selling you something you don’t need.”</td></tr>
<tr><td>Local</td><td>We name the towns, roads and weather we deal with</td><td>Cowboy clichés or Texas flags on everything</td><td>“After last week’s freeze we’re booked two days out in Magnolia and Montgomery.”</td></tr>
</tbody></table></div>
<p><b>4. Write the word list.</b> The words you use and the ones you don’t. This is the most-used part of any voice guide we’ve written, because it’s the part a new hire can actually check.</p>
<!--fig:words-->
<p><b>5. Rewrite five real things.</b> Your homepage headline, one service page intro, your voicemail greeting, your booking confirmation text and one review reply. Put the before and after on the second page of the guide. Examples teach faster than rules.</p>
<p>That’s it. Traits, dials, word list and five examples fit on a page and a half. Anything longer won’t get read by the person you hire next summer.</p>"""),

            ("Sounding local in Houston and The Woodlands without the clichés", f"""<p>Local voice is mostly specifics. Customers here notice when you get the geography right, and they notice faster when you get it wrong.</p>
<!--fig:local-->
<ul>
<li><b>Say the town your customer says.</b> Somebody in Shenandoah or Oak Ridge North often just says “The Woodlands,” and someone off FM 1960 might say Spring, Cypress or “Champions.” Write the names your customers actually use rather than “the North Houston area.”</li>
<li><b>Name roads and landmarks as directions.</b> “Just off I-45 at Research Forest” or “two lights past the Grand Parkway on 249” is how people here give directions. It’s also useful information.</li>
<li><b>Talk about the weather we actually have.</b> Heat that kills AC units in August, clay soil that moves slabs, hurricane prep, the occasional hard freeze. Writing about these in your own words sounds local without trying.</li>
<li><b>Go easy on the Texas costume.</b> “Howdy, y’all” and boots in the logo read as a tourist’s idea of Texas to a lot of Houstonians, many of whom moved here from somewhere else.</li>
</ul>
<p>Language is part of voice too. Per {SRC['census']}, 45.0% of Harris County residents age 5 and up speak a language other than English at home. If you serve Spanish-speaking customers, your Spanish voice needs its own word list written by someone fluent, not a machine translation of the English one. A warm, plain English line can come out stiff and formal in a literal translation. Our post on {L('/blog/hispanic-marketing-houston-spanish-ads-seo/', 'Spanish-language marketing in Houston')} goes into how to staff and write for that properly.</p>"""),

            ("How should brand voice change from channel to channel?", f"""<p>The voice holds. The tone dials move a notch or two depending on where the customer is and how they feel when they read it.</p>
<div class="bp-tbl"><table>
<thead><tr><th>Channel</th><th>Customer’s state of mind</th><th>Tone shift</th><th>Watch out for</th></tr></thead>
<tbody>
<tr><td>Website service pages</td><td>Comparing you to two others</td><td>Matter-of-fact, specific, prices and process</td><td>Agency filler like “quality solutions”</td></tr>
<tr><td>Google Business Profile posts</td><td>Scrolling past on Maps</td><td>Short and concrete: an offer, a date, a photo caption</td><td>Hashtags and emoji strings that look like spam</td></tr>
<tr><td>Review replies</td><td>Public, read mostly by future customers</td><td>Warm, brief, more serious on complaints</td><td>Arguing, or pasting the same reply on every review</td></tr>
<tr><td>Instagram and Facebook</td><td>Relaxed, not shopping yet</td><td>The most casual and the most fun you’ll get</td><td>Trends that don’t fit you</td></tr>
<tr><td>Email</td><td>Has bought before or asked for info</td><td>Personal, from a named person</td><td>“Dear Valued Customer”</td></tr>
<tr><td>Texts and automated messages</td><td>Busy, glancing at a phone</td><td>Shortest of all, names and times</td><td>Software defaults nobody rewrote</td></tr>
<tr><td>Phone and voicemail</td><td>Often stressed or in a hurry</td><td>Calm and quick, the business name first</td><td>Long menus, “your call is important to us”</td></tr>
</tbody></table></div>
<p>Two of those rows get ignored more than the rest. Automated messages are usually the words customers read most often, and nobody at the company wrote them. Log into your booking, invoicing and review-request tools this week and rewrite every template. And voicemail is brand voice nobody thinks of as writing. Thirty seconds of a tired owner reading a script is a first impression.</p>"""),

            ("Review replies are your voice in public", f"""<p>Per {SRC['greviews']}, replies show up as coming from the business, the reviewer gets notified, and they can still change their review afterward. That last part matters. A good reply to a three-star review sometimes turns it into a five.</p>
<p>The people who read your replies most are future customers deciding whether to call you. Write for them.</p>
<!--fig:reply-->
<p>A few voice rules for replies we’d put in any guide:</p>
<ul>
<li>Use the reviewer’s first name and one detail from their review, so it’s obviously not pasted.</li>
<li>On a complaint, thank them, own the part that’s yours, and move the details offline with a name and number. Two to four sentences.</li>
<li>Don’t argue the facts in public, even when you’re right. Future customers can’t tell who’s right; they only see the tone.</li>
<li>Never offer a discount or freebie in exchange for changing or leaving a review. {SRC['gpol']} bans incentives for reviews.</li>
</ul>
<p>Our {L('/blog/complete-guide-google-reviews/', 'complete guide to Google reviews')} covers asking for reviews and handling fake ones. For voice purposes, the reply is the part that’s yours to write.</p>"""),

            ("Can ChatGPT or other AI tools write in my brand voice?", f"""<p>Yes, if you give them the voice guide, and only if somebody who knows the business edits every draft.</p>
<p>A blank request like “write a Facebook post about our AC tune-up special” gets you generic copy that sounds like every other company’s generic copy. Paste in your traits with their “nots,” the word list and three of your real examples, and the drafts get much closer. The voice guide doubles as the best AI prompt you’ll ever write.</p>
<p>The editing step is where owners get burned. {SRC['gai']} (updated in October 2026) says plainly that AI output can contain inaccuracies and should be fact-checked and reviewed before publishing, including titles, meta descriptions and image alt text. It also warns that pumping out lots of pages without adding value can run into Google’s scaled content abuse policy. In our experience the bigger day-to-day risk is subtler: AI drafts invent service details, warranties and prices that sound right and aren’t yours.</p>
<p>Our rule for clients: AI can draft, a person who knows the work approves, and nothing with a price, a promise or a policy goes out unread.</p>"""),

            ("Mistakes we see in small-business brand voice", f"""<ul>
<li><b>Choosing a voice you can’t keep up.</b> A witty voice needs a witty writer every week. If that’s not you, pick plain and warm. It ages better anyway.</li>
<li><b>The voice guide lives in a PDF nobody opens.</b> Put the word list where people write: pinned in the team chat, inside your CRM’s template area, and in the AI tool’s saved instructions.</li>
<li><b>Different voices for different owners.</b> Two partners, two styles, and the customer meets whichever one answered. Agree on the page and both of you sign it.</li>
<li><b>Writing the website for competitors.</b> Industry jargon impresses other contractors. Customers in Pearland want to know if you can come Thursday.</li>
<li><b>Never rereading old stuff.</b> Service pages written five years ago are often still the most-visited pages you have. Rewrite those first. Our {L(COPY, 'guide to website copy that sells')} has the page-by-page formulas.</li>
</ul>
<p>If you’re in the middle of a bigger change, like a new name or logo, set the voice before the visuals. It’s much easier to design around a voice than to write around a logo. Our {L(REBRAND, 'rebrand rollout checklist')} covers the rest of that process.</p>"""),

            ("A 30-day plan to roll out your voice", f"""<!--fig:rollout-->
<p><b>Week 1:</b> collect samples, record the phone interview, set your dials and draft the one-pager. <b>Week 2:</b> rewrite every automated message, your voicemail and your Google Business Profile description. <b>Week 3:</b> rewrite the homepage headline and your top three service page intros. <b>Week 4:</b> share the guide with everyone who writes or answers phones, and review ten recent outputs together.</p>
<p>After that, check one channel a month. Voice drifts quietly, usually when someone new starts or a tool gets swapped out.</p>
<p>Our {L('/services/creative-branding/', 'creative and branding team')} writes voice guides and the copy that follows from them. If you want a senior strategist to look at how your business sounds today and build a plan around your goals, <a href="/contact/">get in touch</a>.</p>"""),
        ],
        "faq": [
            ("What should a brand voice guide include for a small business?",
             "Keep it to one or two pages. Include three voice traits, each written as this, not that, with an example line. Add where you sit on the four tone dials, a list of words you use and words you avoid, and five before-and-after rewrites of real copy like your homepage headline, voicemail and a review reply. A small team will actually use something that short."),
            ("What is the difference between brand voice and tone?",
             "Voice is your consistent personality, the way your business always sounds. Tone is how that voice adjusts to the situation. A plain-spoken, warm Houston HVAC company stays plain-spoken and warm everywhere, but its tone is lighter in an Instagram post about a new truck and more serious in a reply to a customer whose AC failed during a heat wave."),
            ("How do I keep my brand voice consistent when employees write social posts?",
             "Give them the one-page guide and the word list, and put both where they write, such as pinned in team chat or saved in your scheduling tool. Rewrite your post templates yourself so the defaults are already in your voice. Then review a handful of posts together each month and point to specific lines that do or don’t sound like you."),
            ("Should a business in The Woodlands sound different from one in Houston?",
             "Not really different, but local. Use the place names your customers use, such as The Woodlands, Spring or Conroe, mention roads and landmarks the way locals give directions, and write about the weather problems you actually solve. Skip Texas clichés. Customers in The Woodlands and Houston respond to specifics far more than to cowboy references."),
            ("Is it okay to use AI to write review replies in my brand voice?",
             "It can draft them, but read every reply before it posts. AI tends to produce the same polite template for every review, which looks pasted, and it can invent details. Give the tool your voice guide and a few of your best real replies, ask for two or three sentences using the reviewer’s name and one detail they mentioned, then edit."),
        ],
        "figures": {
            "dials": {
                "type": "bars",
                "title": "Setting the four tone dials",
                "sub": "Example: a family-owned HVAC company in The Woodlands (0 = left word, 100 = right word)",
                "items": [["Formal → casual", 70, "70"], ["Serious → funny", 30, "30"], ["Respectful → irreverent", 15, "15"], ["Matter-of-fact → enthusiastic", 40, "40"]],
                "highlight": [0],
                "note": "Illustrative example. Dimensions from Nielsen Norman Group.",
                "alt": "Bar chart of four tone of voice dials set for an example HVAC company in The Woodlands, Houston",
                "caption": f"The four dimensions come from {SRC['nn_dims']}. Mostly casual, mostly serious and respectful is where most service businesses land.",
            },
            "nn": {
                "type": "stats",
                "title": "What tone research found",
                "stats": [["52%", "of desirability explained by trustworthiness"], ["~8%", "more explained by friendliness"], ["4", "tone dimensions"], ["37", "tone words they started from"]],
                "note": "Source: Nielsen Norman Group (Moran, 2016)",
                "alt": "Stats from Nielsen Norman Group research on tone of voice and trust for Houston business brand voice",
                "caption": f"From {SRC['nn_tone']} and the dimensions article. Sounding trustworthy did more than sounding friendly.",
            },
            "build": {
                "type": "steps",
                "title": "Build the one-page voice guide",
                "sub": "An afternoon of work for an owner or small team",
                "steps": [["Collect 20 samples", "Best reviews, replies, emails and posts. Mark the lines that sound like you."], ["Record yourself", "Answer “why you?” and “what does it cost?” on a phone recording, then transcribe it."], ["Pick 3 traits", "Write each as “this, not that” with one example line."], ["Write the word list", "Words you use, words you don’t, and how you say prices and times."], ["Rewrite 5 real things", "Headline, service intro, voicemail, booking text, one review reply."]],
                "alt": "Five steps to build a one-page brand voice guide for a Houston or The Woodlands small business",
                "caption": "Examples on page two do more teaching than the rules on page one.",
            },
            "words": {
                "type": "checklist",
                "title": "A sample word list",
                "sub": "Example for a home services company",
                "items": ["Say “estimate,” not “complimentary consultation”", "Say “we’ll call you by 4,” not “in a timely manner”", "Say “$129 diagnostic,” not “affordable pricing”", "Say the town: Spring, Katy, Conroe", "Use first names, ours and theirs", "Avoid “solutions,” “state-of-the-art,” “best in class”", "Avoid exclamation points in replies to complaints", "Write numbers as numerals: 3 hours, 2 techs"],
                "alt": "Checklist of brand voice words to use and avoid for a Houston home services business",
                "caption": "Illustrative example. The word list is the page new hires actually check.",
            },
            "local": {
                "type": "map",
                "title": "Name the places your customers name",
                "sub": "Locals say the town or the landmark, rarely “North Houston area”",
                "highlight": ["The Woodlands", "Spring", "Conroe", "Tomball", "Magnolia", "Katy", "Cypress", "Kingwood"],
                "note": "Use the towns you actually serve in copy, profiles and replies.",
                "alt": "Map of Greater Houston towns including The Woodlands, Spring, Conroe and Katy to name in local brand voice",
                "caption": "Naming real towns and roads makes copy sound local and tells Google where you work.",
            },
            "reply": {
                "type": "compare",
                "title": "Same complaint, two replies",
                "left": {"title": "Off-voice reply", "items": ["“We value your feedback”", "Argues about the timeline", "Same text pasted on every review", "Signed “Management”", "Offers a coupon to update the review"]},
                "right": {"title": "On-voice reply", "items": ["“Thanks, Dana. You’re right, we ran late.”", "Owns the part that was ours", "Mentions her actual job", "Signed by a named person with a number", "No incentives, just a fix"]},
                "alt": "Comparison of an off-brand and on-brand Google review reply for a Houston local business",
                "caption": "Future customers read the reply more than the reviewer does. Write it for them.",
            },
            "rollout": {
                "type": "steps",
                "title": "30-day voice rollout",
                "steps": [["Week 1: write it", "Samples, recording, dials, traits and word list on one page."], ["Week 2: automations", "Booking texts, invoice emails, review requests, voicemail, profile description."], ["Week 3: the website", "Homepage headline and your top three service page intros."], ["Week 4: the team", "Share the guide, review ten recent outputs together, fix the drift."]],
                "alt": "Four-week plan to roll out a brand voice across channels for a business in Houston or The Woodlands",
                "caption": "Start with the automated messages. They’re read most and written least.",
            },
        },
    },
    # ------------------------------------------------------------------ post 2: website copy
    {
        "slug": "website-copy-that-sells",
        "date": "2025-07-24",
        "modified": "2026-11-28",
        "title": "How to Write Website Copy That Actually Sells: Page-by-Page Formulas for Houston Businesses",
        "seo_title": "How to Write Website Copy That Sells (Page by Page)",
        "desc": "How to write website copy that sells for a Houston or The Woodlands business: homepage, service page and contact formulas, headlines, buttons and rewrites.",
        "category": "Websites & branding",
        "icons": ["Google", "Search Console", "Google Analytics"],
        "art": "b4",
        "hero": "layout",
        "hero_alt": "Illustration of a web page layout for writing website copy that sells for Houston and The Woodlands businesses",
        "related": ["what-makes-a-homepage-convert", "power-of-local-landing-pages", "turn-your-website-into-a-lead-machine"],
        "sections": [
            (None, f"""<p>About 20%. That’s roughly how much of a page’s text a visitor reads on an average visit, according to {SRC['nn_read']}. The theoretical maximum, if they spent the whole visit reading and nothing else, was 28%.</p>
<p>So the question isn’t whether your copy is good. It’s whether the 20% people actually read is the part that sells. On most small-business sites we review around Houston, it isn’t. The words that get read are a vague headline, a stock-photo caption and a menu, and the useful parts (prices, service area, how fast you can come) sit in paragraph six of a page nobody scrolls.</p>
<p>This post is the page-by-page version: what to write on the homepage, service pages, about page and contact page, with formulas and before-and-after rewrites. It assumes you’re a service business in The Woodlands, Houston or nearby and you’re writing the copy yourself or checking someone else’s.</p>"""),

            ("How do you write website copy that sells?", f"""<p><b>The short answer:</b> write each page to answer the questions a ready-to-buy customer has, in the order they ask them. Say what you do and where in the first line, show proof right after, state prices or ranges and the next step plainly, and cut anything that only describes your company. Then make it scannable on a phone.</p>
<p>That last part has numbers behind it. In {SRC['nn_csw']}, rewriting a promotional page to be concise made it 58% more usable. Making it scannable added 47%, and making it objective (no hype) added 27%. All three together: 124% better than the original.</p>
<!--fig:nng-->
<p>Those studies are old, from 1997, and they still hold up whenever we test copy. People scan, skip adjectives and look for facts. Your job is to put the facts where the eyes land.</p>"""),

            ("Before you write: the five questions every page has to answer", f"""<p>Every buyer of a local service is quietly asking the same things. Write down your answers before touching the page.</p>
<!--fig:questions-->
<p>The answers are often uncomfortable. “How much?” is the one owners resist most, and it’s the one customers want most. You don’t need a full price list. A starting price, a typical range, or “most jobs land between [your price] and [your price]” does the work. The shops in Katy or Cypress willing to put a number on the page get the calls from people who have already accepted it.</p>
<p>Do the same for proof. “Trusted by homeowners” is a claim. “1,140 Google reviews, 4.8 average” is proof, as long as it’s true and current.</p>"""),

            ("Homepage copy: what goes above the fold", f"""<p>The homepage has one job: get the right visitor to the right page or straight to the phone. Most of the selling happens on service pages. We cover the design side in {L('/blog/what-makes-a-homepage-convert/', 'what makes a homepage convert')}; this is the copy.</p>
<p>The headline should say what you do and where. Clever comes second, if at all.</p>
<!--fig:headline-->
<p>A formula that works for nearly every local service business:</p>
<ul>
<li><b>Headline:</b> [Service] in [area], [the one thing you do better]. “AC repair in The Woodlands and Spring, usually same day.”</li>
<li><b>Subhead:</b> who it’s for and the proof. “Family-owned since 2009. 900+ five-star Google reviews.”</li>
<li><b>Button:</b> the action, in their words. “Book a repair” or “Call [your number]” with a tap-to-call link. “Submit” and “Learn more” are not actions anyone wants to take.</li>
<li><b>Three to six service tiles</b> with plain names that match what people search (“water heater repair,” not “hydro-thermal services”).</li>
<li><b>Proof strip:</b> review rating, license number where it applies, years in business, service area.</li>
</ul>
<p>Below that you can tell your story. Above it, nobody has time for it.</p>"""),

            ("Service page copy: the pages that make the money", f"""<p>When someone searches “drain cleaning Spring TX” or “roof replacement Katy,” Google sends them to a service page, not your homepage. These pages bring in most of the leads on most sites we manage, and they usually get the least writing attention.</p>
<p>Here’s the order we write them in:</p>
<div class="bp-tbl"><table>
<thead><tr><th>Block</th><th>Job</th><th>Example line (illustrative)</th></tr></thead>
<tbody>
<tr><td>H1 and first sentence</td><td>Confirm they’re in the right place</td><td>“Water heater replacement in Conroe, Willis and Montgomery. Most installs done the same or next day.”</td></tr>
<tr><td>Who it’s for / symptoms</td><td>Help them self-diagnose</td><td>“No hot water, rusty water, a leak at the base, or a tank older than 10 to 12 years.”</td></tr>
<tr><td>Price or range</td><td>Pre-qualify and build trust</td><td>“Standard 40- or 50-gallon gas tanks typically run [your price] to [your price] installed, including permit and haul-off.”</td></tr>
<tr><td>Process</td><td>Remove the unknowns</td><td>“We call 30 minutes out, quote before work, install, test and take the old tank.”</td></tr>
<tr><td>Proof</td><td>Show others like them chose you</td><td>Two reviews that mention this service and a nearby town, with first names</td></tr>
<tr><td>Area served</td><td>Local relevance for people and Google</td><td>Towns and neighborhoods you truly cover, with drive-time honesty</td></tr>
<tr><td>FAQ</td><td>Answer objections in their words</td><td>“Do I need a permit?” “Tank or tankless?” “Do you work weekends?”</td></tr>
<tr><td>Call to action</td><td>One clear next step, repeated</td><td>“Book a replacement” button plus tap-to-call number</td></tr>
</tbody></table></div>
<p>How many words? As many as it takes to answer those blocks honestly. In practice that lands between 600 and 1,200 words for most service pages we write. Shorter pages tend to skip price and process. Longer ones are usually padding written for Google, and people can tell.</p>
<p>If you serve several towns, the city-specific versions of these pages get their own rules, covered in our {L('/blog/power-of-local-landing-pages/', 'local landing pages guide')}. Don’t clone the page and swap the town name. Google treats that as thin, and customers in Sugar Land can tell it was written for Pearland.</p>"""),

            ("A before-and-after service page intro", f"""<p>Picture a pest control company in Katy with this intro on its termite page. It’s typical of what we see:</p>
<p><i>Before:</i> “At [Company], we pride ourselves on delivering top-quality pest management solutions tailored to your unique needs. Our experienced team of professionals is dedicated to customer satisfaction and uses state-of-the-art techniques to protect your home.”</p>
<p>Forty words, and a reader learns nothing. No service, no place, no price, no reason to pick them. Every pest company in Fort Bend County could paste that onto their site.</p>
<p><i>After:</i> “Termite treatment in Katy, Fulshear and Cypress. We inspect for free, show you photos of what we find, and give you a written price before any work. Most liquid treatments for a typical slab home run [your price] to [your price], with a renewable warranty.”</p>
<p>Same length. Now it answers what, where, how much and why trust them, which is most of the 20% that gets read.</p>
<!--fig:rewrite-->"""),

            ("About, contact and thank-you pages", f"""<p><b>About page.</b> People read it to answer one question: are these real, decent people I can trust in my house (or with my money, or my kids)? Lead with names and faces, how long you’ve been here, licenses and what you’re like to work with. Your founding story is fine in two short paragraphs. The mission statement can go.</p>
<p><b>Contact page.</b> Most contact pages are a form and the word “Contact.” Add what happens next: “We answer calls 7 a.m. to 7 p.m. Forms get a call back within an hour during business hours.” Add hours, service area and the phone number as a tap-to-call link. Fewer fields means more forms; name, phone and “what do you need?” covers most service jobs.</p>
<p><b>Thank-you page.</b> The page after the form is copy too. Confirm the timeline, show the phone number for urgent issues, and set expectations. It’s also where conversion tracking fires, so don’t skip it. Our guide to {L('/blog/track-form-submissions-phone-calls-ga4-google-ads/', 'tracking form submissions and calls')} covers that.</p>"""),

            ("Buttons, forms and the small words", f"""<p>The smallest copy on the page gets read the most. Button labels, form labels and the line under the phone number are read by nearly everyone who gets close to contacting you.</p>
<ul>
<li><b>Buttons say what happens.</b> “Get my estimate,” “Book a cleaning,” “Check Thursday availability.” A button that says “Submit” makes the visitor do the translating.</li>
<li><b>Say what the form costs them.</b> “Takes 30 seconds. We call back within an hour, 7 a.m. to 7 p.m.” Uncertainty about what happens after the click stops more forms than the number of fields does.</li>
<li><b>Write the phone line like a person.</b> “Call or text [your number]. A real person in Spring answers.” If that’s true, it’s one of the most persuasive lines you can write.</li>
<li><b>Handle the after-hours case.</b> Houston customers with a dead AC at 10 p.m. in July want to know if you answer. Say yes, say no, or say “Leave a message and we’ll call by 8 a.m.” Silence reads as no.</li>
</ul>
<p>Language matters here too. Per {SRC['census']}, 45.0% of Harris County residents age 5 and up speak a language other than English at home. If you serve Spanish-speaking customers and can answer the phone in Spanish, say so near the number, and give your Spanish pages their own copy written by a fluent writer, not a translated copy of the English. Our post on {L('/blog/hispanic-marketing-houston-spanish-ads-seo/', 'Spanish-language marketing in Houston')} covers how to set that up.</p>"""),

            ("How long should website copy be?", f"""<p>Long enough to answer the questions, short enough that every paragraph earns its spot. That’s not a dodge; it changes by page.</p>
<!--fig:length-->
<p>The rule we use is to write the long version, then cut every sentence that a customer wouldn’t miss. Adjectives go first, then sentences about your “commitment,” then anything repeated from another section. What’s left is usually 30% shorter and twice as easy to scan.</p>
<p>On phones, which is where most local searches happen, short paragraphs and descriptive subheads do the work that layout does on desktop. Read the page on your own phone before it goes live. If you have to pinch or squint, so does everyone else.</p>"""),

            ("Writing copy for Google and AI search without writing for robots", f"""<p>Good sales copy and good SEO copy are mostly the same thing now. Both name the service, the place and the answer clearly.</p>
<p>A few specifics that matter:</p>
<ul>
<li><b>Title tags.</b> Per {SRC['title']}, Google builds the blue link from your title tag, your H1, prominent text and links pointing at the page. Make each one unique and descriptive, keep it concise, and add your brand briefly at the end. “Water Heater Replacement in Conroe | [Company]” beats “Services | Home.”</li>
<li><b>Use the words customers search.</b> If people type “AC repair” and your page says “climate comfort services,” you’ve made Google translate for you. It may not bother.</li>
<li><b>Answer questions in plain sentences.</b> AI Overviews and assistants like ChatGPT pull short, direct answers. A clear two-sentence answer under a question subhead is exactly what they quote. More in our {L('/blog/show-up-in-chatgpt-ai-search-aeo/', 'AI search guide')}.</li>
<li><b>If you use AI to draft, edit hard.</b> {SRC['gai']} says AI output should be fact-checked before publishing, titles and meta descriptions included, and that mass-producing low-value pages can violate its spam policies. Thirty near-identical city pages written by a chatbot is the textbook example.</li>
</ul>
<p>If your site isn’t showing up at all, the copy may not be the problem. Start with {L('/blog/why-isnt-my-website-showing-up-on-google/', 'why your website isn’t showing up on Google')}.</p>"""),

            ("Testimonials and claims: what you can and can’t say", f"""<p>Reviews and testimonials are the strongest copy on most service sites, and they come with rules.</p>
<p>Under {SRC['ftc']}, announced in August 2024, businesses can’t create, buy or spread fake reviews or testimonials, including AI-generated ones, when they knew or should have known they were fake. Reviews from employees or insiders need to disclose that connection, and suppressing negative reviews through threats or intimidation is banned. The FTC can seek civil penalties from knowing violators.</p>
<p>In copy terms that means: quote real reviews word for word (trimming is fine if it doesn’t change the meaning), use the customer’s first name and town with permission, and don’t write “testimonials” yourself. Superlatives like “Houston’s best” are risky unless you can point to something that backs them up. “Rated 4.9 on Google by 600+ Spring and Tomball customers” is more persuasive anyway. Our post on the {L('/blog/fake-reviews-rule-local-businesses/', 'fake reviews rule')} has the details.</p>"""),

            ("Which pages to rewrite first", f"""<p>Don’t rewrite the whole site at once. Start where the traffic and the money are.</p>
<!--fig:priority-->
<p>Open Google Analytics, go to Reports, then Engagement, then Landing page, and sort by sessions for the last 90 days. Your top five landing pages are your first rewrite list. Cross-check with Search Console’s Performance report: pages with lots of impressions and a low click-through rate need better title tags, which is the fastest copy fix there is.</p>
<!--fig:checklist-->
<p>Copy also needs to sound like one business. If you haven’t settled how you talk yet, do that first with our {L(VOICE, 'one-page brand voice guide')}. And if you’re changing your name or look, write the new copy before the redesign; our {L(REBRAND, 'rebrand checklist')} explains the order.</p>
<p>Our {L('/services/web-design-seo-pr/', 'web design and SEO team')} writes and rewrites copy for service businesses across Houston. If you’d like a senior strategist to look at your site and your goals and put together a plan, <a href="/contact/">get in touch</a>.</p>"""),
        ],
        "faq": [
            ("Should I put prices on my website as a Houston service business?",
             "In most cases, yes, at least as a starting price or a typical range. Visitors use price to decide whether to call, and pages that state a range tend to get fewer tire-kickers and more ready buyers. If jobs vary a lot, say what drives the price and give a common example. Hiding price entirely mostly sends shoppers to the competitor who didn’t."),
            ("How much does it cost to hire a copywriter for a small business website in Houston?",
             "It depends on page count and how much research and interviewing is involved. Freelancers often price per page or per project, and agencies usually bundle copy with design or SEO. Get quotes that list pages, revisions and whether keyword research is included. Our website cost guide breaks down what Houston businesses typically pay for the full build."),
            ("Can I use ChatGPT to write my website copy?",
             "You can use it for a first draft, but a person who knows the business should rewrite and fact-check every line. AI drafts tend to sound generic and can invent prices, warranties or services you don’t offer. Google’s guidance says AI content should be reviewed for accuracy before publishing, and mass-produced low-value pages can break its spam policies."),
            ("What is the best headline for a local service business homepage?",
             "Usually the plainest one: the service, the area and one reason to choose you, such as AC repair in The Woodlands and Spring, usually same day. Visitors decide in seconds whether they’re in the right place. Clever slogans make them work to figure that out. Put proof like your review rating directly underneath."),
            ("How often should I update my website copy?",
             "Review your top landing pages at least once a year, and any time prices, services, service areas or hours change. Stale details like an old phone number or a discontinued service cost more leads than tired wording does. A yearly pass is also a good time to add new reviews and answer questions customers keep asking on the phone."),
        ],
        "figures": {
            "nng": {
                "type": "columns",
                "title": "How rewriting changed usability",
                "sub": "Improvement over a promotional version: concise 58%, scannable 47%, objective 27%, all three 124%",
                "labels": ["Concise", "Scannable", "Objective", "All three"],
                "values": [47, 38, 22, 100],
                "highlight": [3],
                "y_label": "Relative gain",
                "note": "Source: Nielsen Norman Group writing studies (1997). Bars scaled to the 124% result.",
                "alt": "Column chart of usability gains from concise, scannable and objective website copy, for Houston and The Woodlands business sites",
                "caption": f"From {SRC['nn_csw']}. Cutting hype and length did more than any design change.",
            },
            "questions": {
                "type": "checklist",
                "title": "Five questions every page answers",
                "sub": "Write your answers before you write the page",
                "items": ["What exactly do you do?", "Do you serve my area (Spring, Katy, Conroe)?", "Roughly how much will it cost?", "Why should I trust you over the next result?", "What do I do next, and what happens after?"],
                "alt": "Checklist of five questions website copy must answer for Houston and The Woodlands service businesses",
                "caption": "Price is the one owners skip and customers look for first.",
            },
            "headline": {
                "type": "compare",
                "title": "Homepage headlines",
                "left": {"title": "Typical", "items": ["“Your Comfort Is Our Priority”", "“Quality Solutions Since 2009”", "“Welcome to Our Website”", "Button: “Learn More”"]},
                "right": {"title": "Sells", "items": ["“AC repair in The Woodlands and Spring, usually same day”", "Subhead with years, reviews and license", "Service tiles with searched names", "Button: “Book a repair” and tap-to-call"]},
                "alt": "Comparison of vague and specific homepage headlines for an AC repair company in The Woodlands and Houston",
                "caption": "Illustrative examples. Say what and where first; personality can come in the second line.",
            },
            "rewrite": {
                "type": "stats",
                "title": "What the rewrite added",
                "stats": [["40", "words in both versions"], ["0 → 3", "towns named"], ["0 → 1", "price range"], ["0 → 3", "concrete promises"]],
                "note": "Illustrative example from the termite page above",
                "alt": "Stats comparing a vague and a specific service page intro for a pest control company in Katy, Houston",
                "caption": "Same length, completely different job. Specifics are what get read.",
            },
            "length": {
                "type": "bars",
                "title": "Typical length by page type",
                "sub": "Words of body copy, from sites we write for (ranges vary by business)",
                "items": [["Homepage", 450, "300-600"], ["Service page", 900, "600-1,200"], ["City / area page", 800, "500-1,000"], ["About page", 400, "250-500"], ["Contact page", 120, "75-150"]],
                "highlight": [1],
                "note": "Illustrative ranges from our experience, not a ranking factor",
                "alt": "Bar chart of typical website copy length by page type for Houston and The Woodlands small business sites",
                "caption": "Service pages carry the most words because they answer the most questions.",
            },
            "priority": {
                "type": "funnel",
                "title": "Where to start rewriting",
                "stages": [["Top 5 landing pages by sessions", "Week 1"], ["High-impression, low-CTR pages: titles", "Week 2"], ["Remaining service pages", "Weeks 3-4"], ["About, contact, thank-you", "Week 5"], ["Blog and older pages", "Ongoing"]],
                "note": "Use GA4 landing page report and Search Console Performance",
                "alt": "Funnel showing the order to rewrite website copy for a Houston or The Woodlands business, starting with top landing pages",
                "caption": "Work from the pages people actually land on, not the ones you think of first.",
            },
            "checklist": {
                "type": "checklist",
                "title": "Pre-publish copy check",
                "sub": "Read it on your phone first",
                "items": ["Service and area in the H1 and first sentence", "A price, range or “starting at”", "Proof within one scroll", "One clear button, repeated", "Phone number is tap-to-call", "Paragraphs under four lines on a phone", "No “solutions,” “top-quality,” “state-of-the-art”", "Unique title tag with service and town", "Every review quoted is real and current"],
                "alt": "Checklist for reviewing website copy before publishing for Houston and The Woodlands service businesses",
                "caption": "Nine checks that catch most of what we fix in copy reviews.",
            },
        },
    },
    # ------------------------------------------------------------------ post 3: rebrand
    {
        "slug": "how-to-rebrand-without-losing-customers",
        "date": "2025-09-18",
        "modified": "2026-11-28",
        "title": "How to Rebrand Without Losing Your Customers: A Rollout Checklist for Houston Businesses",
        "seo_title": "How to Rebrand Without Losing Your Customers",
        "desc": "How to rebrand or rename a Houston or The Woodlands business without losing customers: equity audit, Texas filings, Google profile, redirects and launch plan.",
        "category": "Websites & branding",
        "icons": ["Google Business Profile", "Search Console", "Yelp"],
        "art": "b5",
        "hero": "shield",
        "hero_alt": "Illustration of a shield for rebranding a Houston or The Woodlands business without losing customers",
        "related": ["branding-logo-design-cost-houston", "website-redesign-without-losing-seo-rankings", "google-business-profile-number-one-asset"],
        "sections": [
            (None, f"""<p>The myth: customers hate change, so rebrands lose customers.</p>
<p>The famous cautionary tales look like proof. In January 2009 Tropicana swapped its orange-with-a-straw carton for a cleaner design, sales of Pure Premium fell 20% over the next two months, and the company announced on February 23 that the old packaging was coming back, per {SRC['trop']}. In October 2010 Gap unveiled a new logo and dropped it after about a week of backlash, as {SRC['gap']} reported.</p>
<p>Look closer and neither brand lost customers to change itself. Tropicana shoppers couldn’t find the carton they’d bought for years; the familiar cues vanished from the shelf overnight. Gap swapped a logo people liked for one they didn’t, with no reason anyone could see.</p>
<!--fig:lessons-->
<p>Local businesses lose customers in a rebrand the same way, just on a smaller stage: the regular who searches the old name on Google and finds nothing, the Google profile that loses its reviews, the trucks still wearing the old logo six months later. This is the checklist for avoiding all of that, written for owners in Houston, The Woodlands and Montgomery County.</p>"""),

            ("How do you rebrand without losing customers?", f"""<p><b>The short answer:</b> keep what customers recognize, change what’s actually holding you back, and make the switch in a planned order. Audit your brand equity first, keep your phone number and reviews, handle the legal filings and Google Business Profile carefully, redirect every old URL, then announce the change with “formerly [old name]” for at least a year.</p>
<p>Most of the risk sits in the rollout, not the design. A great new logo launched badly loses more customers than a mediocre one launched well.</p>"""),

            ("Refresh, rebrand or rename: which one do you need?", f"""<p>Owners say “rebrand” for three very different projects. They have different costs and very different risk.</p>
<div class="bp-tbl"><table>
<thead><tr><th>Project</th><th>What changes</th><th>Customer risk</th><th>Good reasons</th></tr></thead>
<tbody>
<tr><td>Refresh</td><td>Logo cleanup, colors, fonts, website look. Name stays.</td><td>Low</td><td>Dated look, logo that doesn’t work small or on trucks, inconsistent materials</td></tr>
<tr><td>Rebrand</td><td>New identity and positioning, maybe new messaging. Name usually stays.</td><td>Medium</td><td>Moving upmarket, new services, merger of two brands, a reputation you’ve outgrown</td></tr>
<tr><td>Rename</td><td>The business name, plus everything above</td><td>High</td><td>Trademark conflict, a name tied to one town or one service you’ve outgrown, an ownership change, a name nobody can spell or search</td></tr>
</tbody></table></div>
<p>“We’re bored of it” isn’t on the list. Owners see their logo a thousand times more than customers do, and they tire of it years before customers even fully learn it.</p>
<p>One honest test: if you can’t describe in one sentence what customers will do differently after the change, you probably need a refresh, not a rebrand. For budgets and what each level costs in Houston, see our {L('/blog/branding-logo-design-cost-houston/', 'branding and logo cost guide')}.</p>"""),

            ("Step one: audit the equity you already have", f"""<p>Before anyone opens a design file, list everything customers use to recognize you. Most of it isn’t the logo.</p>
<!--fig:equity-->
<p>Ask five long-time customers how they’d describe your business to a neighbor, and what they’d search to find you again. You’ll hear things like “the blue trucks,” “the guy with the mustache on the yard signs,” or “the one on Sawdust Road.” Those are your assets. Keep as many as you can, or carry them into the new look on purpose, the way a color or a mascot can survive a new logo.</p>
<p>Two assets are close to sacred for local businesses: your phone number, and your Google reviews. Change the number and every fridge magnet, old invoice and saved contact goes dead. Lose the reviews and you start over on the thing new customers check first.</p>"""),

            ("The paperwork for changing a business name in Texas", f"""<p>If the name changes, a stack of filings changes with it. None of it is hard, but it has an order, and the legal name needs to be settled before you print anything.</p>
<!--fig:filings-->
<div class="bp-tbl"><table>
<thead><tr><th>Item</th><th>What to do</th><th>Cost or note</th></tr></thead>
<tbody>
<tr><td>Trademark search</td><td>Search the USPTO database and Texas filings for conflicts before you fall in love with a name</td><td>Federal applications start at $350 per class, per {SRC['uspto']}</td></tr>
<tr><td>LLC or corporation legal name</td><td>File a certificate of amendment with the Texas Secretary of State</td><td>$150, per {SRC['sos424']}</td></tr>
<tr><td>Assumed name (DBA)</td><td>If you’ll trade under a name different from the legal name, file an assumed name certificate ({SRC['sos503']} with the state for entities; county clerk for sole proprietors)</td><td>$25 at the state level; county clerk fees vary</td></tr>
<tr><td>IRS</td><td>Corporations and partnerships check the name change box on the current return or write to the IRS; sole proprietors write in</td><td>A name change alone doesn’t automatically need a new EIN, per {SRC['irs']}</td></tr>
<tr><td>Licenses and permits</td><td>Update your state license board, any city permits and your sales tax permit with the Comptroller if you hold one</td><td>Check each agency’s process</td></tr>
<tr><td>Bank, insurance, contracts</td><td>Update the bank account name, insurance policies, vendor accounts and customer contracts</td><td>Keep a “formerly” line on invoices for a year</td></tr>
</tbody></table></div>
<p>We’re marketers, not lawyers. Have your attorney or CPA confirm the specifics for your entity type, especially for a merger or a sale, where the rules on EINs and contracts change.</p>"""),

            ("Your Google Business Profile during a rebrand", f"""<p>This is where local businesses lose the most, and it’s the part most rebrand checklists skip.</p>
<p>Google’s rules are specific. Per {SRC['gbpname']}, your profile name has to match your real-world name as shown on signage and used consistently. A minor name change, where the proper nouns, services and category stay the same, can be handled as a rebrand: you edit the name and keep the profile. If the change doesn’t meet those criteria, Google treats it as a new business. The old profile gets marked closed and a new one is created, which means starting over on reviews.</p>
<!--fig:gbp-->
<p>Practical order of operations:</p>
<ol>
<li><b>Put up the new sign first</b>, or at least have it on the building, vehicles and business cards. Google may ask for proof, and signage is the main proof it wants.</li>
<li><b>Update the website and the name on your other main listings</b> around the same day, so the new name appears consistently wherever Google looks.</li>
<li><b>Then edit the profile name.</b> Expect that Google may ask you to re-verify. Its {SRC['gverify']} notes that re-verification requests often follow recent edits, and if a postcard code is pending, don’t edit the name, address or category until it’s used, or the code stops working.</li>
<li><b>Mention the old name in the description</b> (“formerly Smith Plumbing”) and in a profile post for the first few months.</li>
</ol>
<p>Don’t stuff the new name with keywords while you’re at it. That’s a fast route to a suspension, and getting back from one is slow. Our posts on the {L('/blog/google-business-profile-number-one-asset/', 'Google Business Profile')} and on {L('/blog/google-business-profile-suspended-reinstatement/', 'reinstating a suspended profile')} cover the rest.</p>"""),

            ("Website, domain and search: don’t make customers relearn how to find you", f"""<p>If the domain changes, every old link, bookmark and Google result needs to land on the right new page.</p>
<ul>
<li><b>Map every old URL to its new equivalent</b> and set up 301 redirects, page to page, not everything to the homepage.</li>
<li><b>Use the Change of Address tool.</b> {SRC['coa']} requires you to own both properties in Search Console, redirect the old homepage first, and keep redirects in place at least 180 days, longer if Google still sends traffic to the old URLs. Google also suggests keeping the old domain registered for at least a year. Our advice is to keep the old domain registered and redirecting indefinitely; renewal costs less than one lost customer.</li>
<li><b>Keep the old name findable.</b> Put “formerly [old name]” on the homepage and About page for a year or more. People will keep searching the old name, and you want those searches to land on you.</li>
<li><b>Own your domain yourself.</b> If a former web designer registered it, fix that before the rebrand. Here’s {L('/blog/get-website-domain-back-from-web-designer/', 'how to get your domain back')}.</li>
</ul>
<p>The technical side of keeping rankings through a site change is its own project, covered step by step in {L('/blog/website-redesign-without-losing-seo-rankings/', 'redesigning a website without losing SEO rankings')}.</p>
<!--fig:search-->"""),

            ("Signs, trucks and everything physical", f"""<p>Physical stuff takes longest and costs the most, so it sets the schedule.</p>
<p>Building signs often need approvals. In The Woodlands, commercial signs go through covenant review, and the City of Houston and other cities require sign permits; our guide to {L('/blog/business-sign-rules-the-woodlands-houston/', 'business sign rules in The Woodlands and Houston')} covers who approves what. Order early, because a permit delay can strand you with a new website and an old sign for months.</p>
<p>Vehicle wraps are the other long pole. A fleet of trucks running up and down I-45 and the Grand Parkway is a moving billboard, and a half-wrapped fleet tells people something is off. If you can’t rewrap everything at once, do it by route, so each area sees one consistent brand.</p>
<!--fig:map-->
<p>The small stuff adds up: uniforms, yard signs, door hangers, invoices, estimate templates, email signatures, voicemail, the hold message. Make one list with an owner and a date for each item. The rebrand isn’t finished until the last old yard sign is gone.</p>"""),

            ("How to announce a rebrand to existing customers", f"""<p>Tell your existing customers first, before the public launch, and tell them what stays the same before what changes.</p>
<p>A simple announcement email, sent from the owner by name:</p>
<p><i>“Subject: Same team, new name. Starting March 3, [Old Name] becomes [New Name]. Your techs, your phone number and your warranty all stay exactly the same. We changed the name because we now serve all of Montgomery County, not just Conroe, and the old name kept confusing people. You’ll see new trucks over the next few weeks. Questions? Reply to this email or call the same number you always have.”</i></p>
<p>That covers the three things customers worry about: Is this still the same company? Does my warranty or account still work? Why did you change? Answer those and most people shrug and move on, which is exactly what you want.</p>
<!--fig:timeline-->
<p>Then post on your Google profile and social accounts, update your email list’s sender name with a “formerly” note for a few sends, and brief your team on how to answer the phone. Your existing reviews are the strongest reassurance you have, so keep asking happy customers for reviews through the transition; our {L('/blog/complete-guide-google-reviews/', 'Google reviews guide')} explains how to ask without breaking Google’s rules. A new voice and new website copy should launch together with the new look; see our {L(VOICE, 'brand voice guide')} and {L(COPY, 'website copy formulas')}.</p>"""),

            ("When to launch: timing a rebrand in Houston", f"""<p>Launch in your slow season. Every Houston business has one. HVAC and pool companies are slammed from June through August, roofers after storms, retailers in November and December. A rebrand adds phone calls, confused customers and staff training, and you want that during a quiet month, not when every truck is out.</p>
<p>For home services, keep an eye on hurricane season (June through November). After a storm, people search for the names they know. That’s the worst moment to be halfway between two names. Our {L('/blog/hurricane-season-marketing-playbook-houston-the-woodlands/', 'hurricane season playbook')} has more on that.</p>"""),

            ("How to measure whether the rebrand worked", f"""<p>Pick the numbers before launch, so you can see a drop early instead of feeling it in the bank account three months later.</p>
<ul>
<li><b>Branded searches:</b> in Search Console, track clicks for queries containing the old name and the new name. The old should taper off as the new one climbs. If the new name never picks up, people aren’t learning it.</li>
<li><b>Calls and forms:</b> compare month over month and year over year, using call tracking where you have it.</li>
<li><b>Google profile metrics:</b> calls, direction requests and website clicks from the profile, especially in the first eight weeks after the name change.</li>
<li><b>Repeat customer rate:</b> the number that tells you if regulars followed you.</li>
<li><b>Confusion signals:</b> calls asking “are you still the same company?”, reviews mentioning the old name. A few are normal. A lot means the announcement didn’t reach people.</li>
</ul>
<p>Our {L('/services/creative-branding/', 'creative and branding team')} handles rebrands for local businesses from naming through the rollout. If you’re weighing a change and want a senior strategist to build a plan around your business and goals, <a href="/contact/">get in touch</a>.</p>"""),
        ],
        "faq": [
            ("Will I lose my Google reviews if I change my business name?",
             "Not if Google treats it as a rebrand. Google’s guidelines say a minor name change where the proper nouns, services and category stay the same can be edited on the existing profile. If the change is bigger, Google considers it a new business, the old profile is closed and a new one starts without those reviews. Check the guidelines before you choose a name."),
            ("How much does it cost to change a business name in Texas?",
             "The state filing for an LLC or corporation name change, a certificate of amendment, is $150 with the Texas Secretary of State. An assumed name certificate is $25 at the state level, and sole proprietors file with their county clerk. A federal trademark application starts at $350 per class. Signs, vehicle wraps, printing and website work usually cost far more than the filings."),
            ("How long should I keep my old website domain after a rebrand?",
             "Google’s Change of Address guidance says to keep redirects in place for at least 180 days, longer if search traffic still reaches the old URLs, and to keep the old domain registered for at least a year. We recommend keeping it registered and redirecting indefinitely, since renewal is cheap and old links, bookmarks and printed materials keep sending people for years."),
            ("Should I tell customers before I rebrand my business in The Woodlands?",
             "Yes. Email existing customers before the public launch, from the owner by name, and lead with what stays the same: the team, the phone number, warranties and accounts. Then explain briefly why you changed. Customers who hear it from you first rarely leave. Customers who find a new name on their invoice with no explanation start wondering if the business was sold."),
            ("How long does a rebrand take for a small business in Houston?",
             "A visual refresh can take six to ten weeks. A full rebrand with a new name usually takes three to six months, because naming, trademark searches, state filings, sign permits and vehicle wraps all take time. Plan the rollout backward from your slowest season so the switch happens when your phones are quietest and your team has time for confused callers."),
        ],
        "figures": {
            "lessons": {
                "type": "stats",
                "title": "Two rebrands customers rejected",
                "stats": [["20%", "Tropicana sales drop in two months, 2009"], ["~6 wks", "before Tropicana brought back the old carton"], ["~1 week", "Gap’s new logo lasted, 2010"]],
                "note": "Sources: Packaging Strategies, NPR",
                "alt": "Stats on failed Tropicana and Gap rebrands as lessons for Houston and The Woodlands businesses planning a rebrand",
                "caption": f"From {SRC['trop']} and {SRC['gap']}. Both lost the cues customers used to recognize them.",
            },
            "equity": {
                "type": "checklist",
                "title": "Brand equity audit",
                "sub": "What customers use to recognize you, ranked by how hard it is to replace",
                "items": ["Phone number", "Google Business Profile and its reviews", "Business name and how people search it", "Truck and sign colors", "Location and landmark (“the one by the Kroger”)", "Owner or staff faces customers know", "Website domain and old links", "Tagline, jingle, mascot or yard sign design", "Email list sender name"],
                "alt": "Checklist for auditing brand equity before a rebrand for a Houston or The Woodlands local business",
                "caption": "Keep the top two at almost any cost. Carry the rest forward on purpose.",
            },
            "filings": {
                "type": "stats",
                "title": "Texas name change filing costs",
                "stats": [["$150", "certificate of amendment (LLC or corp)"], ["$25", "state assumed name certificate"], ["$350", "per class, federal trademark filing"]],
                "note": "Sources: Texas Secretary of State, USPTO. County clerk DBA fees vary.",
                "alt": "Stats on Texas and federal filing fees for changing a business name in Houston and The Woodlands",
                "caption": f"From {SRC['sos424']} and {SRC['uspto']}. Signs and wraps will cost far more than these.",
            },
            "gbp": {
                "type": "compare",
                "title": "Google: rebrand or new business?",
                "left": {"title": "Treated as new business", "items": ["Proper nouns in the name change", "Services in the name change", "Primary category changes", "Old profile closed, new one created", "Reviews start from zero"]},
                "right": {"title": "Eligible rebrand", "items": ["Minor name change", "Same proper nouns and services", "Same category", "Edit name on the existing profile", "Reviews stay"]},
                "alt": "Comparison of when Google Business Profile treats a Houston business name change as a rebrand or a new business",
                "caption": f"Based on {SRC['gbpname']}. Read them before you finalize a new name.",
            },
            "search": {
                "type": "columns",
                "title": "Branded searches after a rename",
                "sub": "Share of branded search clicks using the new name, months after launch",
                "labels": ["M1", "M2", "M3", "M4", "M6", "M9", "M12"],
                "values": [15, 28, 40, 52, 65, 78, 86],
                "highlight": [6],
                "y_label": "New name share",
                "note": "Illustrative example. Track old and new name queries in Search Console.",
                "alt": "Column chart of branded search shifting from old to new name after a rebrand for a business in Houston and The Woodlands",
                "caption": "People keep searching the old name for a year or more. Make sure it still finds you.",
            },
            "map": {
                "type": "map",
                "title": "Where the old name still shows",
                "sub": "Trucks, yard signs and wraps travel your whole service area",
                "highlight": ["The Woodlands", "Spring", "Conroe", "Magnolia", "Tomball", "Willis", "Montgomery"],
                "note": "Rewrap by route so each area sees one brand",
                "alt": "Map of a Montgomery County and North Houston service area around The Woodlands and Conroe for a rebrand rollout",
                "caption": "A half-rebranded fleet on I-45 looks like two companies.",
            },
            "timeline": {
                "type": "steps",
                "title": "Rebrand rollout timeline",
                "steps": [["90 days out", "Equity audit, name and trademark search, legal filings started."], ["60 days out", "Signs and wraps ordered, permits filed, new site and copy built on staging."], ["30 days out", "Redirect map done, team trained, announcement email written."], ["Launch week", "Email customers, signs up, site live, then edit Google profile name."], ["Months 1-12", "“Formerly” line everywhere, track branded searches and calls."]],
                "alt": "Step timeline for rolling out a rebrand for a Houston or The Woodlands business from 90 days out to a year after launch",
                "caption": "Work backward from your slow season.",
            },
        },
    },
]
