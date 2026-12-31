"""Batch 26 (module z_c): three posts for Houston and The Woodlands small businesses: marketing automation recipes,
free marketing tools (what the free tier really includes), and a hands-on Google Trends walkthrough.

Research, automation post: govregs.com text of 47 CFR 64.1200 (prior express written consent for autodialed or
prerecorded telemarketing to wireless numbers; 8 a.m. to 9 p.m. rule); Holland & Knight on Bradford v. Sovereign
Pest Control of TX (5th Cir., Feb. 25, 2026; written consent not required by the statute for calls); National Law
Review and Manatt on the FCC's revocation order FCC 26-67 (adopted Sept. 30, 2026, published Oct. 26, 2026, effective
Nov. 25, 2026; replaces the delayed "revoke all" rule; marketing opt-out covers all marketing; exclusive opt-out
methods allowed if disclosed; seven standardized reply words; 10 business days max); Texas Secretary of State
telephone solicitation FAQ (consent-based texting not required to register; $200 fee, $10,000 security); National
Law Review on SB 140 after the November 2025 settlement (cold texting still covered; Chapter 301 hours 9 a.m. to 9
p.m. Mon-Sat, noon to 9 p.m. Sun); K&L Gates one year after SB 140 (Sept. 2026, order not binding precedent); FTC
CAN-SPAM compliance guide (postal address, opt-outs honored within 10 business days); Google Business Profile Help
(review link via Read reviews > Get more reviews; incentives for reviews prohibited); Google Maps user contributed
content policy (no selective soliciting of positive reviews); Oldroyd, McElheran and Elkington, "The Short Life of
Online Sales Leads" (HBR, March 2011) and SmartCompany's write-up (2,241 firms audited, 37% replied within an hour,
42-hour average, nearly 7x qualification within an hour). No tool prices are quoted in this post.

Research, free tools post (official pages checked December 2026): Mailchimp marketing pricing page (Free: 250
contacts, 500 sends a month or 250 a day, 1 seat, no automation flows, branding stays); MailerLite pricing page (Free:
250 subscribers, 2,500 emails a month, 2 seats, 3 automations up to 5 steps, 2 landing pages, logo stays); Brevo Help
Center "What are the limits of the Free plan?" (300 emails a day, 100,000 contacts stored, Brevo sticker, 2,000
contacts in automations, one user, no landing pages); HubSpot CRM pricing page (free for 2 users, 1,000 contacts,
2,000 email sends a month with branding, 1 meetings link, 30 landing pages); Buffer pricing page (3 channels, 10
scheduled posts per channel, 1 user, 30-day insights); Canva Help Center pricing page (Free: 1.6M+ templates, 4.7M+
elements, 5GB storage; Pro listed at US$144 a year for one person); Calendly pricing page (Free: one event type, one
calendar, no reminders); Microsoft Clarity home page (free forever, no traffic limits, heatmaps and recordings);
Google Business Profile page (free); Google Marketing Platform (Analytics free of charge); Google Ads Help on Keyword
Planner (needs a Google Ads account with billing set up); Apple Newsroom March 2026 on Apple Business (free; replaced
Business Connect April 14, 2026); Bing blog October 2025 on the new Bing Places for Business. Canva's pricing page
would not load from here; its help center figures are used. Search Console's page does not state a price, so it is
described as costing nothing to use without quoting the page.

Research, Google Trends post: Google Trends Help "FAQ about Google Trends data" (sampled, normalized, scaled 0-100;
low-volume terms show 0; time zones); "Compare Trends search terms" (new Explore: up to 8 groups and 50 terms each;
classic Explore 5 groups of 25; topics vs terms); "Find related searches" (now called Associated searches; up to 25
topics and 50 queries; Top vs Rising; Breakout means 5,000%+); "Explore results by region" (metros for some countries;
pick United States, a state, then a metro); Google Keyword blog, Jan. 14, 2026 (Gemini side panel, up to eight terms
auto-added, twice as many rising queries); Search Engine Journal, Dec. 7, 2026 (classic Explore being retired with no
date; quick comparison chips; sub-region and metro maps); Texas Tribune on Hurricane Beryl (about 2.26 million
CenterPoint outages at peak). All chart values in this post are labeled illustrative; no real Trends index numbers are
quoted.
"""

A = lambda url, name: f'<a href="{url}" target="_blank" rel="noopener">{name}</a>'  # noqa: E731

SRC = {
    # automation post
    "cfr": A("https://www.govregs.com/regulations/47/64.1200", "47 CFR 64.1200"),
    "bradford": A("https://www.hklaw.com/en/insights/publications/2026/03/tcpa-reset-fifth-circuit-rejects-prior-express-written-consent-rule", "Holland &amp; Knight’s summary"),
    "revoke": A("https://natlawreview.com/article/fcc-adopts-overhaul-tcpa-consent-revocation-rules-revoke-all-narrowed-exclusive-opt", "National Law Review"),
    "manatt": A("https://www.manatt.com/insights/newsletters/client-alert/fcc-replaces-revoke-all-rule-and-permits-callers-to-designate-an-exclusive-revocation-method", "Manatt"),
    "sos": A("https://www.sos.texas.gov/statdoc/faqs3400.shtml", "Texas Secretary of State’s FAQ"),
    "nlr140": A("https://natlawreview.com/article/texas-sb-140-after-november-settlement-consent-cold-texting-out", "National Law Review"),
    "klg": A("https://www.klgates.com/thought-leadership/Litigation-Minute-Text-Message-Marketing-in-Texas-One-Year-After-SB-140-9-14-2026", "K&amp;L Gates"),
    "canspam": A("https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business", "the FTC’s CAN-SPAM guide"),
    "revlink": A("https://support.google.com/business/answer/16816815", "Google’s help page"),
    "revpolicy": A("https://support.google.com/business/answer/3474122", "Google’s review policy"),
    "gating": A("https://support.google.com/contributionpolicy/answer/7400114", "Google Maps content policy"),
    "lead": A("https://scholarsarchive.byu.edu/facpub/9711", "“The Short Life of Online Sales Leads”"),
    "smart": A("https://www.smartcompany.com.au/marketing/20110704-are-you-letting-online-leads-go-cold/", "SmartCompany’s write-up of the study"),
    # free tools post
    "mc": A("https://mailchimp.com/pricing/marketing/", "Mailchimp’s pricing page"),
    "ml": A("https://www.mailerlite.com/pricing", "MailerLite’s pricing page"),
    "brevo": A("https://help.brevo.com/hc/en-us/articles/208580669", "Brevo’s help center"),
    "hs": A("https://www.hubspot.com/pricing/crm", "HubSpot’s CRM pricing page"),
    "buffer": A("https://buffer.com/pricing", "Buffer’s pricing page"),
    "canva": A("https://www.canva.com/help/canva-pricing/", "Canva’s help center"),
    "cal": A("https://calendly.com/pricing", "Calendly’s pricing page"),
    "clarity": A("https://clarity.microsoft.com/", "Microsoft Clarity"),
    "gbp": A("https://business.google.com/en-all/business-profile/", "Google’s own FAQ"),
    "ga": A("https://marketingplatform.google.com/about/analytics/", "Google"),
    "gsc": A("https://search.google.com/search-console/about", "Search Console"),
    "kwp": A("https://support.google.com/google-ads/answer/7337243", "Google Ads Help"),
    "apple": A("https://www.apple.com/newsroom/2026/03/introducing-apple-business-a-new-all-in-one-platform-for-businesses-of-all-sizes/", "Apple’s March 2026 announcement"),
    "bing": A("https://blogs.bing.com/search/October-2025/Introducing-the-New-Bing-Places-for-Business-Built-for-Business-Owners,-Powered-by-Research", "Microsoft’s Bing blog"),
    "mbs": A("https://buffer.com/resources/how-to-use-meta-business-suite/", "Buffer’s guide to it"),
    # google trends post
    "trendsfaq": A("https://support.google.com/trends/answer/4365533", "Google’s Trends FAQ"),
    "trendscompare": A("https://support.google.com/trends/answer/4359550", "Google’s help page on comparing terms"),
    "trendsrelated": A("https://support.google.com/trends/answer/4355000", "Google’s help page"),
    "trendsregion": A("https://support.google.com/trends/answer/4355212", "Google’s region help page"),
    "trendsblog": A("https://blog.google/products-and-platforms/products/search/google-trends-explore-with-ai/", "Google’s announcement"),
    "sej": A("https://www.searchenginejournal.com/google-trends-retiring-classic-explore/600392/", "Search Engine Journal"),
    "beryl": A("https://www.texastribune.org/2024/07/08/hurricane-beryl-texas-damage-updates-rain/", "the Texas Tribune"),
}

L = lambda href, text: f'<a href="{href}">{text}</a>'  # noqa: E731

SMS = "/blog/sms-marketing-small-business-texas-rules/"

