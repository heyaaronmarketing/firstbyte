"""Refresh batch (module t_n): three existing thin posts about hiring marketing help, rewritten in place, same slugs.

The three posts are related, so each targets a different search intent:
1. diy-vs-hiring-an-agency: "should I do my own marketing or hire an agency" / "is hiring a marketing agency worth it"
   (decision guide: what DIY really costs in hours, which jobs to keep, which to hand off, break-even math, hybrid
   split, a 30-day test).
2. questions-before-hiring-marketing-agency: "questions to ask a marketing agency before hiring" (interview script
   for the sales call: good answers vs worrying answers, Google Partner badge, account access, reviews, homework).
3. standing-out-houston-competitive-market: "how to stand out in Houston's competitive market" / "how small
   businesses compete with big companies in Houston" (positioning data story: Houston's size, geography, a
   one-sentence position, proof, Maps, speed, concentration, ring-by-ring expansion).
Neighbouring deeper posts are linked, not repeated: choose-digital-marketing-agency-the-woodlands-houston (process,
brief, scoring matrix), marketing-agency-contract-red-flags (clauses), fractional-cmo-vs-agency-vs-in-house-houston
(hire vs agency costs), signs-your-marketing-agency-isnt-working (after you've hired).

Research:
- Greater Houston Partnership, Talking Points: 7.9 million people in the 10-county Houston-Pasadena-The Woodlands
  MSA (2025 population estimates); one in four Houstonians foreign-born; sixth-largest metro economy in the U.S.
- ABC13 (March 27, 2026): Houston metro added 126,720 people from July 1, 2024 to July 1, 2025, more than any
  other U.S. metro.
- SBA Office of Advocacy, Texas 2025 State Profile: 3.5 million small businesses, 99.8% of Texas businesses,
  5.1 million employees (44.4% of Texas employees).
- Community Impact on the 2025 Kinder Houston Area Survey: traffic named the biggest problem by 14% of Harris County
  residents, 25% in Fort Bend and 24% in Montgomery County.
- BrightLocal Local Consumer Review Survey 2026 (1,002 U.S. adults): 97% check reviews for local businesses; 41%
  always read them; 74% only consider reviews from the last three months; 31% only use businesses rated 4.5+;
  47% won't use a business with fewer than 20 reviews; 89% expect owners to respond; generative AI use for local
  recommendations rose from 6% to 45%; Google's share of review-site use fell from 83% to 71%.
- Google Business Profile help, local ranking: relevance, distance, prominence; no way to pay for better ranking.
- Google Business Profile help, owners and managers: one primary owner; managers can't add or remove users or
  remove the profile.
- Google Ads help, access levels: Email-only, Read-only, Billing, Standard, Admin (only Admin manages access).
- Google Ads help, applying recommendations automatically: auto-apply set from the Recommendations page top bar;
  types include add broad match keywords, remove redundant keywords, add dynamic search ads.
- Google Ads help, Smart campaigns: Smart campaigns can only be created in Smart Mode.
- Google Ads help, Partners: Partner needs 70% optimization score, $10,000 90-day spend across managed accounts,
  50% of account strategists certified; Premier is top 3% of Partners in a country, judged annually.
- Alston & Bird on the FTC consumer reviews and testimonials rule: effective Oct 21, 2024; bans buying/selling fake
  reviews, incentivizing reviews of a particular sentiment, review suppression, fake social influence
  indicators; civil penalties then $51,744 per violation; FTC says AI-generated fake reviews are covered.
- University of Houston SBDC: free one-on-one advising incl. sales and marketing, 15 locations, 32 Southeast Texas
  counties, bilingual advisors.
- Texas Comptroller franchise tax account status search (public entity lookup).
Not used: Canva and other tool pricing (changed several times in 2026), Census QuickFacts language data (page
could not be fetched).
"""

A = lambda url, name: f'<a href="{url}" target="_blank" rel="noopener">{name}</a>'  # noqa: E731

SRC = {
    "ghp": A("https://houston.org/houston-data/talking-points/", "the Greater Houston Partnership"),
    "abc13": A("https://abc13.com/post/houston-area-tops-latest-us-census-growth-estimates-despite-slowing-population-data-shows/18791745/", "ABC13’s report on the Census estimates"),
    "sba": A("https://advocacy.sba.gov/wp-content/uploads/2025/06/Texas_2025-State-Profile.pdf", "the SBA Office of Advocacy’s 2025 Texas profile"),
    "kinder": A("https://communityimpact.com/bay-area/government/houston-area-residents-cite-diversity-as-the-citys-best-asset-crime-as-biggest-challenge/", "Community Impact’s write-up of the 2025 Kinder Houston Area Survey"),
    "bl": A("https://www.brightlocal.com/research/local-consumer-review-survey/", "BrightLocal’s 2026 Local Consumer Review Survey"),
    "rank": A("https://support.google.com/business/answer/7091?hl=en", "Google’s own explanation of local ranking"),
    "roles": A("https://support.google.com/business/answer/3403100?hl=en", "Google’s Business Profile help on owners and managers"),
    "access": A("https://support.google.com/google-ads/answer/9978556?hl=en", "Google’s access-level help page"),
    "auto": A("https://support.google.com/google-ads/answer/10279006", "Google’s page on applying recommendations automatically"),
    "smart": A("https://support.google.com/google-ads/answer/9520605?hl=en", "Google’s Smart campaign help"),
    "partner": A("https://support.google.com/google-ads/answer/9702452?hl=en", "Google’s Partner requirements page"),
    "ftc": A("https://www.alston.com/en/insights/publications/2024/10/ftc-issues-final-rule-on-fake-reviews-testimonials", "Alston &amp; Bird’s summary of the FTC rule"),
    "sbdc": A("https://www.sbdc.uh.edu/sbdc/Consulting1.asp", "University of Houston SBDC"),
    "cpa": A("https://comptroller.texas.gov/taxes/franchise/account-status/search", "Texas Comptroller’s franchise tax account status search"),
}

DIY = "/blog/diy-vs-hiring-an-agency/"
QS = "/blog/questions-before-hiring-marketing-agency/"
STAND = "/blog/standing-out-houston-competitive-market/"
L = lambda href, text: f'<a href="{href}">{text}</a>'  # noqa: E731

POSTS = [
    # ------------------------------------------------------------------ post 1: DIY vs agency
    {
        "slug": "diy-vs-hiring-an-agency",
        "date": "2026-02-05",
        "modified": "2026-11-28",
        "title": "DIY Marketing vs. Hiring an Agency in Houston: When to Make the Switch",
        "seo_title": "DIY Marketing vs. Hiring an Agency in Houston",
        "desc": "Should you do your own marketing or hire an agency? The hour math, which jobs to keep, which to hand off, and the switch point for Houston owners.",
        "category": "Strategy",
        "icons": ["Google Ads", "Google Business Profile", "Google Analytics"],
        "art": "b2",
        "hero": "tools",
        "hero_alt": "Illustration of marketing tools for a Houston and The Woodlands owner deciding between DIY marketing and hiring an agency",
        "related": ["fractional-cmo-vs-agency-vs-in-house-houston", "digital-marketing-cost-the-woodlands-houston", "set-a-marketing-budget-small-business"],
        "sections": [
            (None, f"""<p>Six hours a week. That’s about where most owners land when they actually add up their own marketing: posting, answering reviews, poking at a Google Ads account, texting the web person about a contact form that stopped sending. Most owners in Houston and The Woodlands never add it up, which is how a “free” marketing program quietly becomes one of the more expensive things in the business.</p>
<p>This page is for the owner trying to decide whether to keep doing it themselves or hand some of it off. We’re an agency, so weigh our view accordingly. We’ll still tell you which jobs to keep, because a few of them are done better by you than by anyone you could hire.</p>"""),

            ("Should I do my own marketing or hire an agency?", f"""<p><b>Short answer:</b> do it yourself while your budget is small, your service area is tight and you can protect a few steady hours a week. Bring in help once paid ads pass roughly $1,500 to $2,000 a month, once tracking or the website breaks in ways you can’t fix, or once your hours are worth more running the business. Most Houston owners end up splitting the work.</p>
<p>Those cutoffs come from accounts we’ve run and inherited, not from a study. Here’s how we’d call the common situations.</p>
<div class="bp-tbl"><table>
<thead><tr><th>Your situation</th><th>Our call</th><th>Why</th></tr></thead>
<tbody>
<tr><td>Just opened, under $1,000 a month to spend, one location</td><td>DIY the basics</td><td>Put the money into a decent website and a complete Google Business Profile. Management fees would eat the whole budget.</td></tr>
<tr><td>Steady referrals, want to start Google Ads</td><td>Hybrid</td><td>Pay for the build and the tracking once. Keep the profile, reviews and posting yourself.</td></tr>
<tr><td>Spending $2,000+ a month on ads you check “when you can”</td><td>Hand off the ads</td><td>Unattended ad accounts are where money disappears. The fee is usually smaller than the waste.</td></tr>
<tr><td>Second location coming (say, Spring plus Katy)</td><td>Agency or a hire</td><td>Two markets double the work and the tracking. Our {L('/blog/fractional-cmo-vs-agency-vs-in-house-houston/', 'fractional CMO vs agency vs in-house comparison')} runs the costs.</td></tr>
<tr><td>You like doing it and leads are climbing</td><td>Keep going</td><td>Seriously. Check the numbers every six months and revisit.</td></tr>
</tbody></table></div>
<p>If you’ve already decided to hire and want to vet people, skip to our {L(QS, 'questions to ask before hiring a marketing agency')}. This page is about whether to hire at all.</p>"""),

            ("What does DIY marketing really cost a Houston business owner?", f"""<p>Three costs, and the subscription fees are the smallest one.</p>
<p><b>Your hours.</b> Say your time is worth $75 an hour, which is conservative for most owners who bill out labor or close sales themselves. Six hours a week is 26 hours a month, or about $1,950 of your time. That’s in the range of a small agency retainer, before you’ve spent a dollar on ads.</p>
<!--fig:hours-->
<p><b>Tools.</b> The core set is free: Google Business Profile, Google Analytics 4, Search Console, Meta Business Suite. Then the paid add-ons creep in. A design app, a scheduling tool, call tracking, review software, website hosting and plugins. In the accounts we see, that tends to run $50 to $300 a month combined, and nobody remembers signing up for half of it.</p>
<p><b>Mistakes nobody notices.</b> This is the expensive one. Google Ads, for example, can apply some recommendations automatically if you switch that on from the top bar of the Recommendations page, and the eligible list includes adding broad match keywords and removing what it calls redundant keywords, per {SRC['auto']}. An owner who clicked “apply all” in 2024 may be paying today for searches they’d never have chosen. Smart campaigns are another trap: they can only be created in Smart Mode, a simplified version of the interface, per {SRC['smart']}, and that mode gives you far fewer controls than the full one. Plenty of owners don’t know which mode they’re in.</p>
<p>None of this shows up as a line item. It shows up as “Google Ads doesn’t work for us.”</p>"""),

            ("The marketing jobs you should keep in-house", f"""<p>Some work gets worse when you hand it to an outsider. Customers can tell when a review reply was written by a stranger, and no agency is standing in your shop when a customer says something worth quoting.</p>
<!--fig:split-->
<p>Reviews are the clearest case. {SRC['bl']} found 74% of consumers only consider reviews written in the last three months, and 89% expect owners to respond. That means a steady trickle of fresh reviews matters more than a big pile from 2022. The ask works best from the person who did the job, by text, the same day. An agency can set up the text template and the link. You or your team have to send it. Our {L('/blog/complete-guide-google-reviews/', 'complete guide to Google reviews')} has the scripts.</p>
<p>Same for photos. A Business Profile full of real job photos from Magnolia and Montgomery beats any stock image, and your crew already has phones. Thirty seconds at the end of each job is the whole system.</p>
<p>Keep the customer email list in your voice, too. A monthly note from the owner gets opened. A templated newsletter from “The Team” mostly doesn’t.</p>
<p>And keep your numbers. Close rate, average ticket, how many calls you missed last week. If you hire later, those are what you’ll judge the agency on, so start writing them down now.</p>"""),

            ("The jobs that punish amateurs", f"""<p>Then there’s work where a beginner’s mistakes cost real money every day they go unnoticed. These are the jobs we’d hand off first.</p>
<div class="bp-tbl"><table>
<thead><tr><th>Job</th><th>What goes wrong in DIY accounts we inherit</th><th>Cost of getting it wrong</th></tr></thead>
<tbody>
<tr><td>Google Ads build and weekly search terms review</td><td>Broad match with no negatives, location set to “presence or interest,” Search Partners left on, no call tracking</td><td>Paying for clicks from people in Dallas, job seekers and DIYers</td></tr>
<tr><td>Conversion tracking (GA4, Ads, calls)</td><td>Page views counted as conversions, forms counted twice, calls not counted at all</td><td>The platform optimizes toward junk and you can’t tell which ads work</td></tr>
<tr><td>Website build and technical SEO</td><td>Slow theme, broken mobile menu, service pages with no city names, forms that email nobody</td><td>Ads and SEO send traffic to a page that leaks it</td></tr>
<tr><td>Paid social with special ad categories</td><td>Housing, employment or credit ads run without the category declared</td><td>Rejected ads, and repeat problems can restrict the ad account</td></tr>
<tr><td>Video for streaming TV or YouTube</td><td>Phone footage that works on Instagram stretched onto a 65-inch screen</td><td>Spend on a format that makes you look small</td></tr>
</tbody></table></div>
<p>Tracking deserves a special mention because everything else depends on it. If you only pay for one thing, pay someone to set up form and call tracking properly, then keep doing the rest yourself. Our guides to {L('/blog/track-form-submissions-phone-calls-ga4-google-ads/', 'tracking forms and calls in GA4 and Google Ads')} and {L('/blog/call-tracking-which-ads-make-phone-ring/', 'call tracking')} show what “properly” means.</p>"""),

            ("Five signs you’ve outgrown doing it yourself", f"""<p>Outgrowing DIY doesn’t mean you did it badly. Usually it means the business got bigger than the hours you can give it.</p>
<!--fig:signs-->
<p>The first one is the most common in Houston. A home services company in Conroe goes quiet on marketing every August because the phones are ringing off the hook, then panics in October when they stop. A retailer near Market Street does the same in December. Marketing that only happens in slow months always starts too late, because ads, SEO and reviews take weeks to build back up.</p>
<p>The second one is the most expensive. If you can’t say where last month’s customers came from, you can’t cut what isn’t working, so you end up keeping everything “just in case.”</p>
<p>And watch for expansion. Moving from The Woodlands into Tomball, Cypress or Kingwood means new location pages, new ad geography and, if you open a physical spot, a second Business Profile. That’s a project on top of the routine work.</p>"""),

            ("Is hiring a marketing agency worth it for a small business?", f"""<p>It’s worth it when the extra profit plus the hours you get back are bigger than the fee. That’s simple math, and you can run it before you talk to anyone.</p>
<p>Take an illustrative $1,500 monthly management fee. Divide it by the gross profit on one average job or sale. That’s how many extra customers a month the agency has to produce just to pay for itself.</p>
<!--fig:breakeven-->
<p>A custom home remodeler with $8,000 of gross profit per job needs a fraction of one extra job a month. A café with $6 of profit per ticket needs 250 extra tickets, which is a much harder ask. That’s why we tell some businesses not to hire us yet. When the per-customer profit is small, the better first spend is usually your website, your profile and your reviews, which you can run yourself.</p>
<p>Then add your hours back in. If the agency takes over five of your six weekly hours and you spend them selling or doing billable work, that counts. Be honest about whether you would, though. Hours that go into answering more email don’t count.</p>
<p>For the cost side, our {L('/blog/digital-marketing-cost-the-woodlands-houston/', 'Houston digital marketing cost guide')} has fee ranges by channel, and {L('/blog/marketing-agency-pricing-models-retainer-vs-percentage/', 'retainer vs percentage of spend')} explains the fee structures.</p>"""),

            ("The hybrid split most Houston small businesses land on", f"""<p>All-or-nothing is rare. What we see work for most owner-run businesses in Greater Houston is a split where the owner keeps the relationship work and the agency takes the technical and time-hungry work.</p>
<div class="bp-tbl"><table>
<thead><tr><th>Work</th><th>Owner or staff</th><th>Agency</th></tr></thead>
<tbody>
<tr><td>Review requests and replies</td><td>Sends asks, writes replies to anything sensitive</td><td>Sets up the text template, flags new reviews</td></tr>
<tr><td>Google Business Profile</td><td>Job photos, hours, holiday changes</td><td>Categories, services, posts, spam fights</td></tr>
<tr><td>Google Ads and Local Services Ads</td><td>Answers the phone, marks lead quality</td><td>Build, search terms, bids, budgets, reporting</td></tr>
<tr><td>Website</td><td>Approves copy, sends updates</td><td>Builds, hosts, tracks, fixes</td></tr>
<tr><td>Social media</td><td>Phone video from the job or the shop</td><td>Editing, ads, scheduling, captions</td></tr>
<tr><td>Email</td><td>Monthly owner note</td><td>Template, list hygiene, automations</td></tr>
</tbody></table></div>
<p>The owner column never goes to zero. If an agency tells you that you won’t have to do anything, either they’re planning to write fake-sounding review replies on your behalf or they haven’t thought about it. Neither is great.</p>"""),

            ("Free and low-cost help in Houston before you pay anyone", f"""<p>If you’re not ready to pay a firm, use what’s already funded. Texas has 3.5 million small businesses, 99.8% of all businesses in the state, per {SRC['sba']}, and there’s a public support network built for them.</p>
<!--fig:help-->
<p>The {SRC['sbdc']} network offers free one-on-one advising that covers sales and marketing, with 15 locations across Southeast Texas, 32 counties served and bilingual advisors. An advisor won’t run your Google Ads, but they can help you write the plan, check your numbers and decide what to spend. That’s exactly the work most owners skip.</p>
<p>Local chambers in The Woodlands, Conroe, Tomball and Katy run workshops and, more usefully, put you in rooms with owners who’ll tell you who they hired and how it went. Our {L('/blog/chambers-networking-groups-the-woodlands-houston/', 'guide to chambers and networking groups')} lists the main ones.</p>
<p>And Google’s own help pages are better than most YouTube tutorials, because they’re current. When a setting changes, they change first.</p>"""),

            ("How to hand off marketing without losing what you built", f"""<p>The worst version of hiring an agency is losing access to your own accounts when you part ways. It happens constantly, and it’s avoidable if you set things up right on day one.</p>
<!--fig:handoff-->
<p>Two settings matter most. In Google Business Profile, keep yourself as primary owner and add the agency as a manager. Managers have mostly the same access as owners but can’t add or remove users or remove the profile, per {SRC['roles']}. In Google Ads, keep an Admin login in your company’s name. Only Admin users can give access, change access levels and handle manager-account links, per {SRC['access']}. The agency can work from Standard access or link through its manager account.</p>
<p>Before you sign, read {L('/blog/marketing-agency-contract-red-flags/', 'our list of agency contract red flags')}, especially the parts about who owns the website and the ad accounts.</p>"""),

            ("Run a 30-day test before you decide", f"""<p>You don’t need a gut call. Spend one month measuring what you have, then decide with numbers.</p>
<ol>
<li><b>Week 1:</b> Log every lead. Calls, forms, texts, walk-ins, with where they said they found you. A notebook by the phone works.</li>
<li><b>Week 2:</b> Log your marketing hours honestly, by task.</li>
<li><b>Week 3:</b> Check your ad accounts for the basics: location setting, negatives, conversion tracking that counts real leads.</li>
<li><b>Week 4:</b> Add it up. Cost per customer by channel, hours spent, and the jobs you lost to a missed call.</li>
</ol>
<!--fig:test-->
<p>If the numbers say DIY is working, keep going and use your notes as a baseline. If they say you’re losing leads between the click and the sale, the fix might be faster follow-up rather than an agency (our {L('/blog/speed-to-lead-response-time-follow-up-crm/', 'speed-to-lead guide')} covers that). And if they say you’re out of hours, it’s time.</p>
<p>When you get to that point, <a href="/contact/">get in touch</a> and tell us about the business and what you want it to do next year. A senior strategist will put together a plan for what you should keep, what to hand off, and what it would cost. If you’re still sorting out who to talk to, our guide to {L('/blog/choose-digital-marketing-agency-the-woodlands-houston/', 'choosing a marketing agency in The Woodlands and Houston')} walks through the process, and {L(STAND, 'how to stand out in Houston’s competitive market')} covers the positioning work you can start on yourself.</p>"""),
        ],
        "faq": [
            ("How much time should a small business owner spend on marketing each week?",
             "There’s no official number, but most owners we talk to who do it themselves spend four to eight hours a week once posting, reviews, ads and website fixes are added up. The real risk is inconsistency. Two protected hours every week usually beat a ten-hour burst once a quarter, because reviews, SEO and ad accounts all reward steady attention more than occasional bursts of effort."),
            ("Can I run my own Google Ads instead of hiring an agency in Houston?",
             "Yes, if you’ll set it up carefully and check it weekly. Use the full Expert mode rather than Smart campaigns, set location to people in your area rather than people interested in it, add negative keywords, track calls and forms, and turn off auto-applied recommendations you didn’t choose. Once spend passes about $2,000 a month, a specialist usually saves more than the fee."),
            ("What marketing should a small business do itself versus outsource?",
             "Keep the work that depends on you: asking for and replying to reviews, job photos, short phone videos, your customer email and knowing your numbers. Outsource the technical work where mistakes cost money quietly, like Google Ads builds, conversion and call tracking, website development and technical SEO, and any video meant for streaming TV or YouTube."),
            ("Is it cheaper to hire a freelancer or a marketing agency in The Woodlands?",
             "A freelancer is usually cheaper per hour and fine for one defined job, such as a website or a monthly ad account. An agency costs more but covers several skills and doesn’t vanish when one person gets sick or busy. For a single channel under $2,000 a month, a good freelancer often makes sense. Once you’re running several channels together, an agency is usually easier to manage."),
            ("Where can a Houston small business get free marketing advice?",
             "The University of Houston SBDC network offers free one-on-one business advising, including sales and marketing, across Southeast Texas with bilingual advisors. Local chambers of commerce in The Woodlands, Conroe, Tomball, Katy and elsewhere run workshops and connect you with owners who have hired help. Google’s own help center is also a reliable free guide to its ad and profile tools."),
        ],
        "figures": {
            "hours": {
                "type": "bars",
                "title": "Where six DIY marketing hours go each week",
                "sub": "A typical owner-run week, before any ad spend",
                "items": [["Social posts and video", 2.0, "2 hrs"], ["Checking Google Ads", 1.5, "1.5 hrs"], ["Website fixes and edits", 1.0, "1 hr"], ["Reviews and Business Profile", 0.75, "45 min"], ["Email and promos", 0.75, "45 min"]],
                "highlight": [1],
                "note": "Illustrative example",
                "alt": "Bar chart of weekly hours a Houston and The Woodlands business owner spends doing their own marketing, by task",
                "caption": "At $75 an hour, six hours a week is about $1,950 of owner time a month. Illustrative example.",
            },
            "split": {
                "type": "compare",
                "title": "Keep it, or hand it off?",
                "left": {"title": "Keep in-house", "items": ["Asking for reviews the same day", "Replying to sensitive reviews", "Job and shop photos", "Phone video from real work", "Monthly owner email", "Close rate and average ticket"]},
                "right": {"title": "Hand to a specialist", "items": ["Google Ads build and weekly search terms", "Form and call conversion tracking", "Website build, speed and technical SEO", "Ad creative for streaming TV", "Budget pacing across channels", "Monthly reporting tied to leads"]},
                "alt": "Comparison of which marketing jobs a Houston small business should keep in-house and which to hand to an agency",
                "caption": "The left column needs you. The right column needs hours and practice.",
            },
            "signs": {
                "type": "checklist",
                "title": "Five signs you’ve outgrown DIY marketing",
                "sub": "Two or more and it’s time to get help",
                "items": ["Marketing stops whenever the phones get busy", "You can’t say where last month’s customers came from", "Ad spend is over $1,500 a month but checked monthly", "Leads have been flat for six months despite effort", "You’re adding a location or a new part of Houston"],
                "alt": "Checklist of signs a Houston or The Woodlands business has outgrown doing its own marketing",
                "caption": "The thresholds are our opinion from accounts we’ve run.",
            },
            "breakeven": {
                "type": "bars",
                "title": "Extra customers a month to cover a $1,500 fee",
                "sub": "Fee divided by gross profit per customer",
                "items": [["Café ticket, $6 profit", 250, "250"], ["Salon visit, $40 profit", 37.5, "38"], ["HVAC repair, $300 profit", 5, "5"], ["Roof replacement, $3,000 profit", 0.5, "0.5"], ["Remodel, $8,000 profit", 0.19, "0.2"]],
                "highlight": [2],
                "note": "Illustrative example",
                "alt": "Bar chart of how many extra customers Houston businesses need each month to cover a marketing agency fee",
                "caption": "Low per-customer profit means DIY basics usually come first. Illustrative example.",
            },
            "help": {
                "type": "stats",
                "title": "Free help for Houston-area small businesses",
                "stats": [["$0", "UH SBDC one-on-one advising"], ["15", "SBDC locations in Southeast Texas"], ["32", "counties the network serves"], ["3.5M", "small businesses in Texas"]],
                "note": "Source: UH SBDC, SBA Office of Advocacy",
                "alt": "Stats on free small business advising in Houston and The Woodlands and the number of Texas small businesses",
                "caption": f"From the {SRC['sbdc']} and {SRC['sba']}.",
            },
            "handoff": {
                "type": "steps",
                "title": "Handing off without losing your accounts",
                "steps": [["Stay primary owner of your Business Profile", "Add the agency as a manager, not an owner."], ["Keep an Admin login in Google Ads", "The agency works from Standard access or its manager account."], ["Own GA4, Meta and the domain", "Your company email on every account, the agency added as a user."], ["Write down every password and login", "One shared vault you control, not a spreadsheet they keep."], ["Agree on exit terms before you start", "What gets handed back, and how fast, if you part ways."]],
                "alt": "Steps for a Houston business to hand marketing to an agency while keeping ownership of Google and Meta accounts",
                "caption": "Ten minutes of setup that saves weeks of trouble later.",
            },
            "test": {
                "type": "funnel",
                "title": "What to count in your 30-day test",
                "stages": [["Leads logged", "62"], ["Real prospects", "41"], ["Booked or quoted", "24"], ["Customers", "11"]],
                "note": "Illustrative example",
                "alt": "Funnel of leads to customers a The Woodlands or Houston owner should track for 30 days before hiring a marketing agency",
                "caption": "Where the biggest drop happens tells you whether to fix ads, follow-up or both. Illustrative example.",
            },
        },
    },

    # ------------------------------------------------------------------ post 2: questions before hiring
    {
        "slug": "questions-before-hiring-marketing-agency",
        "date": "2026-02-12",
        "modified": "2026-11-28",
        "title": "Questions to Ask Before Hiring a Marketing Agency in Houston",
        "seo_title": "Questions to Ask Before Hiring a Houston Marketing Agency",
        "desc": "The questions to ask a marketing agency on the sales call, what good and worrying answers sound like, and the checks Houston owners can run themselves.",
        "category": "Strategy",
        "icons": ["Google Ads", "Meta", "Google Business Profile"],
        "art": "b4",
        "hero": "speech",
        "hero_alt": "Illustration of a conversation for questions to ask before hiring a marketing agency in Houston and The Woodlands",
        "related": ["choose-digital-marketing-agency-the-woodlands-houston", "marketing-agency-contract-red-flags", "marketing-agency-pricing-models-retainer-vs-percentage"],
        "sections": [
            (None, f"""<p>The sales call is the one moment in an agency relationship where you hold all the cards. They want the account. You haven’t signed anything. Every question you ask is free.</p>
<p>Most owners in Houston and The Woodlands waste it. They hear the pitch, look at a slick case study, ask about price, and hang up knowing almost nothing about what the next twelve months will feel like. This page is the script we’d use if we were on your side of the table, with what good answers and worrying answers sound like.</p>"""),

            ("What questions should I ask a marketing agency before hiring?", f"""<p><b>Short answer:</b> ask who will do the work day to day, who owns the ad accounts and data, how they measure success in leads and revenue, what happens in the first 90 days, how ad spend and fees are billed, and whether you can call two current clients. Vague answers to any of those are your signal to keep looking.</p>
<p>The rest of this page breaks those into specific questions, grouped by topic. Print it, take notes on the call, and score each answer with the table near the end.</p>
<p>Two other guides cover neighbouring steps, so we won’t repeat them here. Our guide to {L('/blog/choose-digital-marketing-agency-the-woodlands-houston/', 'choosing a marketing agency in The Woodlands and Houston')} covers writing a brief and comparing proposals, and {L('/blog/marketing-agency-contract-red-flags/', 'contract red flags')} covers the paperwork once you’ve picked one.</p>
<!--fig:call-->"""),

            ("Who will actually work on my account?", f"""<p>This is the question that predicts the most. Agencies often send their best people to pitch, then hand the account to someone you’ve never met.</p>
<ul>
<li><b>“Who is my day-to-day contact, and can I meet them before I sign?”</b> A good answer names a person and puts them on the next call.</li>
<li><b>“Who builds and changes the campaigns? In-house, or contracted out?”</b> Offshoring isn’t automatically bad. Not telling you is.</li>
<li><b>“How many accounts does that person manage?”</b> There’s no magic number, but if the answer is “around 40,” do the arithmetic on how many hours a month you’ll get.</li>
<li><b>“What happens if my account manager leaves?”</b> Listen for a real handover process, not “that won’t happen.”</li>
<li><b>“How fast do you reply, and how?”</b> Same business day is reasonable. A ticket queue for a small account is a warning.</li>
</ul>
<p>Worrying answer: “You’ll have a whole team.” That usually means nobody in particular.</p>"""),

            ("Who owns the ad accounts, website and data?", f"""<p>Ask this one plainly and write down the answer word for word, because it’s the question that decides how messy a breakup gets.</p>
<!--fig:owner-->
<ul>
<li><b>“Will the Google Ads account be in my company’s name, with me as Admin?”</b> Google Ads has five access levels, and only Admin can grant access, change access levels and manage manager-account links, per {SRC['access']}. You want that role. The agency can work from Standard access.</li>
<li><b>“Will I stay primary owner of my Google Business Profile?”</b> A profile has one primary owner, and managers can’t add or remove users or remove the profile, per {SRC['roles']}. Agencies should be managers.</li>
<li><b>“Who owns the website, the domain and the hosting account?”</b> If they build on a platform you can’t move off, find out what leaving costs now.</li>
<li><b>“Who owns the creative, the photos and the call recordings?”</b> You paid for them. The answer should be you.</li>
</ul>
<p>Good answer: “Everything’s in your name. We get added as users.” Anything else needs a reason you’re comfortable with.</p>"""),

            ("How will you measure success, and what will the report show?", f"""<p>An agency that measures itself in impressions and clicks will always look good. You don’t pay bills with impressions.</p>
<ul>
<li><b>“What number will you be judged on?”</b> Good answers sound like cost per qualified lead, booked appointments, cost per customer or revenue by channel.</li>
<li><b>“How do you count phone calls?”</b> Most local businesses in Greater Houston get more calls than forms. If they don’t track calls, half your results are invisible. See our guide to {L('/blog/call-tracking-which-ads-make-phone-ring/', 'call tracking')}.</li>
<li><b>“Can I see a sample report from a real client, with the name hidden?”</b> You want to see leads and costs on page one, not a wall of charts.</li>
<li><b>“How often do we meet, and who’s on the call?”</b> Monthly with the person doing the work is the usual minimum.</li>
<li><b>“What will you do if the numbers are bad after 90 days?”</b> Listen for specifics: what they’d test, cut or change.</li>
</ul>
<p>Our post on {L('/blog/measure-marketing-success-metrics/', 'which marketing metrics matter')} explains how to read the answers.</p>"""),

            ("What will you do in the first 90 days?", f"""<p>A good agency has a plan for month one before you sign. It won’t be fully detailed (they haven’t seen your accounts yet), but it should have an order.</p>
<!--fig:plan-->
<p>The red flag here is a launch date that’s too fast. An agency that promises new campaigns live in three days usually skipped the tracking, the landing pages or both. Another flag: a plan that starts with a new website for everyone, regardless of what you already have. Sometimes the site really is the problem. They should be able to say why.</p>
<p>Also ask what they need from you. Logins, photos, a list of your best and worst customers, a person who answers the phone. If the answer is “nothing, we handle it all,” they don’t understand how local marketing works.</p>"""),

            ("How do you bill ad spend and your fee?", f"""<p>Money questions feel awkward on a first call. Ask them anyway.</p>
<ul>
<li><b>“Does ad spend go on my card, directly to Google and Meta?”</b> That’s the cleanest setup. If spend runs through the agency, ask whether there’s a markup and get it in writing.</li>
<li><b>“Is your fee flat, a percentage of spend, or tied to leads?”</b> Each has trade-offs, which we cover in {L('/blog/marketing-agency-pricing-models-retainer-vs-percentage/', 'retainer vs percentage of spend')}.</li>
<li><b>“What’s the setup fee, and what does it buy?”</b> Tracking, account builds and landing pages are real work. A setup fee for “onboarding” with nothing attached is not.</li>
<li><b>“What’s the minimum term and the notice period?”</b> Month-to-month after a short initial term is common. Twelve months locked with auto-renewal deserves a hard look.</li>
<li><b>“What costs extra?”</b> Landing pages, video, photography, extra platforms, rush work. Better to hear it now.</li>
</ul>
<p>For typical Houston fee ranges, see our {L('/blog/digital-marketing-cost-the-woodlands-houston/', 'digital marketing cost guide')}.</p>"""),

            ("Does a Google Partner badge mean an agency is good?", f"""<p>It means the agency cleared a bar. It’s a lower bar than most owners assume.</p>
<!--fig:partner-->
<p>Per {SRC['partner']}, a Google Partner needs an optimization score of at least 70% in its manager account, $10,000 in ad spend across managed accounts over 90 days, and at least half of its account strategists certified in Google Ads. Premier Partner goes to roughly the top 3% of Partners in a country each year, judged on factors like spend growth and client retention.</p>
<p>Two things follow. First, the badge is a reasonable minimum, and an agency selling Google Ads without it should be able to explain why. Second, optimization score rises when an account accepts Google’s recommendations, and some of those (like adding broad match keywords) aren’t always good for a small local account. So ask the useful follow-up: <b>“Which Google recommendations do you usually decline, and why?”</b> An agency that can answer that with examples knows what it’s doing.</p>
<p>Meta, Microsoft and other platforms have their own partner programs. Same rule: a floor, not a guarantee.</p>"""),

            ("Have you worked in Houston and in my industry?", f"""<p>Local knowledge matters more in a market this spread out than most people expect. A Houston campaign that treats Katy, Kingwood and Pearland as one place usually wastes money, because almost nobody drives across the whole metro for a plumber or a dentist.</p>
<ul>
<li><b>“Which parts of Houston would you target for us, and why?”</b> A good answer gets specific about your service area and the towns around it.</li>
<li><b>“Do you run Spanish-language ads?”</b> One in four Houstonians is foreign-born, per {SRC['ghp']}. If Spanish or Vietnamese matters for your customers, ask whether a native speaker writes the copy. Our {L('/blog/hispanic-marketing-houston-spanish-ads-seo/', 'Spanish-language marketing guide')} goes deeper.</li>
<li><b>“What do you change during hurricane season or a freeze?”</b> They should have an answer for pausing, shifting budget or turning on emergency messaging.</li>
<li><b>“Do you work with my direct competitors in my area?”</b> Plenty of agencies do. Ask how they handle it. Bidding against yourself through the same agency is a real conflict.</li>
</ul>
<p>Industry experience helps, but don’t overweight it. An agency that knows your industry and has never tracked a phone call is a worse bet than one that tracks everything and learns your business in a month.</p>"""),

            ("How do you use automation and AI in my campaigns?", f"""<p>Every agency uses automation now, because Google and Meta push it hard. The question is whether they steer it or just switch it on.</p>
<ul>
<li><b>“Would you run Performance Max or standard Search for us, and why?”</b> There’s a right answer for some businesses and a wrong one for others. What you want is a reason tied to your business, like how much you spend, whether you sell products, and how many conversions a month you get. Our comparison of {L('/blog/performance-max-vs-search-campaigns-local/', 'Performance Max vs Search for local businesses')} explains the trade-offs.</li>
<li><b>“Do you have auto-applied recommendations turned on in client accounts?”</b> Google lets accounts apply some recommendations automatically, including adding broad match keywords, per {SRC['auto']}. Some agencies leave it on across every client. Ask which ones they allow.</li>
<li><b>“Who writes the ads, and does a person review AI-written copy before it runs?”</b> AI drafts are fine. Ads that promise things you don’t offer, in a tone that isn’t yours, are not.</li>
<li><b>“How will you keep us showing up in AI answers?”</b> Customers increasingly ask ChatGPT and Google’s AI Overviews for local recommendations. A thoughtful answer mentions reviews, clear service pages and consistent business details, which we cover in {L('/blog/show-up-in-chatgpt-ai-search-aeo/', 'showing up in AI search')}.</li>
</ul>
<p>Worrying answer: “The algorithm handles that.” The algorithm optimizes for whatever you tell it counts as a conversion. If nobody set that up properly, it will very efficiently find you more of the wrong thing.</p>"""),

            ("Will you ever buy reviews, followers or links?", f"""<p>You want a fast, flat no. This question protects you more than anything else on the list.</p>
<p>The FTC’s rule on consumer reviews and testimonials took effect on October 21, 2024. It bans buying or selling fake reviews, paying for reviews of a particular sentiment, suppressing negative reviews through threats and buying fake social media influence like bot followers, per {SRC['ftc']}. Civil penalties were $51,744 per violation when it took effect, and the FTC has said AI-generated fake reviews are covered. Our {L('/blog/fake-reviews-rule-local-businesses/', 'post on the fake reviews rule')} covers what it means for local businesses.</p>
<p>Reviews matter enough that some agencies are tempted. {SRC['bl']} found 47% of consumers won’t use a business with fewer than 20 reviews. The legal way to get there is asking every customer, every time. Ask the agency how they’d help you do that. Good answers involve text templates and timing. Bad answers involve “review packages.”</p>"""),

            ("Do your own homework: 15 minutes of checks", f"""<p>You don’t have to take the pitch on faith. A few checks take less time than the sales call did.</p>
<!--fig:homework-->
<p>The {SRC['cpa']} is free and shows whether a Texas entity’s right to do business is active. Not a quality signal, but a lapsed status tells you something about how the firm runs itself.</p>
<p>Then call references. Ask for two current clients, ideally one that’s been there over a year. The best reference question is boring: “What do they do when something goes wrong?” Everyone has a good month. You’re buying how they handle the bad one.</p>"""),

            ("Scoring the answers: good vs worrying", f"""<p>Use this table on the call or right after. Three or more answers in the right-hand column and we’d keep looking.</p>
<!--fig:answers-->
<div class="bp-tbl"><table>
<thead><tr><th>Question</th><th>Good answer sounds like</th><th>Worrying answer sounds like</th></tr></thead>
<tbody>
<tr><td>Who works on my account?</td><td>A name, a title, a meeting before you sign</td><td>“A whole team of experts”</td></tr>
<tr><td>Who owns the accounts?</td><td>“You do. We’re added as users.”</td><td>“We use our own account for efficiency”</td></tr>
<tr><td>How do you measure success?</td><td>Qualified leads, booked jobs, cost per customer</td><td>Reach, impressions, engagement</td></tr>
<tr><td>What happens in month one?</td><td>Audit, tracking, then launch in an order</td><td>“Live by Friday”</td></tr>
<tr><td>How is spend billed?</td><td>On your card, straight to the platform</td><td>Bundled into one invoice, no breakdown</td></tr>
<tr><td>Which Google recommendations do you decline?</td><td>Specific examples with reasons</td><td>“We follow Google’s best practices”</td></tr>
<tr><td>Will you buy reviews?</td><td>“No.”</td><td>Any pause</td></tr>
<tr><td>Can I call two clients?</td><td>Names and numbers within a day</td><td>“Our clients value their privacy”</td></tr>
</tbody></table></div>
<p>We’re happy to be asked every question on this page. If you’d like to try them on us, <a href="/contact/">get in touch</a> and tell us about your business and goals; a senior strategist will build a custom plan and answer the hard ones on the call. And if you’re still deciding whether to hire anyone, start with {L(DIY, 'DIY marketing vs hiring an agency')}. Already signed and unsure? Read {L('/blog/signs-your-marketing-agency-isnt-working/', 'signs your marketing agency isn’t working')}.</p>"""),
        ],
        "faq": [
            ("What should I ask a marketing agency on the first call?",
             "Ask who will manage your account day to day, whether the ad accounts and website will be in your name, which numbers they’ll be judged on, what they’ll do in the first 90 days, how ad spend and fees are billed, and whether you can call two current clients. Note how specific each answer is. Vague replies on the first call rarely get sharper after you sign."),
            ("Should a marketing agency own my Google Ads account?",
             "No. The account should be in your company’s name with you holding Admin access, which is the only level in Google Ads that can grant and remove access and manage manager-account links. The agency can work from Standard access or link its manager account. That way, if you part ways, your history, audiences and conversion data stay with you."),
            ("What is a Google Premier Partner agency in Houston?",
             "Premier Partner is the top tier of Google’s Partners program, given each year to roughly the top 3% of Partner companies in a country based on factors like spend growth and client retention. Regular Partner status requires a 70% optimization score, $10,000 in 90-day spend across managed accounts and certified staff. It’s a useful minimum, not proof an agency fits your business."),
            ("How do I check a marketing agency’s references?",
             "Ask for two current clients, ideally one that has worked with the agency for over a year and one in a business similar to yours. Call them rather than emailing. Ask what happens when something goes wrong, how fast the agency responds, and whether results matched the pitch. Also look up the firm’s Google reviews and the Texas Comptroller’s entity status search."),
            ("Is it a red flag if a marketing agency guarantees results?",
             "Usually, yes. Nobody controls Google rankings or ad auctions, so a guarantee of first-page rankings or a fixed number of leads either has fine print that makes it meaningless or invites shortcuts that can hurt you. A trustworthy agency will tell you what it expects, what it will test and how it will report, then show you the numbers each month."),
        ],
        "figures": {
            "call": {
                "type": "steps",
                "title": "How to run a 45-minute agency sales call",
                "steps": [["Let them pitch for 10 minutes", "Then take over. You learn more from answers than from slides."], ["Ask about people and ownership first", "Who does the work, and whose name is on the accounts."], ["Ask about measurement and the first 90 days", "Listen for numbers and an order of operations."], ["Ask about money last", "Fees, setup, minimum term, what costs extra."], ["Ask for two references before you hang up", "A good agency sends them within a day."]],
                "alt": "Steps for running a sales call with a marketing agency in Houston or The Woodlands before hiring",
                "caption": "Price last, on purpose. Everything before it tells you whether the price is worth discussing.",
            },
            "owner": {
                "type": "compare",
                "title": "Whose name is on the accounts?",
                "left": {"title": "Agency-owned setup", "items": ["Ads run in the agency’s account", "Agency is primary owner of your profile", "Domain registered to the agency", "Call tracking numbers in their name", "Leaving means starting from zero"]},
                "right": {"title": "Owner-controlled setup", "items": ["Your Google Ads account, you as Admin", "You stay primary owner, agency is manager", "Domain and hosting in your company name", "Call numbers ported to you on exit", "Leaving means removing a user"]},
                "alt": "Comparison of agency-owned and owner-controlled marketing account setups for Houston businesses hiring an agency",
                "caption": "Ask on the call which column you’ll be in. Get the answer in the contract.",
            },
            "plan": {
                "type": "steps",
                "title": "What a sensible first 90 days looks like",
                "steps": [["Days 1 to 14: audit and access", "Accounts, tracking, website, profile, past results."], ["Days 15 to 30: fix tracking, then launch", "Calls and forms counted before new spend goes out."], ["Days 31 to 60: cut and test", "Search terms, negatives, new ads, landing page tweaks."], ["Days 61 to 90: report on leads and cost", "What worked, what got cut, what’s next quarter."]],
                "alt": "Steps showing a marketing agency’s first 90 days with a new Houston or The Woodlands client",
                "caption": "An agency won’t know every detail before it sees your accounts, but it should know the order.",
            },
            "partner": {
                "type": "stats",
                "title": "What it takes to be a Google Partner",
                "stats": [["70%", "minimum optimization score"], ["$10K", "managed ad spend over 90 days"], ["50%", "of strategists certified in Google Ads"], ["Top 3%", "of Partners in a country for Premier"]],
                "note": "Source: Google Ads Help",
                "alt": "Stats on Google Partner and Premier Partner requirements for marketing agencies in Houston and The Woodlands",
                "caption": f"From {SRC['partner']}.",
            },
            "homework": {
                "type": "checklist",
                "title": "Fifteen minutes of agency homework",
                "sub": "Run these before you sign",
                "items": ["Read their Google reviews, especially the replies", "Check Texas Comptroller entity status", "Look up the account manager on LinkedIn", "See how long their team has been there", "Ask for a redacted real client report", "Call two current clients", "Check their own site loads fast on your phone", "Search their name plus “complaint”"],
                "alt": "Checklist of background checks to run on a Houston marketing agency before hiring",
                "caption": "An agency whose own website is slow on a phone will probably build you a slow one.",
            },
            "answers": {
                "type": "compare",
                "title": "What you want to hear on the call",
                "left": {"title": "Keep looking", "items": ["“You’ll have a whole team”", "“We use our own ad account”", "“Engagement is way up”", "“We follow best practices”", "“Clients value their privacy”"]},
                "right": {"title": "Good sign", "items": ["A named person you meet before signing", "“Everything is in your name”", "Cost per qualified lead, by channel", "Specific recommendations they decline", "Two references within a day"]},
                "alt": "Comparison of worrying and reassuring answers from marketing agencies when Houston owners ask hiring questions",
                "caption": "Three or more answers from the left column and we’d keep looking.",
            },
        },
    },

    # ------------------------------------------------------------------ post 3: standing out in Houston
    {
        "slug": "standing-out-houston-competitive-market",
        "date": "2025-12-04",
        "modified": "2026-11-28",
        "title": "How to Stand Out in Houston’s Competitive Market: A Small Business Positioning Guide",
        "seo_title": "How to Stand Out in Houston’s Competitive Market",
        "desc": "How a small business stands out in Houston and The Woodlands: pick a slice of the map, write a sharper position, win on proof and speed, then expand.",
        "category": "Strategy",
        "icons": ["Google Business Profile", "Google Ads", "Search Console"],
        "art": "b5",
        "hero": "pins",
        "hero_alt": "Illustration of map pins for a small business standing out in Houston and The Woodlands",
        "related": ["rank-in-google-map-pack-houston", "power-of-local-landing-pages", "houston-growth-corridors-new-customers-2027"],
        "sections": [
            (None, f"""<p>7.9 million people live in the 10-county Houston-Pasadena-The Woodlands metro, according to {SRC['ghp']}. The region added 126,720 people between July 2024 and July 2025, more than any other U.S. metro, per {SRC['abc13']}. And Texas has 3.5 million small businesses, per {SRC['sba']}, a lot of them chasing the same customers you are.</p>
<p>Those numbers make Houston sound impossible for a small business. We read them the other way. A market this big is really dozens of small markets stitched together by freeways, and nobody, including the national chains, can be the obvious choice in all of them. You only have to be the obvious choice in yours.</p>"""),

            ("How do small businesses compete with big companies in Houston?", f"""<p><b>Short answer:</b> pick a slice of Houston you can actually own, by area, by customer type or by the specific job you do best. Say so in one plain sentence, back it with fresh reviews and real photos, answer leads faster than the big players can, and concentrate your budget there before expanding outward ring by ring.</p>
<p>That’s the whole strategy. The rest of this page is how to do each piece, with the Houston-specific details that make it work here.</p>
<!--fig:numbers-->
<p>This post is about positioning, the part you can mostly do yourself. If you’re weighing whether to hire help with the execution, see {L(DIY, 'DIY marketing vs hiring an agency')}.</p>"""),

            ("Houston isn’t one market. It’s dozens.", f"""<p>Look at how people actually move around here. In the 2025 Kinder Houston Area Survey, traffic was named the biggest problem facing the area by 24% of Montgomery County residents and 25% in Fort Bend, against 14% in Harris County, per {SRC['kinder']}. People in the suburbs feel the commute, and they plan their lives to avoid extra driving.</p>
<p>That matters for every local business. Someone in Magnolia isn’t driving to Pearland for a haircut, and a family in Sugar Land isn’t calling a plumber from Humble. Google builds this into the map, too. Local results are ranked on relevance, distance and prominence, per {SRC['rank']}. Distance is the one you can’t buy your way around.</p>
<!--fig:map-->
<p>So start with a map, not a slogan. Draw the area where you can serve customers well and profitably. For a shop at Research Forest and Kuykendahl that might be The Woodlands, Spring, Shenandoah and Tomball. For a service company in Katy, it might be Katy, Cypress and Fulshear. That’s your market. The other 7 million people can wait.</p>
<p>If you’re deciding where to expand next, our {L('/blog/houston-growth-corridors-new-customers-2027/', 'Houston growth corridors report')} shows where new households are moving.</p>"""),

            ("Pick a slice you can own", f"""<p>Geography is one way to narrow. There are two others, and the strongest positions usually combine two of the three.</p>
<div class="bp-tbl"><table>
<thead><tr><th>Slice by</th><th>Example position</th><th>What it lets you do</th></tr></thead>
<tbody>
<tr><td>Area</td><td>“The roofer for The Woodlands and Spring”</td><td>Tight ad radius, location pages that are actually local, faster arrival times</td></tr>
<tr><td>Customer</td><td>“Bookkeeping for Houston restaurants”</td><td>Industry-specific ads, referrals inside one community, sharper case studies</td></tr>
<tr><td>Job</td><td>“Older-home electrical upgrades”</td><td>Own a few high-value keywords instead of fighting for “electrician near me”</td></tr>
<tr><td>Area + job</td><td>“Pool remodels in Cypress and Katy”</td><td>The best of both, and very hard for a national brand to copy</td></tr>
<tr><td>Customer + language</td><td>“Vietnamese-speaking dental care in Alief and Sugar Land”</td><td>A real reason to choose you that’s nearly impossible to fake</td></tr>
</tbody></table></div>
<p>Owners resist narrowing because it feels like turning work away. You can still take the job in Pearland when it comes in. You just don’t spend your marketing money chasing it.</p>
<p>A quick test for whether your slice is right: could you name five competitors in it? If you can name fifty, it’s too big. If you can’t name any, check whether there are enough customers there, or whether you’ve found something good.</p>"""),

            ("Write the one sentence that makes you different", f"""<p>Most local business websites in Houston say the same four things: family-owned, quality work, great service, competitive prices. Every competitor says them too, so they carry no information.</p>
<!--fig:claims-->
<p>A useful position sentence has three parts: who it’s for, what you do, and one fact a competitor can’t easily claim. “We fix AC in The Woodlands and Spring, and if we’re not there inside four hours, the diagnostic is on us” is a position. “Quality HVAC service you can trust” is wallpaper.</p>
<p>Facts that work as differentiators, roughly in order of strength:</p>
<ul>
<li>A specific promise with a consequence (arrival time, callback time, price-hold)</li>
<li>A number nobody else can match (years in one neighborhood, jobs completed in one master-planned community)</li>
<li>A specialty or certification that matters to the customer, said in plain words</li>
<li>A language you serve customers in</li>
<li>Something about how you work (photos of every job texted to you, one crew start to finish)</li>
</ul>
<p>Then use the exact sentence everywhere: the top of your homepage, your Business Profile description, your ad headlines, the way you answer the phone. Repetition is what makes a position stick. Our post on {L('/blog/brand-voice-sound-like-you/', 'finding a brand voice that sounds like you')} helps with the wording.</p>"""),

            ("Proof beats claims: reviews in a crowded market", f"""<p>When a customer is choosing between three businesses in a map result, reviews are usually the tiebreaker. {SRC['bl']} found 97% of consumers check reviews for local businesses, and 41% always read them, up from 29% a year earlier.</p>
<!--fig:reviews-->
<p>The bar keeps moving up. 31% will only use a business rated 4.5 stars or higher, up from 17% in 2025, and 74% only consider reviews from the last three months. A competitor with 400 reviews from 2021 and nothing since is more beatable than they look. Fifteen recent ones with detailed replies can outweigh them for a lot of shoppers.</p>
<p>Make reviews do positioning work. If your sentence is about speed, reply to reviews by thanking people for mentioning the response time. If it’s about one neighborhood, the reviews from that neighborhood are worth gold. Never write or buy them, though. Fake reviews carry federal penalties now (our {L('/blog/fake-reviews-rule-local-businesses/', 'fake reviews rule post')} explains), and the {L('/blog/complete-guide-google-reviews/', 'Google reviews guide')} shows how to ask the right way.</p>"""),

            ("Local proof beyond reviews", f"""<p>Reviews are the main proof, not the only one. In a market as big as Houston, signs that you’re part of a specific community do a lot of quiet work.</p>
<p>Sponsor the things your slice of customers actually attends: the Little League in Spring, the high school booster club in Magnolia, a 5K that finishes near Hughes Landing. Pick fewer and show up in person. A banner nobody connects to a face doesn’t do much.</p>
<p>Get mentioned in local press. Community Impact, neighborhood newsletters and the Houston Business Journal cover small businesses that give them a real story, like an expansion, a hiring push or a useful seasonal tip with your name attached. Those mentions build trust with readers, and the links count toward the prominence Google describes. Our guide to {L('/blog/get-press-coverage-houston-the-woodlands/', 'getting press coverage in Houston and The Woodlands')} has the pitch templates.</p>
<p>And show the work. A gallery of jobs labeled by neighborhood (“kitchen remodel, Grogan’s Mill”) tells a visitor you’ve already been on their street. A national competitor’s stock photo can’t say that.</p>"""),

            ("Own your corner of Google Maps", f"""<p>There’s no way to pay for a better local ranking on Google, per {SRC['rank']}. For a small business, that’s good news. The map pack is one of the few places where a well-run local shop can sit above a national brand.</p>
<p>The work is plain and steady: the right primary category, services listed in the words customers use, real photos from real jobs, hours that are right, fresh reviews, and a website with a page for each service and the areas you serve.</p>
<!--fig:audit-->
<p>Prominence includes links to your business from other sites and the number and rating of your reviews, per the same Google page, so local press and sponsorships help too.</p>
<p>Two Houston traps. Service-area businesses sometimes list a virtual office in the Galleria to look central. Google’s guidelines don’t allow unstaffed virtual offices and profiles get suspended for it, and the address doesn’t help customers in Conroe anyway. And multi-location businesses often point every profile at the homepage. Each location should link to its own page.</p>
<p>The full playbook lives in our guides to {L('/blog/rank-in-google-map-pack-houston/', 'ranking in the Houston map pack')} and {L('/blog/power-of-local-landing-pages/', 'local landing pages')}.</p>"""),

            ("Out-serve the big brands on speed", f"""<p>A national chain has more money than you. It almost never has a faster phone.</p>
<p>Here’s a hypothetical that plays out daily. A homeowner in Kingwood submits the same quote request to three companies at 7:40 p.m. One calls back the next afternoon. One sends an automated email. One texts back in four minutes with a real name and two time slots. The third company usually gets the job, and it costs nothing extra.</p>
<p>Speed shows up on your website too. A site that loads fast on a phone in a Kroger parking lot, puts the phone number at the top and has a form that works is a competitive advantage. Plenty of big-brand sites are slow and generic because they’re built to serve every city at once. Our {L('/blog/speed-to-lead-response-time-follow-up-crm/', 'speed-to-lead guide')} covers the follow-up side, and {L('/blog/10-website-mistakes-costing-customers/', 'website mistakes that cost customers')} covers the site.</p>"""),

            ("Houston’s diversity is a positioning opportunity", f"""<p>One in four Houstonians is foreign-born, according to {SRC['ghp']}. For many businesses, the language you serve customers in is the easiest real differentiator available.</p>
<p>This only works if it’s true all the way through. A Spanish ad that leads to an English-only website and a receptionist who can’t switch languages does more harm than no ad. If you have bilingual staff, say so in your Business Profile, put the language on your site, and run ads in that language with copy written by a native speaker.</p>
<p>Our guides to {L('/blog/hispanic-marketing-houston-spanish-ads-seo/', 'Spanish-language marketing in Houston')} and {L('/blog/asian-american-marketing-houston/', 'Asian American marketing in Houston')} go into channels and examples.</p>"""),

            ("Show up more often in fewer places", f"""<p>A small budget spread across all of Greater Houston buys a little bit of visibility everywhere, which in practice feels like none. The same budget concentrated on your slice means the same people see you in search, on the map, in their feed and on a yard sign, and that repetition is what makes a small business feel established.</p>
<!--fig:focus-->
<p>In practice, concentrating means a tighter ad radius, fewer keywords with clearer intent, social ads aimed at a handful of ZIP codes or towns (where the ad category allows it), and offline work like sponsorships or mailers in the same area. Our {L('/blog/eddm-direct-mail-cost-the-woodlands-houston/', 'EDDM direct mail cost guide')} shows how to cover specific neighborhoods with mail.</p>
<p>AI search is part of this now. BrightLocal found use of ChatGPT and other generative AI tools for local recommendations jumped from 6% to 45% in a year. Those tools tend to recommend businesses that are clearly described and well reviewed in a specific place, which is exactly what a sharp position produces. More in our guide to {L('/blog/show-up-in-chatgpt-ai-search-aeo/', 'showing up in ChatGPT and AI search')}.</p>"""),

            ("How long does it take to stand out locally?", f"""<p>Longer than an ad campaign, shorter than most owners fear. In accounts we’ve worked on, a business that commits to one slice usually sees map and review improvements inside three months and steadier lead flow within six. Here’s the order we’d go in.</p>
<!--fig:rings-->
<p>Before expanding to the next ring, check that the first one is actually won: you’re in the map pack for your main service in your home area most of the time, you have more recent reviews than the competitors around you, and you know your cost per customer there. Then add the next town, with its own page, its own photos and its own reviews. Moving from The Woodlands to Conroe, then Magnolia, then Montgomery is slower than buying “Houston” keywords on day one. It’s also how most of the strong local brands north of Houston got built.</p>
<p>If you’d like help working out your slice and what it would take to win it, <a href="/contact/">get in touch</a> and tell us about your business and goals. A senior strategist will build a custom plan. And if you’re interviewing agencies for the job, take our {L(QS, 'questions to ask before hiring a marketing agency')} to the call.</p>"""),
        ],
        "faq": [
            ("How can a small business compete with big chains in The Woodlands?",
             "Compete where chains are weakest: local relevance and speed. Pick a clear service area such as The Woodlands, Spring and Shenandoah, describe what makes you different in one specific sentence, keep fresh reviews coming in, and answer calls and forms within minutes. Chains have bigger budgets but rarely respond fast or build pages and profiles that feel truly local."),
            ("What is the best way to get noticed as a new business in Houston?",
             "Start with a complete Google Business Profile and a website with a page for each main service and area you serve. Ask every early customer for a review, reply to all of them, and post real photos. Then focus a small ad budget on your immediate area rather than all of Houston. Sponsorships and chamber events in that same area reinforce what people see online."),
            ("Should I target all of Houston or just my area?",
             "Your area, at least at first. Google ranks local results partly on distance, and most customers in the Houston suburbs won’t drive across the metro for everyday services. Spending a small budget across the whole region buys little visibility anywhere. Win your home area first, then expand one neighboring town at a time with its own page and reviews."),
            ("How many Google reviews does a Houston business need to compete?",
             "There’s no fixed number, but BrightLocal’s 2026 survey found 47% of consumers won’t use a business with fewer than 20 reviews, and 74% only consider reviews from the last three months. Recency matters as much as total count. Aim to get past 20 quickly, then keep a steady flow every month so your newest reviews are always recent."),
            ("What makes a business stand out on Google Maps in Houston?",
             "Google says local results depend on relevance, distance and prominence, and you can’t pay for a better ranking. In practice that means choosing the right primary category, listing services in customers’ words, keeping hours accurate, adding real photos, earning recent reviews with replies, and linking each location to its own page. Local press and sponsorship links also help prominence."),
        ],
        "figures": {
            "numbers": {
                "type": "stats",
                "title": "How big the Houston market really is",
                "stats": [["7.9M", "people in the 10-county metro"], ["126.7K", "added from mid-2024 to mid-2025"], ["3.5M", "small businesses in Texas"], ["1 in 4", "Houstonians born abroad"]],
                "note": "Sources: Greater Houston Partnership, Census via ABC13, SBA Office of Advocacy",
                "alt": "Stats on Houston metro population, growth and small business competition for businesses in Houston and The Woodlands",
                "caption": f"From {SRC['ghp']}, {SRC['abc13']} and {SRC['sba']}.",
            },
            "map": {
                "type": "map",
                "title": "Own your slice of Houston first",
                "sub": "Example service area for a business based in The Woodlands",
                "highlight": ["The Woodlands", "Spring", "Shenandoah", "Tomball", "Conroe"],
                "note": "Illustrative example: draw yours around where you can serve well and profitably",
                "alt": "Map of Greater Houston highlighting an example service area around The Woodlands, Spring, Shenandoah, Tomball and Conroe",
                "caption": "Most customers won’t drive across the metro for everyday services, so neither should your ad budget.",
            },
            "claims": {
                "type": "compare",
                "title": "Claims customers ignore vs claims they believe",
                "left": {"title": "Wallpaper", "items": ["Family-owned and operated", "Quality work you can trust", "Great customer service", "Competitive prices", "Serving all of Houston"]},
                "right": {"title": "A real position", "items": ["On-site within four hours in The Woodlands and Spring", "1,100 jobs in one master-planned community", "Fixed price quoted before work starts", "Bilingual crew and office, English and Spanish", "Photos of every job texted to you"]},
                "alt": "Comparison of generic and specific marketing claims for small businesses standing out in Houston and The Woodlands",
                "caption": "Right-hand claims are examples. Use only the ones that are true for you, and say them everywhere.",
            },
            "reviews": {
                "type": "stats",
                "title": "What local shoppers expect from reviews in 2026",
                "stats": [["97%", "check reviews for local businesses"], ["74%", "only consider the last three months"], ["31%", "only use businesses rated 4.5+"], ["47%", "skip businesses under 20 reviews"]],
                "note": "Source: BrightLocal Local Consumer Review Survey 2026",
                "alt": "Stats on consumer review expectations that help a Houston or The Woodlands small business stand out",
                "caption": f"From {SRC['bl']}.",
            },
            "focus": {
                "type": "columns",
                "title": "Same budget, spread vs concentrated",
                "sub": "Share of local searches where you appear, by area",
                "labels": ["Home area", "Next town", "Metro-wide", "Home area", "Next town", "Metro-wide"],
                "values": [22, 12, 4, 68, 30, 0],
                "highlight": [3, 4],
                "y_label": "Visibility",
                "note": "Illustrative example: left three bars spread across Houston, right three concentrated on one slice",
                "alt": "Column chart comparing a Houston small business ad budget spread metro-wide versus concentrated on The Woodlands area",
                "caption": "Concentrating gives up the metro you couldn’t win anyway. Illustrative example.",
            },
            "rings": {
                "type": "steps",
                "title": "Expand ring by ring",
                "steps": [["Months 1 to 3: win your home base", "Profile, reviews, service pages and tight ads in one or two towns."], ["Months 4 to 6: prove it", "Map pack most days, more recent reviews than rivals, known cost per customer."], ["Months 7 to 9: add the next town", "Its own page, photos, reviews and ad group."], ["Months 10 to 12: repeat or deepen", "Another ring, or a second specialty in the area you already own."]],
                "alt": "Steps for a The Woodlands or Houston small business to expand its marketing one area at a time",
                "caption": "Slower than buying “Houston” keywords on day one, and far more likely to stick.",
            },
            "audit": {
                "type": "checklist",
                "title": "Ten-minute positioning check",
                "sub": "Search your main service from your home area on a phone",
                "items": ["Do you appear in the map pack?", "Is your newest review under a month old?", "Does your profile say what makes you different?", "Does your homepage say who you serve and where?", "Is there a page for each main service?", "Is there a page for each town you serve?", "Can someone call you in one tap?", "Would a stranger know why to pick you?"],
                "alt": "Checklist for a Houston or The Woodlands small business to check how well it stands out in local search",
                "caption": "Every “no” is a cheaper fix than more ad spend.",
            },
        },
    },
]