POSTS = [
    # ------------------------------------------------------------------ post 1: marketing automation recipes
    {
        "slug": "marketing-automation-small-business",
        "title": "Marketing Automation for Small Businesses: 10 Automations Worth Setting Up",
        "seo_title": "Marketing Automation for Small Business: 10 Recipes",
        "desc": "Ten marketing automations a Houston small business should set up, written as recipe cards, plus what not to automate and the Texas texting rules.",
        "category": "Strategy",
        "icons": ["HubSpot", "Google Business Profile", "Google Analytics"],
        "art": "b3",
        "hero": "bolt",
        "hero_alt": "Illustration of a lightning bolt for marketing automation recipes for small businesses in Houston and The Woodlands",
        "related": ["speed-to-lead-response-time-follow-up-crm", "sms-marketing-small-business-texas-rules", "crm-for-small-business"],
        "sections": [
            (None, f"""<p>Our verdict first: most small businesses need about ten automations, and six of them matter far more than the rest. The software vendors will sell you forty. Forty is how you end up texting a customer a coupon the same afternoon they left you a one-star review.</p>
<p><b>The short answer:</b> marketing automation for a small business means letting software send the routine messages that tie a lead to a sale and a sale to the next one. Start with an instant reply to web forms, a missed-call text, appointment reminders, a review request after every job and follow-ups on unsigned estimates. Get written consent before any marketing text.</p>
<p>This post is written as recipe cards. Each one has a trigger (what starts it), an action (what the software does), the kind of tool that handles it and an example message you can adapt. Then there’s a short list of things we’d never hand to a robot, and the federal and Texas rules that apply to automated texts as of December 2026.</p>
<!--fig:lifecycle-->"""),

            ("Why automate anything? The response-time problem", f"""<p>Because people forget, and the customer doesn’t wait. In 2011, researchers behind {SRC['lead']} audited 2,241 U.S. companies by sending them web inquiries. Only 37% replied within an hour, and the average response time among firms that replied at all was 42 hours, per {SRC['smart']}. In a larger dataset, firms that reached a lead within an hour were nearly seven times as likely to qualify it as firms that waited longer.</p>
<!--fig:speed-->
<p>That study is old. In accounts we’ve run around Houston, nothing about it has gotten less true. A homeowner in Spring with a dead AC in August fills out three forms and books whoever answers first. A bride planning a Woodlands wedding emails four venues and tours the two that wrote back that evening. Automation doesn’t replace the person who calls back. It buys that person time and makes sure nobody falls through on a busy day.</p>
<p>If response time is your biggest leak, our deeper post on {L('/blog/speed-to-lead-response-time-follow-up-crm/', 'speed to lead and follow-up')} covers staffing and call handling. The recipes below are the software side.</p>"""),

            ("The 10 recipes, at a glance", f"""<p>Here’s the whole set before the details. The “consent” column matters most: anything that promotes something by text needs written opt-in first.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>#</th><th>Automation</th><th>Trigger</th><th>Channel</th><th>Marketing consent needed?</th></tr></thead>
<tbody>
<tr><td>1</td><td>Instant form reply</td><td>Web form submitted</td><td>Email and text</td><td>Text: only if it promotes anything</td></tr>
<tr><td>2</td><td>Missed-call text-back</td><td>Unanswered call</td><td>Text</td><td>Keep it to their call, no promos</td></tr>
<tr><td>3</td><td>New-lead alert to staff</td><td>Form, call or chat</td><td>Internal text or app</td><td>No (it’s your own team)</td></tr>
<tr><td>4</td><td>Booking confirmation and reminders</td><td>Appointment booked</td><td>Text and email</td><td>No, if purely about the appointment</td></tr>
<tr><td>5</td><td>“On my way” text</td><td>Tech marked en route</td><td>Text</td><td>No, if purely informational</td></tr>
<tr><td>6</td><td>Review request</td><td>Job marked complete</td><td>Text or email</td><td>Email: no. Text: get opt-in</td></tr>
<tr><td>7</td><td>Estimate follow-up</td><td>Quote sent, not signed</td><td>Email, then a call</td><td>Email: CAN-SPAM rules</td></tr>
<tr><td>8</td><td>Subscriber welcome series</td><td>Joined email list</td><td>Email</td><td>They opted in; honor unsubscribes</td></tr>
<tr><td>9</td><td>Seasonal maintenance reminder</td><td>Date since last service</td><td>Email and text</td><td>Yes for text</td></tr>
<tr><td>10</td><td>Win-back offer</td><td>No visit in X months</td><td>Email and text</td><td>Yes for text</td></tr>
</tbody></table></div>
<p>“No” in that column means the message is about a transaction the customer started. Once you add a coupon, an upsell or “while we have you,” it’s marketing, and the rules in the last section apply. This isn’t legal advice, and a Texas attorney should look at any text program before it goes live.</p>"""),

            ("Recipes 1 to 3: catch the lead", f"""<h3>Recipe 1: Instant reply to a web form</h3>
<ul>
<li><b>Trigger:</b> someone submits your contact or quote form.</li>
<li><b>Action:</b> within a minute, send an email (and a text, if they checked a consent box) confirming you got it, what happens next and when a human will call.</li>
<li><b>Tool category:</b> your website form plus a CRM or email platform. Most form builders can do the email part alone.</li>
</ul>
<blockquote>Hi [first name], this is [business] in The Woodlands. We got your request about [service] and [name] will call you by [time window]. Need us sooner? Call [phone]. Reply STOP to opt out of texts.</blockquote>
<p>The promise of a specific time is the point. “We’ll be in touch soon” tells them to keep shopping.</p>
<h3>Recipe 2: Missed-call text-back</h3>
<ul>
<li><b>Trigger:</b> a call to your main line goes unanswered or to voicemail.</li>
<li><b>Action:</b> one text to the caller’s number within a minute or two.</li>
<li><b>Tool category:</b> a business phone system or call-tracking platform with text-back built in.</li>
</ul>
<blockquote>Sorry we missed you, this is [business]. We’re on a job and will call back within the hour. Reply here with what you need and we’ll get started. Reply STOP to opt out.</blockquote>
<p>Keep this text about their call. No coupon, no link to your spring special. Calls from landlines can’t receive it, so the callback still has to happen.</p>
<h3>Recipe 3: New-lead alert to whoever’s on duty</h3>
<ul>
<li><b>Trigger:</b> a form, chat, call or Facebook lead form comes in.</li>
<li><b>Action:</b> text or app alert to the person on call, with name, phone and the service. If nobody marks it handled in 15 minutes, alert a second person.</li>
<li><b>Tool category:</b> CRM, or an automation connector between your forms and your phones.</li>
</ul>
<p>This is the least glamorous recipe and the one we’d build first. A lead sitting in an inbox nobody checks on a Saturday is the most expensive lead you paid for. If you’re still choosing a system, start with our {L('/blog/crm-for-small-business/', 'small business CRM guide')}.</p>"""),

            ("Recipes 4 to 6: keep the job on track", f"""<h3>Recipe 4: Booking confirmation and reminders</h3>
<ul>
<li><b>Trigger:</b> an appointment is booked or changed.</li>
<li><b>Action:</b> confirmation right away, a reminder the day before and another two hours out, with a reply-to-reschedule option.</li>
<li><b>Tool category:</b> scheduling software, practice-management system or field-service software.</li>
</ul>
<blockquote>Reminder: [service] with [business] tomorrow, [day] at [time], at [address]. Reply C to confirm or R to reschedule. Reply STOP to opt out.</blockquote>
<p>Houston twist: if your customers drive into The Woodlands or Houston on I-45, 59/69 or the Grand Parkway, the two-hour reminder is where you mention parking or traffic. During spring break and the rodeo, we’d move the day-before reminder to two days before; no-shows climb when schedules are scrambled.</p>
<h3>Recipe 5: “On my way”</h3>
<ul>
<li><b>Trigger:</b> the tech taps “en route” in your field-service app.</li>
<li><b>Action:</b> a text with the tech’s name, photo if your software supports it, and a rough arrival window.</li>
<li><b>Tool category:</b> field-service software.</li>
</ul>
<blockquote>[Tech name] from [business] is on the way and should arrive around [time]. If something changes we’ll text you.</blockquote>
<p>Cheap to set up, and it heads off the “are you still coming?” call that ties up your office.</p>
<h3>Recipe 6: Review request after every job</h3>
<ul>
<li><b>Trigger:</b> job or visit marked complete.</li>
<li><b>Action:</b> two hours later, send your Google review link. One reminder three days later if they haven’t clicked. Then stop.</li>
<li><b>Tool category:</b> CRM, review platform or field-service software.</li>
</ul>
<blockquote>Thanks for choosing [business] today, [first name]. If [tech name] took good care of you, a Google review helps neighbors in [Spring/Katy/Conroe] find us: [link]</blockquote>
<p>Get the link in Google Business Profile under <b>Read reviews &gt; Get more reviews</b>, then copy it, per {SRC['revlink']}. Two rules matter here. Google prohibits offering discounts or freebies for reviews, per {SRC['revpolicy']}. And the {SRC['gating']} bars businesses from selectively soliciting positive reviews, so a “were you happy? yes goes to Google, no goes to us” funnel is out. Ask everyone. Our {L('/blog/complete-guide-google-reviews/', 'guide to Google reviews')} has the rest, and {L('/blog/fake-reviews-rule-local-businesses/', 'the FTC’s fake reviews rule')} covers the federal side.</p>
<!--fig:build-->"""),

            ("Recipes 7 to 10: turn one job into the next", f"""<h3>Recipe 7: Unsigned estimate follow-up</h3>
<ul>
<li><b>Trigger:</b> a quote is sent and not accepted.</li>
<li><b>Action:</b> email on day 2 (“any questions?”), a task for a human to call on day 5, a final email on day 14. Stop the moment they reply or sign.</li>
<li><b>Tool category:</b> CRM or estimating software.</li>
</ul>
<blockquote>Hi [first name], following up on the [project] estimate for your place in [Kingwood]. Happy to walk through options or adjust scope. Reply here or call [name] at [phone].</blockquote>
<p>Remodelers, pool builders and roofers lose more money here than anywhere else. The homeowner didn’t say no. They got busy, and the contractor who followed up got the job.</p>
<h3>Recipe 8: Welcome series for new subscribers</h3>
<ul>
<li><b>Trigger:</b> someone joins your email list.</li>
<li><b>Action:</b> three emails over about ten days: who you are, your most useful advice, then an offer.</li>
<li><b>Tool category:</b> email platform.</li>
</ul>
<p>Every marketing email needs your physical postal address and a working unsubscribe that you honor within 10 business days, per {SRC['canspam']}. The basics of building that list are in {L('/blog/email-marketing-basics/', 'our email marketing guide')}.</p>
<h3>Recipe 9: Seasonal maintenance reminder</h3>
<ul>
<li><b>Trigger:</b> months since the last service, or a fixed calendar date.</li>
<li><b>Action:</b> email (and text, for customers who opted in) inviting them to book.</li>
<li><b>Tool category:</b> CRM or field-service software.</li>
</ul>
<blockquote>[Business]: Houston summer starts early. Book your AC tune-up before the April rush: [link]. Reply STOP to opt out.</blockquote>
<p>This is where Houston’s weather does the selling. AC tune-ups in March, before the heat. Freeze prep for pipes, pools and irrigation in late November. Generator service and gutter cleaning in May, before hurricane season opens June 1. If you sell recurring maintenance, pair this with a plan; see {L('/blog/maintenance-plan-membership-marketing-home-services/', 'maintenance plan marketing')}.</p>
<h3>Recipe 10: Win-back offer</h3>
<ul>
<li><b>Trigger:</b> a customer hasn’t booked in 6, 9 or 12 months, depending on your cycle.</li>
<li><b>Action:</b> an email, then a text for those who opted in, with a reason to come back.</li>
<li><b>Tool category:</b> CRM, email or SMS platform, POS for restaurants and retail.</li>
</ul>
<blockquote>[Business] here. It’s been a while, [first name]. Your next [service] is [your price] through [date]: [link]. Reply STOP to opt out.</blockquote>
<p>This is pure marketing, so it needs written opt-in for text. It’s also the recipe most likely to annoy people, so cap it at one attempt per customer per season. More on keeping customers in {L('/blog/how-to-get-repeat-customers/', 'how to get repeat customers')}.</p>
<!--fig:priority-->"""),

            ("What should you not automate?", f"""<p>Some messages lose everything when a machine sends them. Our list, and it’s not long:</p>
<ul>
<li><b>Replies to negative reviews.</b> A canned “we’re sorry for your experience” under a detailed complaint reads worse than silence. Write each one; our post on {L('/blog/how-to-respond-to-negative-reviews/', 'responding to negative reviews')} shows how.</li>
<li><b>Complaints and refunds.</b> An auto-reply can say a person will call. The person has to call.</li>
<li><b>Anything during a storm.</b> When a hurricane or freeze is bearing down on Houston, pause every scheduled promotion. A “summer savings” text landing while half of Pearland has no power makes the news for the wrong reason. Build a pause switch into your hurricane plan.</li>
<li><b>Quotes on complex jobs.</b> Automated price ranges are fine for simple services. A foundation repair or a custom pool needs a person and a site visit.</li>
<li><b>Sensitive health details.</b> Clinics can automate reminders, but keep diagnoses and treatment out of texts and marketing tools. Our {L('/blog/hipaa-compliant-marketing-healthcare-houston/', 'HIPAA marketing guide')} covers this.</li>
<li><b>Condolences, apologies, thank-yous for big referrals.</b> These earn trust only when someone actually wrote them.</li>
</ul>
<!--fig:human-->
<p>A useful test: if the customer would be upset to learn a machine wrote it, a human should write it.</p>"""),

            ("What are the rules for automated marketing texts in Texas?", f"""<p>These are the rules as of December 31, 2026. They changed twice this year, so check again before you launch anything.</p>
<p><b>Federal consent.</b> The FCC’s rule at {SRC['cfr']} requires prior express written consent for telemarketing calls and texts sent with an autodialer or prerecorded voice to cell phones, and bars telephone solicitations before 8 a.m. or after 9 p.m. local time. In February 2026, the Fifth Circuit (which covers Texas) held in <i>Bradford v. Sovereign Pest Control of TX</i> that the statute itself doesn’t require <i>written</i> consent for those calls, per {SRC['bradford']}. Don’t build on that: carriers still require documented opt-in for business texting, and other courts see it differently.</p>
<p><b>Opt-outs, new as of November 25, 2026.</b> The FCC’s revised revocation rules took effect Nov. 25, 2026, replacing the old “revoke all” rule that had been delayed to January 2027, per {SRC['revoke']}. A marketing opt-out still stops all your marketing. An opt-out from informational texts, such as appointment reminders, can be treated as covering only that category. You may name exclusive opt-out methods, such as reply words, if you disclose them clearly, and texters must honor all seven standard words (STOP, QUIT, END, REVOKE, OPT OUT, CANCEL, UNSUBSCRIBE), per {SRC['manatt']}. You have no more than 10 business days to honor a request. Your software should do it instantly.</p>
<p><b>Texas SB 140.</b> Since Sept. 1, 2025, Texas’s telephone solicitation law covers texts. After a November 2025 court order, the {SRC['sos']} says businesses texting people who gave prior consent don’t need to file the registration (which carries a $200 fee and a $10,000 security). {SRC['nlr140']} notes cold texting and purchased lists remain squarely covered, and that Texas Chapter 301 limits solicitation calls to 9 a.m. to 9 p.m. Monday through Saturday and noon to 9 p.m. on Sunday. {SRC['klg']} cautions that the order isn’t binding precedent.</p>
<!--fig:rules-->
<p>Our practical setting for automated marketing texts in Houston and The Woodlands: 10 a.m. to 8 p.m. on weekdays and Saturday, after noon on Sunday, in the customer’s time zone. The full setup, including carrier registration, is in our {L(SMS, 'Texas SMS marketing guide')}.</p>"""),

            ("How to set up your first automation this month", f"""<p>Pick one recipe. For most service businesses it’s recipe 3 (the lead alert) or recipe 1 (the instant reply). Write the message in plain words, the way you’d text a neighbor. Set the guardrails: send window, stop conditions, who gets alerted when it fails. Then test it on your own phone, on a weekend, from a number that isn’t in your system.</p>
<p>What to watch each month:</p>
<ul>
<li>Time from lead to first human contact (should drop to minutes).</li>
<li>Reply rate on each automated text.</li>
<li>Opt-out rate. Above a few percent on any message, rewrite it or send it less.</li>
<li>Reviews per month after recipe 6 goes live.</li>
<li>Estimates closed after recipe 7, compared with the quarter before.</li>
</ul>
<p>Connect the forms and calls to your analytics so you know which ads feed the automations; our guide to {L('/blog/track-form-submissions-phone-calls-ga4-google-ads/', 'tracking form submissions and phone calls')} covers that. And if your website form is the weak link, our {L('/services/web-design-seo-pr/', 'web design team')} builds forms that hand off cleanly to a CRM.</p>
<p>If leads are coming in and slipping away before anyone calls back, <a href="/contact/">get in touch</a> and tell us how they arrive today; a senior strategist will map which of these recipes to build first for your business.</p>"""),
        ],
        "faq": [
            ("What is the easiest marketing automation for a small business to start with?",
             "An instant reply to your website contact form is the easiest and usually pays off fastest. Most form tools and CRMs can send a confirmation email within a minute that says what happens next and when someone will call. Pair it with an alert to whoever is on duty so a person follows up quickly. Both take an afternoon to set up and need no new software for many businesses."),
            ("Do I need consent to send automated appointment reminder texts in Texas?",
             "Appointment reminders that only cover the booking the customer made are informational, not telemarketing, so the strict written-consent rule for marketing texts does not apply in the same way. Keep them free of promotions, identify your business and include an opt-out. Once a reminder includes an offer or upsell, treat it as marketing and get written opt-in first. Confirm details with a Texas attorney."),
            ("Can I automatically send review requests only to happy customers?",
             "No. Google’s policy for Maps content says businesses may not selectively solicit positive reviews, so a survey that sends only happy customers to Google and unhappy ones to a private form violates it. Google also prohibits offering discounts or freebies for reviews. Send the same review request to every customer after the job, and handle complaints with a phone call."),
            ("Is a missed-call text-back legal?",
             "A single text replying to someone who just called your business, about their call, is generally treated as a response to their inquiry rather than a marketing message. Keep it limited to the call: say you missed them and when you will call back. Do not add coupons or promotions, include an opt-out, and stop if they reply STOP. Anything promotional needs written consent."),
            ("How much does marketing automation software cost for a small business?",
             "It depends on what you already have. Many CRMs, scheduling tools and field-service platforms include reminders, review requests and form replies in plans you may already pay for, and several email platforms offer free tiers for small lists. Texting adds per-message carrier fees and registration. Before buying a new tool, check which of the ten recipes your current software can already run."),
        ],
        "figures": {
            "lifecycle": {
                "type": "funnel",
                "title": "Where the 10 recipes sit",
                "stages": [["Inquiry", "Recipes 1-3"], ["Booked", "Recipes 4-5"], ["Job done", "Recipe 6"], ["Quote pending", "Recipe 7"], ["Repeat customer", "Recipes 8-10"]],
                "alt": "Funnel showing where ten marketing automations fit in a customer lifecycle for Houston and The Woodlands small businesses",
                "caption": "Most businesses automate the bottom of this funnel first. The money leaks at the top.",
            },
            "speed": {
                "type": "stats",
                "title": "What slow follow-up looked like in the study",
                "stats": [["2,241", "U.S. companies sent test web inquiries"], ["37%", "replied within an hour"], ["42 hrs", "average reply time among firms that replied"], ["7x", "more likely to qualify a lead reached within an hour"]],
                "note": "Source: Oldroyd, McElheran and Elkington, HBR 2011, via SmartCompany",
                "alt": "Stats on lead response time that make marketing automation worth it for Houston and The Woodlands small businesses",
                "caption": "Recipes 1 to 3 exist to close this gap. A person still has to call.",
            },
            "build": {
                "type": "steps",
                "title": "Building any recipe, step by step",
                "sub": "The same five steps whether it’s a reminder or a review request",
                "steps": [["Pick the trigger", "One event in one system: form submitted, job closed, quote sent."], ["Write the message", "Plain words, your business name, a clear next step, opt-out on texts."], ["Set guardrails", "Send window, stop rules, storm pause, who hears about failures."], ["Test it", "From an outside phone, on a weekend, with a fake lead."], ["Review monthly", "Reply, opt-out and booking rates. Rewrite what underperforms."]],
                "alt": "Five steps to build a marketing automation for a small business in Houston and The Woodlands",
                "caption": "Step three is the one people skip, and it’s the one that keeps you out of trouble.",
            },
            "priority": {
                "type": "bars",
                "title": "Which recipes to build first",
                "sub": "Our rough impact-for-effort score, out of 10, for a typical service business",
                "items": [["3. New-lead alert", 10, "10"], ["1. Instant form reply", 9, "9"], ["6. Review request", 9, "9"], ["7. Estimate follow-up", 8, "8"], ["4. Reminders", 8, "8"], ["2. Missed-call text", 7, "7"], ["9. Seasonal reminder", 6, "6"], ["10. Win-back", 4, "4"]],
                "highlight": [0, 1, 2],
                "note": "Illustrative example based on our experience, not a benchmark",
                "alt": "Bar chart ranking marketing automations by impact for Houston and The Woodlands service businesses",
                "caption": "Restaurants and retail would rank recipes 8 and 10 higher. Contractors, recipe 7.",
            },
            "human": {
                "type": "compare",
                "title": "Automate it, or keep a person on it",
                "neutral": True,
                "left": {"title": "Let software send it", "items": ["Form confirmations", "Appointment reminders", "Tech on-the-way texts", "Review requests to everyone", "Seasonal maintenance nudges"]},
                "right": {"title": "A person writes it", "items": ["Replies to bad reviews", "Complaints and refunds", "Messages during a storm", "Quotes on complex jobs", "Thank-yous for big referrals"]},
                "alt": "Comparison of messages to automate and messages to keep human for small businesses in Houston and The Woodlands",
                "caption": "Both columns matter. The right one is where customers decide if they trust you.",
            },
            "rules": {
                "type": "checklist",
                "title": "Before any automated marketing text goes out",
                "sub": "Federal and Texas rules as of December 2026. Not legal advice.",
                "items": ["Written opt-in on file, separate from purchase", "Business name in every message", "Opt-out words disclosed and honored instantly", "All seven standard opt-out words work", "Sent 10 a.m. to 8 p.m.; Sundays after noon", "No purchased or scraped lists, ever", "Number registered with carriers (10DLC or toll-free)", "Storm pause switch ready for hurricane season"],
                "alt": "Checklist of TCPA and Texas SB 140 rules for automated marketing texts sent by Houston and The Woodlands businesses",
                "caption": f"Opt-out rules per {SRC['revoke']}; Texas registration per the {SRC['sos']}.",
            },
        },
    },

    # ------------------------------------------------------------------ post 2: free marketing tools directory
    {
        "slug": "free-marketing-tools-small-business",
        "title": "Free Marketing Tools for Small Businesses (That Are Actually Free)",
        "seo_title": "Free Marketing Tools for Small Business (Actually Free)",
        "desc": "A directory of free marketing tools for small businesses, with what each free tier really includes, checked on official pricing pages in December 2026.",
        "category": "Strategy",
        "icons": ["Google Business Profile", "Google Analytics", "Search Console"],
        "art": "b2",
        "hero": "tools",
        "hero_alt": "Illustration of tools for free marketing tools for small businesses in Houston and The Woodlands",
        "related": ["how-to-market-a-small-business-with-no-money", "google-analytics-4-for-beginners", "apple-business-connect-bing-places-houston"],
        "sections": [
            (None, f"""<p>The myth: “free” marketing tools are trials in disguise, and you’ll be paying by March. Some are. But a handful of the most useful tools a small business can have cost nothing at any size, because the companies behind them want your business information on their platforms or want you to buy ads later. Those are the ones to set up first.</p>
<p><b>The short answer:</b> the marketing tools that are truly free for a small business are Google Business Profile, Apple Business, Bing Places, Google Analytics, Search Console, Microsoft Clarity and Google Trends. Email, CRM, design and scheduling tools have free tiers with real limits. Brevo, MailerLite, HubSpot, Canva and Buffer have the most usable ones.</p>
<p>We checked every free tier below on the company’s own pricing or help page in December 2026, and we list the catch for each. Free plans change without much warning, so check the page before you build your business around one.</p>"""),

            ("How we decided what counts as “actually free”", f"""<p>A tool made this list if a Houston or The Woodlands business with one location could use it for a year without paying and still get real work done. We left out free trials, “free” plans that can’t send, publish or export anything, and tools that need a credit card to see basic features (with one exception, flagged below).</p>
<p>We sorted them by job, in the order a customer meets your business: they find you, visit your site, get in touch, hear from you again and, ideally, come back.</p>
<!--fig:stack-->
<p>If your budget is literally zero this year, pair this list with our post on {L('/blog/how-to-market-a-small-business-with-no-money/', 'marketing a small business with no money')}, which covers the tactics. This page is the toolbox.</p>"""),

            ("Getting found: listings that cost nothing", f"""<h3>Google Business Profile</h3>
<p><b>Free tier:</b> all of it. Per {SRC['gbp']}, “creating a Business Profile and listing your business on Google is free.” Hours, photos, services, posts, reviews, messages and performance data are included.</p>
<p><b>The catch:</b> none in price. The cost is upkeep, and scam callers who claim you must pay to “verify” or “keep” your listing. You never have to. For most local businesses around Houston, this is the most valuable free marketing asset there is; our post on {L('/blog/google-business-profile-number-one-asset/', 'why your Business Profile matters most')} explains why.</p>
<h3>Apple Business (formerly Apple Business Connect)</h3>
<p><b>Free tier:</b> your Apple Maps place card, photos, hours and actions. Apple Business replaced Business Connect on April 14, 2026, and the core platform is free, per {SRC['apple']}.</p>
<p><b>The catch:</b> verification can take days, and Apple Maps ads inside it are paid and optional. Skip those at first. iPhone users in Sugar Land and The Woodlands use Apple Maps whether you’ve claimed your listing or not.</p>
<h3>Bing Places for Business</h3>
<p><b>Free tier:</b> your listing on Bing and Bing Maps, with an import from Google to save time. Microsoft rebuilt it in October 2025, per {SRC['bing']}.</p>
<p><b>The catch:</b> smaller audience. It still feeds Microsoft’s search and AI answers, and setup takes under an hour if your Google profile is clean. Our {L('/blog/apple-business-connect-bing-places-houston/', 'Apple Business and Bing Places guide')} walks through both.</p>"""),

            ("Measuring: what’s working on your website", f"""<h3>Google Analytics 4</h3>
<p><b>Free tier:</b> the standard version. {SRC['ga']} describes it as offering the tools “free of charge.” The paid version, Analytics 360, is built for enterprises with huge traffic.</p>
<p><b>The catch:</b> it’s free and confusing. Out of the box it won’t tell you which visits turned into calls or form fills until you set up key events. Our {L('/blog/google-analytics-4-for-beginners/', 'GA4 for beginners guide')} covers the setup that matters.</p>
<h3>Google Search Console</h3>
<p><b>Free tier:</b> everything. {SRC['gsc']} shows which searches your site appears for, how often people click and which pages Google has trouble indexing. Google doesn’t charge for it.</p>
<p><b>The catch:</b> it only reports organic Google search, and it takes a few days to collect data after you verify. Start with our {L('/blog/google-search-console-for-beginners/', 'Search Console guide')}.</p>
<h3>Microsoft Clarity</h3>
<p><b>Free tier:</b> heatmaps and session recordings, “free forever” with “no limits on traffic,” per {SRC['clarity']}.</p>
<p><b>The catch:</b> recordings capture real visitors, so update your privacy policy and make sure form fields with sensitive data are masked. Medical and dental practices should talk to their compliance person before turning it on. For everyone else, watching ten recordings of people trying to book on your phone layout is the cheapest usability test there is.</p>"""),

            ("Research: what people search for", f"""<h3>Google Trends</h3>
<p><b>Free tier:</b> all of it, no account needed for basic use. It shows relative interest over time and by place, down to the Houston metro.</p>
<p><b>The catch:</b> it shows shape, not volume. A 100 is the peak for your chosen term, place and time, not a number of searches. We wrote a full walkthrough: {L('/blog/how-to-use-google-trends-for-business/', 'how to use Google Trends for your business')}.</p>
<h3>Google Ads Keyword Planner</h3>
<p><b>Free tier:</b> keyword ideas and search volume estimates. Using it doesn’t cost anything.</p>
<p><b>The catch, and the exception to our rule:</b> it lives inside Google Ads, and {SRC['kwp']} says you must complete account setup with billing information to reach basic features. You don’t have to run a campaign. Just don’t leave a test campaign switched on. Our {L('/blog/keyword-research-for-small-business/', 'keyword research guide')} shows how to use it without spending.</p>"""),

            ("Email: the free tiers compared", f"""<p>This is where “free” varies most. All three of the big free plans keep their logo in your emails, and all three pause sending if you go over.</p>
<!--fig:emailcap-->
<h3>Brevo</h3>
<p><b>Free tier:</b> up to 300 emails a day and up to 100,000 stored contacts, with no time limit, per {SRC['brevo']}. Automations can include up to 2,000 unique contacts.</p>
<p><b>The catch:</b> the daily cap. A campaign to 1,000 people goes to 300 on the scheduled day and the rest have to be requeued over the following days. One user only, no landing pages, and a “Sent with Brevo” sticker that can’t be removed.</p>
<h3>MailerLite</h3>
<p><b>Free tier:</b> 250 subscribers, 2,500 emails a month, two user seats, three automations of up to five steps, two landing pages and three signup forms, per {SRC['ml']}.</p>
<p><b>The catch:</b> go over 250 active subscribers and sending pauses, campaigns and automations both. The MailerLite logo stays.</p>
<h3>Mailchimp</h3>
<p><b>Free tier:</b> 250 contacts, 500 sends a month (250 a day), one seat and one audience, per {SRC['mc']}.</p>
<p><b>The catch:</b> no automation flows on the free plan, limited templates, branding stays and email support ends after 30 days. It’s the best-known name and, as of December 2026, the thinnest of these free plans.</p>
<!--fig:limits-->
<p>Whichever you pick, every marketing email still needs your postal address and a working unsubscribe. The basics are in {L('/blog/email-marketing-basics/', 'our email marketing guide')}.</p>"""),

            ("CRM, forms and booking", f"""<h3>HubSpot free CRM</h3>
<p><b>Free tier:</b> up to two users, 1,000 contacts, 2,000 marketing email sends a month with HubSpot branding, one personal meetings link, live chat with branding and up to 30 landing pages, per {SRC['hs']}.</p>
<p><b>The catch:</b> the contact and record caps are low for a business with years of customers, and the jump to paid plans is steep once you want automation. It’s a strong place to start tracking leads; our {L('/blog/crm-for-small-business/', 'CRM guide for small businesses')} compares it with the alternatives.</p>
<h3>Calendly</h3>
<p><b>Free tier:</b> one event type, one connected calendar, one-on-one scheduling and a customizable booking page, per {SRC['cal']}.</p>
<p><b>The catch:</b> automated reminders are on paid plans, and one event type means one kind of appointment. Fine for a consultant doing free consultations in The Woodlands; too thin for a salon.</p>"""),

            ("Design and social media", f"""<h3>Canva Free</h3>
<p><b>Free tier:</b> more than 1.6 million templates, more than 4.7 million photos, videos, graphics and audio files, and 5GB of storage, per {SRC['canva']}.</p>
<p><b>The catch:</b> the best templates and features sit behind Pro, listed at US$144 a year for one person when we checked. The bigger catch is sameness. Your Houston competitors are using the same top templates, so change fonts, colors and photos until it looks like you. Our {L('/services/creative-branding/', 'creative and branding team')} can give you a brand kit to build from.</p>
<h3>Buffer</h3>
<p><b>Free tier:</b> three social channels, 10 scheduled posts per channel at a time (slots refill as posts publish), one user and 30 days of insights, per {SRC['buffer']}.</p>
<p><b>The catch:</b> ten queued posts per channel means scheduling about two weeks ahead at a normal pace, not a month.</p>
<h3>Meta Business Suite</h3>
<p><b>Free tier:</b> scheduling and inbox for your Facebook Page, Instagram account and WhatsApp Business. It’s free to use, per {SRC['mbs']}.</p>
<p><b>The catch:</b> it only covers Meta’s apps, and it will keep suggesting you boost posts. Boosting is rarely the best use of an ad dollar; we explain why in {L('/blog/facebook-instagram-ads-local-businesses/', 'our guide to Facebook and Instagram ads')}.</p>"""),

            ("The full directory", f"""<p>Everything above, in one table. Free-tier details are from each company’s official page in December 2026.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Category</th><th>Tool</th><th>What the free tier includes</th><th>The catch</th></tr></thead>
<tbody>
<tr><td>Listings</td><td>Google Business Profile</td><td>Everything</td><td>Upkeep; scam “verification” calls</td></tr>
<tr><td>Listings</td><td>Apple Business</td><td>Maps place card, photos, hours, actions</td><td>Slow verification; Maps ads are paid</td></tr>
<tr><td>Listings</td><td>Bing Places</td><td>Bing and Bing Maps listing, Google import</td><td>Smaller audience</td></tr>
<tr><td>Measurement</td><td>Google Analytics 4</td><td>Standard version</td><td>Needs key events set up to be useful</td></tr>
<tr><td>Measurement</td><td>Search Console</td><td>Everything</td><td>Organic Google search only</td></tr>
<tr><td>Measurement</td><td>Microsoft Clarity</td><td>Heatmaps, recordings, no traffic cap</td><td>Privacy policy and masking</td></tr>
<tr><td>Research</td><td>Google Trends</td><td>Everything</td><td>Relative interest, not volume</td></tr>
<tr><td>Research</td><td>Keyword Planner</td><td>Ideas and volume estimates</td><td>Needs a Google Ads account with billing</td></tr>
<tr><td>Email</td><td>Brevo</td><td>300 emails a day, 100,000 contacts</td><td>Daily cap, one user, sticker</td></tr>
<tr><td>Email</td><td>MailerLite</td><td>250 subscribers, 2,500 emails a month</td><td>Sending pauses past 250</td></tr>
<tr><td>Email</td><td>Mailchimp</td><td>250 contacts, 500 sends a month</td><td>No automation flows</td></tr>
<tr><td>CRM</td><td>HubSpot</td><td>2 users, 1,000 contacts, 2,000 sends a month</td><td>Low caps; steep paid jump</td></tr>
<tr><td>Booking</td><td>Calendly</td><td>One event type, one calendar</td><td>No reminders on free</td></tr>
<tr><td>Design</td><td>Canva</td><td>1.6M+ templates, 5GB storage</td><td>Best assets are Pro; sameness</td></tr>
<tr><td>Social</td><td>Buffer</td><td>3 channels, 10 queued posts each</td><td>About two weeks of queue</td></tr>
<tr><td>Social</td><td>Meta Business Suite</td><td>Scheduling and inbox for Meta apps</td><td>Meta apps only; boost nudges</td></tr>
</tbody></table></div>"""),

            ("“Free” tools we’d skip", f"""<p>A few kinds of free offers cost more than they save.</p>
<ul>
<li><b>Free website builders on a subdomain.</b> A site at yourbusiness.somebuilder.com with the builder’s ads on it tells customers you’re temporary. A domain costs a few dollars a month. Pay for that, even if nothing else.</li>
<li><b>“Free” listing management.</b> Services that offer to push your info to dozens of directories for free often hold the listings hostage when you stop paying for something else. Google, Apple and Bing are the three that matter most, and you can manage them yourself.</li>
<li><b>Free SEO audits from strangers.</b> An unsolicited email with a “free report” showing 87 errors is a sales pitch built from a template. Search Console tells you what Google actually sees.</li>
<li><b>Free trials that need a card and auto-renew.</b> Fine if you set a calendar reminder. Not fine if you forget, and most of us forget.</li>
</ul>
<p>One Houston-specific habit makes the free listings worth even more. When a hurricane or a freeze shuts you down for a day, update special hours on Google, Apple and Bing the same afternoon. Customers in Kingwood or Pearland checking if you’re open will see it on whichever map their phone opens, and it costs nothing.</p>"""),

            ("Which free marketing tools should a small business set up first?", f"""<p>The listings and the measurement tools, in that order. They cost nothing, they don’t expire, and everything else works better once they’re in place. Email and CRM come next, once you have a reason to collect contacts.</p>
<!--fig:order-->
<p>Spread it over a month. A Conroe plumber or a Tomball boutique can do all of it in a few evenings, but rushing the listings is how you end up with three different phone numbers across Google, Apple and Bing. Use the exact same name, address and phone everywhere, and tag your website links with UTM parameters so you can tell the traffic apart later (see {L('/blog/utm-parameters-explained/', 'UTM parameters explained')}).</p>"""),

            ("When does free stop being free?", f"""<p>Usually at one of three moments: your list passes the contact cap, you need a second person to log in, or you want automation. That’s the point to compare paid plans, not before.</p>
<!--fig:freepaid-->
<p>Before you sign up for any free tool, run through this list. It takes two minutes and saves the day you need to leave.</p>
<!--fig:before-->
<p>The tools are the easy part. Most businesses we talk to in Houston and The Woodlands already have half of these set up and none of them connected: a Business Profile nobody updates, an Analytics account nobody opens, an email list that hasn’t heard from them since 2024. If that sounds familiar and you’d rather have a plan than another login, <a href="/contact/">get in touch</a> and tell us what you’re working with; a senior strategist will lay out which free tools to keep and where paid spend would actually move the needle.</p>"""),
        ],
        "faq": [
            ("What is the best free email marketing tool for a small business in 2027?",
             "It depends on list size. Brevo’s free plan stores up to 100,000 contacts but caps sending at 300 emails a day. MailerLite allows 250 subscribers and 2,500 emails a month with basic automations. Mailchimp’s free plan allows 250 contacts and 500 sends a month without automation flows. For a small list that needs a welcome series, MailerLite is the most complete; for a larger list, Brevo."),
            ("Is Google Business Profile really free?",
             "Yes. Google says creating a Business Profile and listing your business on Google is free, and there is no paid tier for the listing itself. Calls claiming you must pay to verify, keep or rank your listing are scams. You can pay for Google Ads or Local Services Ads separately, but your profile, posts, photos, reviews and performance data cost nothing to use."),
            ("Do I need a credit card to use Google Keyword Planner?",
             "In practice, yes. Keyword Planner lives inside Google Ads, and Google’s help page says you must complete account setup, including billing information, to access basic features such as keyword ideas. You do not have to run a campaign or spend money. Pause or remove any draft campaign Google creates during setup so nothing starts spending by accident."),
            ("Is Canva free for commercial use by a small business?",
             "Canva Free includes more than 1.6 million templates and millions of photos, graphics and audio files you can use in business designs, subject to Canva’s content license. Pro elements are marked and require a paid plan. If you plan to trademark a logo, read Canva’s license first and talk to an attorney, because a logo built from shared template elements may be hard to protect as yours alone."),
            ("Are free marketing tools safe for customer data?",
             "Reputable free tools from Google, Microsoft, HubSpot and the major email platforms use the same security as their paid plans, but you are still responsible for what you collect. Use your business email as the owner login, turn on two-step verification, keep a current export of your contacts and avoid putting sensitive health or financial details into marketing tools."),
        ],
        "figures": {
            "stack": {
                "type": "funnel",
                "title": "Where each free tool does its job",
                "stages": [["Found", "Google, Apple, Bing listings"], ["Visit", "Analytics, Clarity"], ["Get in touch", "HubSpot, Calendly"], ["Hear from you", "Brevo, MailerLite"], ["Come back", "Email plus social"]],
                "alt": "Funnel of free marketing tools by customer stage for small businesses in Houston and The Woodlands",
                "caption": "Fill the top first. Email tools do nothing for a business nobody can find.",
            },
            "emailcap": {
                "type": "bars",
                "title": "How much each free email plan can send",
                "sub": "Maximum emails in a 30-day month on the free tier, December 2026",
                "items": [["Brevo (300 a day)", 9000, "~9,000"], ["MailerLite", 2500, "2,500"], ["HubSpot", 2000, "2,000"], ["Mailchimp", 500, "500"]],
                "highlight": [0],
                "note": "Sources: official pricing and help pages. Brevo figure is 300 a day times 30, our math.",
                "alt": "Bar chart comparing free email marketing plan send limits for small businesses in Houston and The Woodlands",
                "caption": "Brevo sends the most but caps each day. MailerLite gives the most per month without a daily cap.",
            },
            "limits": {
                "type": "stats",
                "title": "The numbers that end a free plan",
                "stats": [["250", "contacts on Mailchimp and MailerLite Free"], ["300/day", "Brevo’s daily send cap"], ["1,000", "contacts in HubSpot’s free CRM"], ["2", "users on HubSpot Free; 1 on Brevo"]],
                "note": "Sources: Mailchimp, MailerLite, Brevo and HubSpot pages, December 2026",
                "alt": "Stats on free marketing tool limits for small businesses in Houston and The Woodlands",
                "caption": "Know which cap you’ll hit first. For most local businesses, it’s contacts.",
            },
            "order": {
                "type": "steps",
                "title": "A free marketing stack in four weeks",
                "sub": "One evening or two per week",
                "steps": [["Week 1", "Claim and fill out Google Business Profile, Apple Business and Bing Places."], ["Week 2", "Install Analytics and Clarity; verify Search Console; mark calls and forms as key events."], ["Week 3", "Set up HubSpot free CRM and a contact form that feeds it."], ["Week 4", "Pick an email tool, import customers who opted in, send one useful email."]],
                "alt": "Four-week setup plan for free marketing tools for a small business in Houston and The Woodlands",
                "caption": "Same name, address and phone on every listing, or the map pack gets confused.",
            },
            "freepaid": {
                "type": "compare",
                "title": "Staying free vs. paying for a plan",
                "neutral": True,
                "left": {"title": "Stay on free tiers", "items": ["Under 250 to 1,000 contacts", "One person runs marketing", "Occasional newsletters", "Manual follow-up is manageable", "Budget is better spent on ads"]},
                "right": {"title": "Time to pay", "items": ["List outgrew the contact cap", "Two or more people need logins", "Welcome and win-back automation", "Logo-free, branded emails matter", "Reminders and texts to cut no-shows"]},
                "alt": "Comparison of when to stay on free marketing tools and when to pay for small businesses in Houston and The Woodlands",
                "caption": "Neither column is wrong. Pay when a limit costs you customers, not before.",
            },
            "before": {
                "type": "checklist",
                "title": "Before you sign up for any free tool",
                "sub": "Two minutes now saves a mess later",
                "items": ["Sign up with a business email you control", "Turn on two-step verification", "Add a second admin from your team", "Check how to export your data", "Read what pauses at the limit", "Note the paid price at your size", "Write down where the login lives"],
                "alt": "Checklist for small businesses in Houston and The Woodlands before signing up for free marketing tools",
                "caption": "The tool is free. Losing access to five years of customer emails is not.",
            },
        },
    },

    # ------------------------------------------------------------------ post 3: Google Trends walkthrough
    {
        "slug": "how-to-use-google-trends-for-business",
        "title": "How to Use Google Trends for Your Business (With Houston Examples)",
        "seo_title": "How to Use Google Trends for Business (Houston Examples)",
        "desc": "A hands-on Google Trends walkthrough for Houston businesses: filter to the Houston metro, compare terms, read rising searches and five practical uses.",
        "category": "SEO",
        "icons": ["Google", "Google Ads", "Search Console"],
        "art": "b6",
        "hero": "growth",
        "hero_alt": "Illustration of a rising line for using Google Trends for a business in Houston and The Woodlands",
        "related": ["keyword-research-for-small-business", "seasonal-marketing-greater-houston", "houston-marketing-calendar-2027"],
        "sections": [
            (None, f"""<p>Say you run a pool service in Cypress, and every year you start your spring ads the week the phone starts ringing. Which means every year you start a few weeks late. The people who searched first already booked someone else.</p>
<p>Google Trends would have shown you when that curve starts to climb in the Houston area, for free, in about five minutes.</p>
<p><b>The short answer:</b> to use Google Trends for your business, go to trends.google.com, open Explore, type your service, set the location to the Houston metro and the time range to five years. The line shows when interest rises and falls. Compare wording options, then check rising searches for new ideas. Use it for timing and wording, not volume.</p>
<p>Below is the hands-on version, with the menus as they work in December 2026, and five ways a Houston or The Woodlands business can use it. Every chart here is an illustration of a pattern, not real Trends data. Run your own searches; that’s the point.</p>"""),

            ("What Google Trends actually measures", f"""<p>This trips up almost everyone, so it comes first. Google Trends doesn’t count searches. Per {SRC['trendsfaq']}, it takes a sample of Google searches, divides each data point by total searches in that place and time, and scales the result from 0 to 100.</p>
<p>So 100 means “the highest point of interest for this term, in this place, in this time range.” It doesn’t mean 100 searches, and it doesn’t mean the term is popular. A tiny niche can hit 100. A term with too little volume shows as 0, and low-interest terms get noisy, with small random wobbles.</p>
<!--fig:scale-->
<p>Two consequences. You can’t compare a 60 in one chart with a 60 in another chart, because each chart has its own 100. And you can compare the shape of a line against itself across seasons, which is exactly what most local businesses need.</p>"""),

            ("How to use Google Trends, step by step", f"""<p>Google is moving everyone to a redesigned Explore page. It added a Gemini side panel and doubled the rising queries it shows, per {SRC['trendsblog']} in January 2026, and {SRC['sej']} reported in December 2026 that the classic Explore page is being retired, with no date set. The steps below work on the new page; classic users will find the same controls in slightly different spots.</p>
<!--fig:walk-->
<h3>1. Search a topic or a term</h3>
<p>Type your service in the Explore box. Google will often suggest a <b>topic</b> (with a label like “Topic” or a category under it) as well as the plain <b>search term</b>. Per {SRC['trendscompare']}, topics group related searches about the same concept in any language, while terms match the words you typed. Use topics for the big picture. Use exact terms when you’re choosing ad or page wording.</p>
<h3>2. Set the location to the Houston metro</h3>
<p>Change the location from United States to Texas, then to the Houston metro. {SRC['trendsregion']} describes the map route: click the United States, click a state, then click a metro area. Google only offers metros for some countries; the U.S. is one of them.</p>
<h3>3. Pick a time range</h3>
<p>Past 5 years for seasonality, past 12 months for this year’s pattern, past 90 days or 30 days for something happening now. Per the FAQ, ranges of 30 days or longer use UTC, and short ranges use your local time zone.</p>
<h3>4. Add comparisons</h3>
<p>The new Explore page lets you compare up to eight groups of terms, with up to 50 terms in each group; classic Explore allows five groups of up to 25, per {SRC['trendscompare']}. You can also give each line its own location or date range, which is how you put Houston and Dallas on the same chart.</p>
<h3>5. Read the associated searches</h3>
<p>Scroll below the chart. What used to be “Related topics” and “Related queries” is now called <b>Associated searches</b>, per {SRC['trendsrelated']}: up to 25 topics and up to 50 queries. <b>Top</b> ranks the most searched. <b>Rising</b> ranks by growth versus the previous period, and <b>Breakout</b> means interest jumped 5,000% or more.</p>
<h3>6. Narrow by category or search type when a word means two things</h3>
<p>Some words are ambiguous. “Pool” covers swimming pools and billiards; “Rockets” covers the team and actual rockets, which in Houston matters. The category filter narrows results to one subject, such as Home &amp; Garden for the pool company. Trends also lets you switch from web search to YouTube, Google Shopping, News or Image search (classic Explore has it as a dropdown under the search box). YouTube is worth a look if you’re deciding what how-to videos to make, since people search there differently than on Google.</p>
<h3>7. Use the quick comparisons, carefully</h3>
<p>The new page shows chips comparing a term’s average interest with the previous period, and for short ranges with the same period a year earlier, per {SRC['sej']}. The Gemini panel can suggest related terms to add. Treat both as prompts to look closer, not conclusions.</p>"""),

            ("A worked example: a med spa in The Woodlands", f"""<p>Here’s how the steps fit together, as a hypothetical. Say you own a med spa near Market Street and you’re planning next year’s promotions.</p>
<p>First, you search the topic for your main injectable treatment, Houston metro, past five years. The line is fairly steady, with modest bumps before the holidays and in spring, ahead of wedding and graduation season. That tells you not to cut your ad budget in summer, and to have your spring offer live by early March rather than April.</p>
<p>Second, you compare three exact terms your clients use. One wording clearly sits on top in the Houston area, so it goes in your Google Ads headlines and your service page title.</p>
<p>Third, you open Rising for the past 90 days and spot a treatment name you don’t offer yet climbing fast. Before adding it, you run use 5 below: five years, Houston versus the U.S. If it’s been climbing steadily for two years, it’s worth a conversation with your medical director. If it appeared last month, you write a blog post explaining it and wait.</p>
<p>Total time: about twenty minutes. None of it required a number of searches, only the shape of the lines. Our {L('/blog/med-spa-marketing-the-woodlands-houston/', 'med spa marketing guide')} covers what to do with those decisions.</p>"""),

            ("How big is the Houston metro in Google Trends?", f"""<p>Bigger than the city. The metro option covers the Houston media market, so searches from The Woodlands, Conroe, Katy, Sugar Land, Pearland and the coast all count toward it. You can’t filter to The Woodlands alone. Below the map, Trends sometimes lists individual cities in the metro when they have enough searches, and smaller ones simply don’t appear.</p>
<!--fig:metro-->
<p>That’s fine for timing. Seasonal patterns in Spring and Sugar Land move together, since the heat, the freezes and the school calendars are shared. It’s less useful for questions like “is there more demand in Magnolia than Tomball?” For those, your own call data, Search Console’s query report and Google Ads location reports are better tools. Our post on {L('/blog/houston-growth-corridors-new-customers-2027/', 'Houston’s growth corridors')} covers where new households are actually landing.</p>"""),

            ("5 practical uses for a Houston business", f"""<p>Here are the five we use most, with the settings for each. They’re quick, and every one of them ends with a decision you can act on this month.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Use</th><th>Location</th><th>Time range</th><th>What to compare</th><th>Decision it informs</th></tr></thead>
<tbody>
<tr><td>1. Time seasonal campaigns</td><td>Houston metro</td><td>Past 5 years</td><td>Your core service, alone</td><td>When to start ads and content</td></tr>
<tr><td>2. Pick customers’ wording</td><td>Houston metro</td><td>Past 12 months</td><td>3 to 5 ways to say it</td><td>Headlines, page titles, keywords</td></tr>
<tr><td>3. Spot rising questions</td><td>Houston metro</td><td>Past 30 or 90 days</td><td>Rising associated searches</td><td>Blog posts, FAQs, new ad groups</td></tr>
<tr><td>4. Size up a new market</td><td>Houston vs. other metros</td><td>Past 5 years</td><td>Same term, different locations</td><td>Expansion order, budget split</td></tr>
<tr><td>5. Test a trend before you spend</td><td>Houston metro and U.S.</td><td>Past 5 years</td><td>New service vs. established one</td><td>Whether to add a service</td></tr>
</tbody></table></div>
<h3>Use 1: Time your seasonal campaigns</h3>
<p>Search your main service, Houston metro, past five years. Look for the month the line starts climbing each year, not the month it peaks. Your ads and your seasonal page should go live before the climb.</p>
<!--fig:season-->
<p>For an HVAC company, the illustrative pattern above is typical of what you’d look for: a winter low, a climb that starts in spring, a summer peak and a fall drop. For a plumber, the same chart often shows short, sharp spikes during freezes. For a gutter or tree company, spikes line up with named storms. Our {L('/blog/seasonal-marketing-greater-houston/', 'guide to Houston’s marketing seasons')} and {L('/blog/houston-marketing-calendar-2027/', '2027 Houston marketing calendar')} put those patterns on a calendar.</p>
<h3>Use 2: Pick the words your customers actually use</h3>
<p>Compare three to five ways to say the same thing as exact terms. A med spa might compare “botox,” “tox” and “wrinkle treatment.” A roofer might compare “roof repair,” “roof leak” and “roofer.” The line on top is the phrasing people use most in the Houston area, relatively speaking.</p>
<!--fig:wording-->
<p>Then take the winners into Keyword Planner for volume, because Trends won’t give you that. Our {L('/blog/keyword-research-for-small-business/', 'keyword research guide')} picks up from here.</p>
<h3>Use 3: Spot rising questions before your competitors do</h3>
<p>Set the range to the past 30 or 90 days and open the Rising tab under associated searches. After a hard freeze or a hurricane, this list fills with the exact problems people are searching for: specific repairs, insurance questions, which stores have generators. After Hurricane Beryl knocked out power to about 2.26 million CenterPoint customers in July 2024, per {SRC['beryl']}, those were precisely the searches a generator installer or tree service would want answers for on their site.</p>
<p>Turn those rising queries into an FAQ, a blog post or a temporary ad group. Then check again next month, because rising lists change fast. Our {L('/blog/hurricane-season-marketing-playbook-houston-the-woodlands/', 'hurricane season playbook')} covers which pages to build before the next storm.</p>
<h3>Use 4: Size up a new market</h3>
<p>Thinking about opening in Austin or San Antonio, or adding a second Houston-area location? Compare the same term across metros, each line with its own location. You’re looking at relative interest, so it won’t tell you market size. It will show whether demand is shaped differently, such as a longer season or a later start, which changes when you’d open and what you’d budget for the first year.</p>
<h3>Use 5: Test a trend before you spend on it</h3>
<p>Before you add a new service (cold plunges, a trendy treatment, a new kind of home upgrade), compare it with an established service over five years in the Houston metro. A steady climb over several years is a trend. A single spike that’s already fading is a fad. Check the U.S. line too: if the country is climbing and Houston isn’t yet, you might be early, which can be good or expensive.</p>"""),

            ("What can’t Google Trends tell you?", f"""<p>Search volume, for one. It also can’t tell you whether searchers are buyers, what your competitors rank for or how much a click costs. That’s what Keyword Planner, Search Console and a competitor review are for, and our guide to {L('/blog/how-to-do-a-competitor-analysis/', 'doing a competitor analysis')} covers the last one.</p>
<!--fig:vskwp-->
<p>Keyword Planner lives inside Google Ads, and {SRC['kwp']} says you’ll need to finish account setup, including billing, to use it. Search Console shows the actual queries your own site appears for; see {L('/blog/google-search-console-for-beginners/', 'our Search Console guide')}.</p>
<p>And watch for the classic misreads.</p>
<!--fig:mistakes-->"""),

            ("How often should a small business check Google Trends?", f"""<p>Twice a year for seasonality, before you plan the spring and fall pushes. Monthly for the rising list, if you publish content or run search ads. And any time something big happens in Houston: a freeze warning, a storm in the Gulf, a new law that affects your customers. Ten minutes on Trends that week tells you what people are asking, while the questions are fresh.</p>
<p>Save your searches. The URL keeps your settings, so bookmark one chart per service with Houston and five years already set. Next year you’re one click from comparing.</p>
<p>Trends is the start of a plan, not the plan. Our {L('/services/search-marketing/', 'search marketing team')} turns these patterns into campaign start dates, keyword lists and content calendars for businesses across Houston and The Woodlands. If you’ve spotted a pattern in your own searches and want help deciding what to do with it, <a href="/contact/">get in touch</a> and tell us what you saw; a senior strategist will build a plan around your season.</p>"""),
        ],
        "faq": [
            ("Can Google Trends show data for The Woodlands or Katy specifically?",
             "Not as a filter. The smallest location you can choose in the United States is a metro, and The Woodlands, Katy, Conroe and Sugar Land all fall inside the Houston metro. Below the map, Trends sometimes lists individual cities when they have enough searches, but smaller suburbs often do not appear. For town-level detail, use Search Console, Google Ads location reports and your own call records."),
            ("Does Google Trends show actual search volume?",
             "No. Google Trends samples searches, divides them by total searches in that place and time, and scales the result from 0 to 100, where 100 is the peak interest in that chart. It shows relative interest and shape over time, not counts. For estimated monthly search volume, use Google Ads Keyword Planner, which requires a Google Ads account with billing set up."),
            ("What does Breakout mean in Google Trends?",
             "Breakout appears in the Rising list of associated searches when interest in a query grew by 5,000% or more compared with the previous period of the same length. It usually means a new or suddenly popular search, often tied to news, a product launch or an event like a storm. Breakout terms can fade fast, so confirm with a longer time range."),
            ("How many terms can you compare in Google Trends?",
             "On the new Explore page, you can compare up to eight groups of terms, with up to 50 terms in each group. The classic Explore page, which Google is retiring, allows five groups of up to 25 terms. Each group can have its own location and time range, which is useful for comparing Houston with another metro on one chart."),
            ("Is Google Trends free for businesses?",
             "Yes. Google Trends is free to use, and basic exploring does not require a paid account. Google has been rolling out a redesigned Explore page with Gemini features, and signed-out visitors may be asked to sign in with a Google account. There is no paid tier for the main tool. Its limits are in the data itself: relative interest, not search volume."),
        ],
        "figures": {
            "scale": {
                "type": "stats",
                "title": "Reading the Google Trends numbers",
                "stats": [["0-100", "scale; 100 is the peak in that one chart"], ["8", "groups you can compare on the new Explore page"], ["5,000%", "growth that earns a Breakout label"], ["2x", "rising queries shown since January 2026"]],
                "note": "Sources: Google Trends Help and Google’s January 2026 blog post",
                "alt": "Stats explaining the Google Trends scale and features for businesses in Houston and The Woodlands",
                "caption": "Every chart has its own 100. Compare shapes within a chart, not numbers across charts.",
            },
            "walk": {
                "type": "steps",
                "title": "Your first Google Trends search",
                "sub": "About five minutes on trends.google.com",
                "steps": [["Open Explore", "Type your service. Choose the topic for the big picture or the exact term for wording."], ["Set location", "United States, then Texas, then the Houston metro."], ["Set time", "Past 5 years for seasons; past 90 days for what’s happening now."], ["Compare", "Add other wordings, or the same term in another metro."], ["Scroll down", "Associated searches: Top, Rising and Breakout."], ["Save it", "Bookmark the URL with your settings for next year."]],
                "alt": "Six steps to use Google Trends for a business in Houston and The Woodlands",
                "caption": "Bookmarking the chart is the step that turns a one-off look into a habit.",
            },
            "metro": {
                "type": "map",
                "title": "The Houston metro in Google Trends",
                "sub": "One bucket covers the city, the suburbs and the coast",
                "highlight": ["The Woodlands", "Conroe", "Katy", "Sugar Land", "Pearland", "Kingwood", "Cypress", "League City"],
                "alt": "Map of the Houston metro area in Google Trends, including The Woodlands, Conroe, Katy and Sugar Land",
                "caption": "You can’t split The Woodlands from Pearland in Trends. Your own call data can.",
            },
            "season": {
                "type": "columns",
                "title": "What a seasonal pattern looks like",
                "sub": "Interest in an AC repair term in the Houston metro, by month",
                "labels": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
                "values": [22, 24, 35, 50, 72, 90, 100, 96, 70, 45, 28, 22],
                "highlight": [2, 3],
                "y_label": "Relative interest",
                "note": "Illustrative example, not Google Trends data. Run your own search.",
                "alt": "Illustrative column chart of seasonal search interest for AC repair in Houston and The Woodlands",
                "caption": "The highlighted months are the climb. That’s when the ads should already be running.",
            },
            "wording": {
                "type": "bars",
                "title": "Comparing ways to say the same thing",
                "sub": "Average relative interest over 12 months, Houston metro",
                "items": [["roof repair", 100, "Highest"], ["roof leak", 70, "Middle"], ["roofer", 55, "Middle"], ["roofing contractor", 25, "Low"]],
                "highlight": [0],
                "note": "Illustrative example, not Google Trends data",
                "alt": "Illustrative bar chart comparing roofing search terms in Google Trends for Houston and The Woodlands",
                "caption": "Lead with the top phrase in headlines. Keep the others in your page copy.",
            },
            "vskwp": {
                "type": "compare",
                "title": "Google Trends vs. Keyword Planner",
                "neutral": True,
                "left": {"title": "Google Trends", "items": ["Relative interest, 0 to 100", "Five-plus years of seasonality", "Rising and Breakout searches", "Free, no billing setup", "Metro is the smallest area"]},
                "right": {"title": "Keyword Planner", "items": ["Estimated monthly volume", "Bid estimates for ads", "Keyword ideas from a URL", "Needs Google Ads with billing", "Can target by city or radius"]},
                "alt": "Comparison of Google Trends and Google Keyword Planner for businesses in Houston and The Woodlands",
                "caption": "Use Trends to choose when and which words. Use Keyword Planner to see how many.",
            },
            "mistakes": {
                "type": "checklist",
                "title": "Misreads to avoid",
                "sub": "Each one leads to a bad budget decision",
                "items": ["Treating 100 as a search count", "Comparing numbers across two charts", "Reading one-year noise as a trend", "Using all of the U.S. for a local business", "Trusting a Breakout without a longer range", "Forgetting news and storms cause spikes", "Skipping volume checks before you spend"],
                "alt": "Checklist of common Google Trends mistakes for small businesses in Houston and The Woodlands",
                "caption": "Most of these come from forgetting that the scale resets for every chart.",
            },
        },
    },
]
