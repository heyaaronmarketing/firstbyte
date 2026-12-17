"""Batch 24 (module x_b): what an owner should expect in the first 90 days with a new marketing agency (week-by-week,
told from the owner's side), and a fill-in marketing brief / RFP template with a filled sample for a hypothetical
The Woodlands business, plus how to compare the proposals that come back.

Research, 90-day post: Google Ads Help on access levels (Admin is the only level that grants access, changes access
levels and accepts manager-account links; single-admin warning about tags); Google Ads Help on Smart Bidding learning
(Learning status shows for up to 7 days; evaluate over 2 conversion cycles or 2 weeks, whichever is longer; new bid
strategies, adding/removing campaigns or keywords and big conversion-goal changes trigger it; budget, target, creative
and location changes do not); Google Business Profile Help on owners and managers (many owners, one primary owner;
managers can't add or remove users); Analytics Help on roles and on data retention (2 or 14 months for standard
properties); Search Console Help on owners, full and restricted users; Jon Loomer on Meta's learning phase (Meta's
docs still reflect about 50 optimization events in 7 days); Search Engine Roundtable on Google's 4-to-12-month SEO
guidance; Google Ads Help on enhanced conversions for leads and website call conversions; ICANN Lookup; Fox 26 on
RODEOHOUSTON 2027 dates (March 2-21); NOAA on hurricane season (June 1 to Nov. 30).

Research, brief post: ANA press release on the ANA/4A's agency search guidelines ("Every phase of a review requires a
brief for the agency"); Google Search Central "Do you need an SEO?" (questions to ask, including results and
timeframe); Texas Comptroller publication 96-259, Taxable Services (web hosting, website creation and maintenance are
data processing; 20% of the charge is exempt); Census QuickFacts for The Woodlands CDP (114,436 in the 2020 Census;
median household income $140,701, 2020-2024); Google Ads access levels; Google Business Profile roles; ICANN Lookup.
All sample business numbers, proposal prices and scores are labeled hypothetical or illustrative. Meta's own learning
phase help page would not load from here, so the 50-event figure is attributed to Jon Loomer's reading of it.
"""

A = lambda url, name: f'<a href="{url}" target="_blank" rel="noopener">{name}</a>'  # noqa: E731

SRC = {
    # shared
    "gads_access": A("https://support.google.com/google-ads/answer/9978556", "Google Ads’ access levels page"),
    "gbp": A("https://support.google.com/business/answer/3403100", "Google’s Business Profile owners and managers page"),
    "icann": A("https://lookup.icann.org/en", "ICANN Lookup"),
    # 90-day post
    "ga4roles": A("https://support.google.com/analytics/answer/9305587", "Google Analytics’ roles page"),
    "ga4ret": A("https://support.google.com/analytics/answer/7667196", "Google Analytics’ data retention page"),
    "gsc": A("https://support.google.com/webmasters/answer/7687615?hl=en", "Search Console’s owners and permissions page"),
    "learn": A("https://support.google.com/google-ads/answer/13020501", "Google’s Smart Bidding learning page"),
    "meta": A("https://www.jonloomer.com/learning-phase/", "Jon Loomer’s read of Meta’s learning phase docs"),
    "seo": A("https://www.seroundtable.com/google-give-seos-4-12-months-23419.html", "Search Engine Roundtable"),
    "ecl": A("https://support.google.com/google-ads/answer/15713840?hl=en", "enhanced conversions for leads"),
    "calls": A("https://support.google.com/google-ads/answer/6095883?hl=en", "website call conversions"),
    "rodeo": A("https://www.fox26houston.com/news/2027-houston-rodeo-genre-calendar-concert-lineup", "Fox 26"),
    "noaa": A("https://www.noaa.gov/news-release/noaa-predicts-below-normal-2026-atlantic-hurricane-season", "NOAA"),
    # brief post
    "ana": A("https://www.ana.net/content/show/id/27105", "the ANA and 4A’s agency search guidelines"),
    "needseo": A("https://developers.google.com/search/docs/fundamentals/do-i-need-seo", "Google’s own “Do you need an SEO?” page"),
    "txtax": A("https://comptroller.texas.gov/taxes/publications/96-259.php", "the Texas Comptroller’s taxable services publication"),
    "census": A("https://www.census.gov/quickfacts/fact/table/thewoodlandscdptexas/PST045224", "Census QuickFacts"),
}

L = lambda href, text: f'<a href="{href}">{text}</a>'  # noqa: E731

POSTS = [
    # ------------------------------------------------------------------ post 1: first 90 days
    {
        "slug": "what-to-expect-first-90-days-marketing-agency",
        "title": "What to Expect in the First 90 Days With a Marketing Agency",
        "seo_title": "First 90 Days With a Marketing Agency: What to Expect",
        "desc": "A week-by-week look at the first 90 days with a new marketing agency, from logins and tracking fixes to launch and the day-90 review, for Houston owners.",
        "category": "Strategy",
        "icons": ["Google Ads", "Google Analytics", "Google Business Profile"],
        "art": "b2",
        "hero": "clock",
        "hero_alt": "Illustration of a clock for the first 90 days with a new marketing agency in Houston and The Woodlands",
        "related": ["questions-before-hiring-marketing-agency", "signs-your-marketing-agency-isnt-working", "who-owns-google-ads-account-switch-agencies"],
        "sections": [
            (None, f"""<p>Our verdict first: don’t judge a new agency on month one, and don’t wait until month six to judge it either. Day 90 is the fair line for paid ads.</p>
<p><b>The short answer:</b> in the first 90 days with a marketing agency, expect two weeks of access, audits and tracking fixes, campaigns live by week three or four, a first real report around day 30, and a call on whether paid ads are working at about day 90. SEO runs on a longer clock. What you should see by each date is below.</p>
<p>This is written from your side of the table. Not what the agency does on its whiteboard, but what lands in your inbox, what you have to do yourself, and what should worry you if it hasn’t happened yet. We’re an agency in The Woodlands, so we’ve sat on the other side of this plenty of times. The timing below is how we’d expect a competent agency to run a Houston local business account with Google Ads, Meta and local SEO. Bigger accounts or a new website stretch it.</p>
<!--fig:bydate-->"""),

            ("The whole 90 days on one page", f"""<p>Print this and stick it next to the contract. If your agency’s plan looks wildly different, ask why. Some differences are fine (a new website pushes launch back a month). Some aren’t (no tracking work at all).</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>When</th><th>What the agency is doing</th><th>What you do</th><th>What you should see</th></tr></thead>
<tbody>
<tr><td>Week 0 (signing)</td><td>Sends an onboarding form and an access list</td><td>Collect logins, name one decision-maker</td><td>A kickoff date on the calendar</td></tr>
<tr><td>Week 1</td><td>Kickoff call, audits of ads, site and tracking</td><td>Grant access in your own name</td><td>Written list of what they found</td></tr>
<tr><td>Week 2</td><td>Fixes tracking, writes the 90-day plan</td><td>Approve the plan, offers and budget</td><td>Test form and test call showing up as conversions</td></tr>
<tr><td>Weeks 3-4</td><td>Builds and launches campaigns</td><td>Approve ads, answer the phone fast</td><td>Ads live, first leads, first weekly note</td></tr>
<tr><td>Weeks 5-6</td><td>Cuts waste, adds negatives, tests ads</td><td>Mark which leads were good</td><td>First monthly report (around day 30-35)</td></tr>
<tr><td>Weeks 7-9</td><td>Shifts budget to what works, second round of creative</td><td>Share booked jobs and revenue</td><td>Cost per lead settling down</td></tr>
<tr><td>Weeks 10-13</td><td>Prepares the day-90 review</td><td>Block an hour for it</td><td>A keep, change or stop decision for each channel</td></tr>
</tbody></table></div>
<p>If you haven’t hired anyone yet, our {L('/blog/questions-before-hiring-marketing-agency/', 'questions to ask before hiring a marketing agency')} include asking for exactly this plan in writing. An agency that can’t sketch its first 90 days before you sign rarely gets clearer after.</p>"""),

            ("Week 0 and week 1: who owns the accounts?", f"""<p>The first week is boring on purpose. You should be handing over access, not passwords, and every account should stay in your company’s name. Expect a list like the one below within a day or two of signing. If the agency asks you to just send your Google password, push back.</p>
<!--fig:access-->
<p>The details that trip owners up:</p>
<ul>
<li><b>Google Ads.</b> Keep yourself as Admin. Per {SRC['gads_access']}, Admin is the only level that can grant access, change access levels and accept or reject manager-account links. The agency links its manager account or gets Standard access. Google also warns that an account with a single administrator can lose access to its tags if that person disappears, so add a second Admin from your company. Path: Admin, then Access and security.</li>
<li><b>Google Business Profile.</b> A profile can have many owners but only one primary owner, per {SRC['gbp']}. That should be you. The agency works fine as a manager, which can edit info, answer reviews and post, but can’t add or remove users.</li>
<li><b>Google Analytics and Search Console.</b> You hold Administrator in Analytics (“full control,” per {SRC['ga4roles']}). The agency usually needs Editor or Marketer. In Search Console you stay a verified owner; the agency can be a full user or a delegated owner, per {SRC['gsc']}.</li>
<li><b>Domain and website.</b> Look up your domain on {SRC['icann']} and check the registrant is your business, not a former web designer.</li>
</ul>
<p>Our post on {L('/blog/who-owns-google-ads-account-switch-agencies/', 'who owns your Google Ads account when you switch agencies')} covers every asset in detail, including Meta business portfolios and call-tracking numbers. Do it now. Sorting out ownership in week one takes an hour. Sorting it out in month nine, after a falling-out, can take weeks.</p>
<p>Also in week 1: a kickoff call. It should feel like an interview of you: your best customer, the jobs that make money and the ones you’d rather not get, where you work and where you won’t drive at 4 p.m. on I-45. A good agency leaves that call with things you didn’t think to say. If they spent it presenting their own slides, that’s a small warning.</p>"""),

            ("Week 2: tracking fixes before anyone spends a dollar", f"""<p>This is the step owners don’t see and the one we’d least want skipped. In accounts we’ve taken over, the same problems come up again and again: the form submission is counted twice, phone calls aren’t counted at all, or the “conversion” is someone viewing the contact page. If that isn’t fixed, the next 80 days of numbers are fiction.</p>
<!--fig:fixes-->
<p>By the end of week 2 you should get a short note saying what was broken, what they changed, and proof. Proof means a test form and a test call that show up in Google Ads as conversions. Ask for a screenshot. It’s a reasonable request and it takes five minutes.</p>
<p>A few specifics worth knowing about. Google Analytics only keeps detailed event data for 2 or 14 months on a standard property, per {SRC['ga4ret']}, and the setting lives under Admin, then Data collection and modification, then Data retention. Set it to 14 months now, because you’ll want to compare this spring to last spring. Calls from your website can be tracked as {SRC['calls']} with a forwarding number. And if most of your sales close later by phone or in person, ask about {SRC['ecl']}, which lets you send Google the leads that actually turned into jobs.</p>
<p>The full how-to lives in our guide to {L('/blog/track-form-submissions-phone-calls-ga4-google-ads/', 'tracking form submissions and phone calls in GA4 and Google Ads')}, and the case for call tracking is in {L('/blog/call-tracking-which-ads-make-phone-ring/', 'which ads make the phone ring')}. Your job this week is smaller: approve the plan, confirm the offers and the budget, and tell them who answers the phone.</p>"""),

            ("Weeks 3 and 4: launch, and the first nervous week", f"""<p>Campaigns go live somewhere between day 15 and day 30. Faster than that usually means tracking was skipped. Much slower usually means the agency is waiting on you (approvals, photos, a landing page) or is behind on its own work. Ask which.</p>
<p>The first week of a new Google Ads campaign is noisy, and that’s normal. Google says a new Smart Bidding strategy shows a “Learning” status for up to 7 days, and that results should be evaluated over two conversion cycles or two weeks, whichever is longer, per {SRC['learn']}. Changing budgets, targets or ads doesn’t restart that, but adding or removing keywords and campaigns inside the strategy does. So the agency should be making small, steady edits. Big daily rebuilds are a sign of panic, not diligence.</p>
<p>Meta has its own version. An ad set generally needs about 50 optimization events in the 7 days after its last significant edit to leave learning, according to {SRC['meta']}. A local service business on a modest budget may not hit that on leads, which is why agencies sometimes start with a higher-volume goal and switch later. Ask what they’re optimizing for and why.</p>
<p>What you should see in weeks 3 and 4: ads you approved before they ran, a short weekly note (three or four lines is plenty), and the first leads coming in. What you should be doing: answering those leads fast. A new campaign that sends you a form at 2 p.m. and gets a call back the next morning is being judged unfairly. Our post on {L('/blog/speed-to-lead-response-time-follow-up-crm/', 'speed to lead')} explains why the first five minutes matter so much.</p>
<p>A Houston and The Woodlands detail worth planning around: if your 90 days start in January, weeks 8 to 11 run straight into RODEOHOUSTON (March 2 to 21, 2027, per {SRC['rodeo']}) and spring break. Start in June and you’re in hurricane season, which runs to Nov. 30, per {SRC['noaa']}. Neither is a reason to wait. Both are reasons to compare against the same weeks last year, not against last month.</p>"""),

            ("What should the first marketing report show?", f"""<p>The first monthly report usually arrives around day 30 to 35. It should fit on one or two pages and answer three questions: what we spent, what it produced, and what we’re changing. If it opens with impressions and ends with “engagement is up,” ask for the version with leads in it.</p>
<!--fig:report-->
<p>The most useful report we can picture for a local service business follows a lead all the way down: clicks, leads, leads that were real, appointments, jobs. The agency can only see the top half on its own. The bottom half comes from you, which is why weeks 5 to 9 ask you to mark which leads were good and share booked jobs. Owners who skip this get reports full of cost per lead and no idea what a customer costs. Our explainer on {L('/blog/understanding-cost-per-lead/', 'cost per lead')} shows why those two numbers can point in opposite directions.</p>
<p>By the first report, expect a search terms review for Google Ads (what people actually typed) with a list of negatives added. Expect a note on lead quality, even if it’s “too early, here’s what we’re watching.” And expect at least one thing they’re changing because of the data. A first report where nothing changes is a report on an account nobody is managing.</p>"""),

            ("Weeks 5 to 9: the middle stretch", f"""<p>This is where most of the real work happens and the least gets said about it. Waste gets cut. Budget moves from the campaign that brings tire-kickers to the one that brings booked jobs. The second round of ads gets written using what the first round taught.</p>
<p>From your side it should look like this: cost per lead stops jumping around by week 7 or 8, junk leads go down, and you start to recognize the leads as the kind of customer you wanted. If you serve The Woodlands, Spring and Conroe but half the calls are from Pearland, that should be fixed by now.</p>
<!--fig:ramp-->
<p>The chart is illustrative, and real accounts are lumpier. Weather moves Houston demand more than most owners expect. A freeze week, a 100-degree week or a tropical storm can swing calls for HVAC, plumbing and roofing companies harder than any ad change. A good agency will tell you that in the weekly note instead of taking credit for it, or blaming it.</p>"""),

            ("When should you judge whether a marketing agency is working?", f"""<p>Around day 90 for paid search and paid social, if the tracking was fixed in week 2 and the budget was big enough to produce a few dozen leads. Later for SEO. Google’s own guidance has long been that SEO work takes four months to a year to show benefit, per {SRC['seo']}. Our post on {L('/blog/how-long-does-seo-take-houston-the-woodlands/', 'how long SEO takes in Houston and The Woodlands')} breaks that down by situation.</p>
<!--fig:clocks-->
<p>So at day 90, judge each channel on its own clock. For ads: are leads coming in at a cost you can live with, and are they turning into jobs? For SEO: has the technical work been done, are your pages and Google Business Profile improving, and are more of the right search terms showing up in Search Console? Rankings alone at day 90 aren’t a fair test. Effort and direction are.</p>
<!--fig:judge-->
<p>If the honest answer at day 90 is “not working,” the review should say why and what changes. Sometimes it’s the offer, the website or how fast the phone gets answered, and a good agency will say so even when it’s awkward. If it can’t say why, read our post on {L('/blog/signs-your-marketing-agency-isnt-working/', 'signs your marketing agency isn’t working')} before you sign for another quarter.</p>"""),

            ("Red flags by day 30, day 60 and day 90", f"""<p>Small hiccups are normal in any new relationship. These aren’t.</p>
<ul>
<li><b>By day 30:</b> you still don’t have Admin on your own ad accounts. Nobody has shown you a test conversion. Ads went live without you seeing them. You can’t name the person who runs your account.</li>
<li><b>By day 60:</b> reports show clicks and impressions but no leads. Nobody has asked which leads turned into customers. The search terms report still shows searches you’d never want (jobs, DIY, free, competitor names you didn’t approve).</li>
<li><b>By day 90:</b> there’s no written review, or it doesn’t recommend changing anything. The plan for the next 90 days is the same as the plan for the first 90.</li>
</ul>
<p>Several of these trace back to the contract. If yours has a long lock-in, unclear ownership or a setup fee that doesn’t say what it buys, our guide to {L('/blog/marketing-agency-contract-red-flags/', 'marketing agency contract red flags')} walks through each clause.</p>"""),

            ("Your side of the deal", f"""<p>Agencies don’t like to say this to clients, so we will: a lot of first quarters go sideways because of the owner, not the agency. Not from bad intent, just from being busy.</p>
<p>What helps most, in order: answer leads within minutes during business hours. Approve things within two business days. Tell the agency when something changes (you hired a tech, a truck broke down, you’re booked out three weeks). Share booked-job numbers monthly, even rough ones. And keep one person as the decision-maker so feedback doesn’t arrive from three directions.</p>
<p>That’s the whole list. If you do those five things and the agency still can’t show progress by day 90, you’ll know it’s them.</p>
<p>If you’re at week zero, or stuck somewhere in the middle of a first quarter that feels off, and want a senior strategist to lay out what your first 90 days should look like, <a href="/contact/">get in touch</a>. Tell us what you sell, where you work and what you’re spending, and we’ll build the plan around that. Our {L('/services/search-marketing/', 'search marketing')} and {L('/services/paid-social-advertising/', 'paid social')} pages show what the work covers.</p>"""),
        ],
        "faq": [
            ("How long does it take for a marketing agency to get results?",
             "For paid search and paid social, expect early leads in the first few weeks after launch and a fair read on cost per lead and lead quality around day 90, assuming tracking was fixed first. SEO usually takes four months to a year to show benefit, according to Google’s longstanding guidance. Anyone promising page-one rankings or a set number of leads in the first month is guessing."),
            ("What should a marketing agency do during onboarding?",
             "A good onboarding covers four things in the first two weeks: getting access to your accounts while you keep ownership, a kickoff call about your customers and service area, an audit of your current ads, website and tracking, and fixing that tracking so forms and calls count as conversions. You should receive a written plan for the first 90 days before any new ad spend starts."),
            ("Should I give my marketing agency my Google password?",
             "No. Invite the agency to each account with its own login instead. In Google Ads, keep yourself as Admin and give the agency Standard access or link its manager account. In Google Business Profile, stay the primary owner and add the agency as a manager. That way you can remove access in one click and your account history stays with your business."),
            ("Is it normal for Google Ads leads to drop after an agency takes over?",
             "A short dip can be normal in the first two or three weeks, especially if the agency fixed tracking that was double counting or cut keywords that brought junk. Ask whether the old numbers were real before comparing. A drop in booked jobs, rather than reported leads, that lasts past week six is worth a direct conversation about what changed."),
            ("Can I cancel a marketing agency after 90 days?",
             "That depends entirely on your contract. Many local agencies work month to month or with a 30-day notice period, while others lock clients into six or twelve months. Check the term, the notice period and what happens to your accounts and creative on the way out before you sign. A 90-day trial period or a short first term is a reasonable thing to ask for."),
        ],
        "figures": {
            "bydate": {
                "type": "stats",
                "title": "What you should have by each date",
                "stats": [["Day 7", "Access granted, accounts still in your name"], ["Day 14", "Test form and call counted as conversions"], ["Day 35", "First monthly report with leads, not just clicks"], ["Day 90", "Keep, change or stop call for each channel"]],
                "note": "Our expectations for a local service account, not an industry standard",
                "alt": "Four milestones for the first 90 days with a marketing agency for Houston and The Woodlands business owners",
                "caption": "If day 14 slips, every number after it is suspect.",
            },
            "access": {
                "type": "checklist",
                "title": "Week 1 access and ownership checklist",
                "sub": "Everything stays in your company’s name; the agency gets invited",
                "items": ["Google Ads: you are Admin, agency is Standard or linked manager", "A second Admin from your own company", "Google Business Profile: you are primary owner", "Google Analytics: you are Administrator", "Search Console: you are a verified owner", "Meta business portfolio owned by you, agency added as partner", "Domain registrant is your business (check ICANN Lookup)", "Website and hosting logins in a company email", "Call-tracking numbers on an account you can see"],
                "alt": "Checklist of account access and ownership for Houston and The Woodlands businesses in week one with a new marketing agency",
                "caption": "An hour of work in week one saves a hostage negotiation later.",
            },
            "fixes": {
                "type": "steps",
                "title": "The week 2 tracking fix, in order",
                "sub": "What a careful agency does before new ad spend",
                "steps": [["List conversions", "Every form, call and booking, and where each is counted today"], ["Remove junk", "Page views and duplicate form counts stop being conversions"], ["Track calls", "Forwarding numbers on the site, calls from ads counted"], ["Test it", "Submit a form and place a call; both appear in Google Ads"], ["Report back", "A short note with what changed and a screenshot"]],
                "alt": "Five-step process for fixing conversion tracking for a Houston and The Woodlands business before launching ads",
                "caption": "Ask for the screenshot. It takes five minutes and settles the question.",
            },
            "report": {
                "type": "funnel",
                "title": "What a first report should follow",
                "stages": [["Clicks and calls", "agency sees"], ["Leads", "agency sees"], ["Real leads", "you confirm"], ["Appointments", "you confirm"], ["Booked jobs", "you confirm"]],
                "note": "The bottom three need numbers from you",
                "alt": "Funnel showing what a first marketing report should track for a Houston and The Woodlands business, from clicks to booked jobs",
                "caption": "The agency can see the top half alone. The half that pays the bills comes from you.",
            },
            "ramp": {
                "type": "columns",
                "title": "How a new account often settles",
                "sub": "Tracked leads per week, first 13 weeks",
                "labels": ["W1", "W2", "W3", "W4", "W5", "W6", "W7", "W8", "W9", "W10", "W11", "W12", "W13"],
                "values": [8, 6, 22, 30, 34, 41, 46, 52, 55, 58, 54, 63, 66],
                "highlight": [12],
                "y_label": "Leads",
                "note": "Illustrative example: no ads in weeks 1-2 while tracking is fixed",
                "alt": "Illustrative column chart of weekly leads in the first 13 weeks with a new marketing agency for a Houston and The Woodlands business",
                "caption": "Weeks 1 and 2 look quiet because nothing new is running yet. Judge the slope after launch.",
            },
            "clocks": {
                "type": "bars",
                "title": "When each channel can be judged fairly",
                "sub": "Weeks from launch, in accounts we’ve run",
                "items": [["Google Ads, search", 10, "8-12 wks"], ["Local Services Ads", 8, "6-10 wks"], ["Meta lead campaigns", 10, "8-12 wks"], ["Google Business Profile work", 14, "12-16 wks"], ["SEO", 40, "4-12 mos"]],
                "highlight": [4],
                "note": "Our experience; SEO range from Google’s guidance. Depends on budget and lead volume.",
                "alt": "Bar chart of how long each marketing channel takes to judge for Houston and The Woodlands businesses, from Google Ads to SEO",
                "caption": "Day 90 is a fair test for ads. For SEO it’s a progress check.",
            },
            "judge": {
                "type": "compare",
                "title": "Judging an agency at day 30 vs day 90",
                "left": {"title": "Judging at day 30", "items": ["Only two to three weeks of ads", "Tracking still settling", "Learning phase noise", "One weather week skews it", "No booked-job data yet"]},
                "right": {"title": "Judging at day 90", "items": ["Eight to ten weeks of ads", "Clean, tested tracking", "Cost per lead has settled", "Compared to same weeks last year", "Leads matched to booked jobs"]},
                "alt": "Comparison of judging a marketing agency at day 30 and day 90 for Houston and The Woodlands businesses",
                "caption": "Day 30 is for checking the process. Day 90 is for checking results.",
            },
        },
    },

    # ------------------------------------------------------------------ post 2: marketing brief template
    {
        "slug": "how-to-write-a-marketing-brief",
        "title": "How to Write a Marketing Brief (Free Template for Hiring an Agency)",
        "seo_title": "How to Write a Marketing Brief (Free Agency Template)",
        "desc": "A fill-in marketing brief template for hiring an agency, a filled sample for a hypothetical The Woodlands business, and how to compare the proposals you get.",
        "category": "Strategy",
        "icons": ["Google Ads", "Meta", "Google Business Profile"],
        "art": "b1",
        "hero": "layout",
        "hero_alt": "Illustration of a page layout for a marketing brief template used to hire an agency in Houston and The Woodlands",
        "related": ["choose-digital-marketing-agency-the-woodlands-houston", "questions-before-hiring-marketing-agency", "marketing-agency-pricing-models-retainer-vs-percentage"],
        "sections": [
            (None, f"""<p>Say you email five Houston agencies a single line: “What would you charge to do our marketing?” You’ll get five answers that can’t be compared. One quotes SEO, one quotes Facebook ads, one wants a $15,000 website first. Every one of them guessed, and you can’t tell which guess was good.</p>
<p><b>The short answer:</b> a marketing brief is a one- to two-page document you send every agency so they’re all quoting the same job. It covers your business, the goal in numbers, customers, service area, budget, current marketing, account ownership, timeline and how you’ll choose. Fill in the template below, send it to three or four agencies, and score the replies the same way.</p>
<p>Big companies call this an RFP and attach 30 pages. You don’t need that. The ANA and 4A’s put the principle simply: “Every phase of a review requires a brief for the agency,” per {SRC['ana']}. A local business needs the short version of the same idea.</p>"""),

            ("Why write a brief at all?", f"""<p>Three reasons, and they’re all selfish.</p>
<p>It forces decisions you’d otherwise make in the sales call, under pressure. How much you’ll spend. What counts as success. Which services you actually want. Writing them down first means the agency is answering your question instead of steering you toward theirs.</p>
<p>It makes the proposals comparable. When everyone quotes the same goal, budget and scope, the differences you see are real differences in thinking and price.</p>
<p>And it’s a test. How an agency responds to a clear brief tells you a lot: whether they read it, whether they pushed back on anything, and whether they asked a question you hadn’t thought of. Our guide to {L('/blog/choose-digital-marketing-agency-the-woodlands-houston/', 'choosing a digital marketing agency in The Woodlands and Houston')} covers the whole search; this post is the document that starts it.</p>
<!--fig:vague-->"""),

            ("The marketing brief template (copy and fill in)", f"""<p>Copy the ten sections below into a document. Answer each in a few sentences. Where you don’t know, say so; “we don’t know our cost per lead” is useful information. Brackets are for your answers.</p>
<!--fig:sections-->
<div class="tbl bp-tbl"><table>
<thead><tr><th>Section</th><th>What to write</th><th>Your answer</th></tr></thead>
<tbody>
<tr><td>1. The business</td><td>What you sell, how long you’ve been open, team size, your most profitable service</td><td>[your answer]</td></tr>
<tr><td>2. The goal</td><td>One number for 12 months out, plus the job type you want more of</td><td>[your answer]</td></tr>
<tr><td>3. Customers</td><td>Who buys, why they pick you, who you don’t want</td><td>[your answer]</td></tr>
<tr><td>4. Service area</td><td>Towns and ZIPs you serve, and where you won’t go</td><td>[your answer]</td></tr>
<tr><td>5. Numbers you know</td><td>Average job value, close rate, current leads per month, where they come from</td><td>[your answer]</td></tr>
<tr><td>6. What’s running now</td><td>Ads, SEO, social, website, directories, agencies past and present</td><td>[your answer]</td></tr>
<tr><td>7. Accounts and ownership</td><td>Who holds each login: Google Ads, Business Profile, Analytics, Meta, domain, website</td><td>[your answer]</td></tr>
<tr><td>8. Budget</td><td>Monthly agency fee range and ad spend range, stated separately</td><td>[your price]</td></tr>
<tr><td>9. Timeline and constraints</td><td>Start date, busy seasons, licensing or ad rules, brand rules</td><td>[your answer]</td></tr>
<tr><td>10. What you want back</td><td>Proposal format, deadline, who decides, how you’ll choose</td><td>[your answer]</td></tr>
</tbody></table></div>
<p>Two sections people skip that matter most: the budget and the ownership. Skip the budget and you get proposals sized for someone else. Skip ownership and you learn in month eight that the agency built your ad account under its own login. If you aren’t sure who owns what, check before you send; our post on {L('/blog/who-owns-google-ads-account-switch-agencies/', 'who owns your Google Ads account')} shows where to look for each asset.</p>"""),

            ("A filled-in sample: a hypothetical The Woodlands garage door company", f"""<p>To show what “good enough” looks like, here’s the template filled in for a company we made up. Every name and number in this section is hypothetical. The point is the level of detail, not the figures.</p>
<p><b>1. The business.</b> Cedar Ridge Garage Doors (hypothetical) is a family-owned repair and installation company based in The Woodlands, open nine years, with four technicians and three trucks. Repairs are 70% of jobs. New door installs are 30% of jobs but most of the profit.</p>
<p><b>2. The goal.</b> Grow from about 90 to 130 booked repair jobs a month, and from 8 to 14 installs a month, within 12 months. Installs matter more than repair volume.</p>
<p><b>3. Customers.</b> Homeowners, mostly 35 to 65, in owner-occupied single-family homes. They pick us for same-day repair and because the person who answers the phone knows the product. We don’t want commercial roll-up doors or property-management work orders at our current size.</p>
<p><b>4. Service area.</b> The Woodlands, Spring, Conroe, Magnolia, Tomball and Kingwood. We don’t go inside the Loop or south of Beltway 8. Afternoon jobs on the far side of I-45 cost us a full hour of drive time, so Kingwood is a lower priority.</p>
<!--fig:area-->
<p><b>5. Numbers we know.</b> Average repair ticket [your price]. Average install [your price]. We book about 60% of the calls that reach a person. Roughly 40% of new jobs come from our Google Business Profile, 25% from referrals, 20% from a lead marketplace and the rest from repeat customers. We don’t track which ads produce calls.</p>
<p><b>6. What’s running now.</b> Google Ads managed by the owner’s nephew, about $2,000 a month. No SEO work since the website was built in 2021. A Facebook page posted to twice a month. A paid listing on a lead marketplace we’d like to drop.</p>
<p><b>7. Accounts and ownership.</b> The owner holds Admin on Google Ads and is primary owner on the Business Profile. The website is on WordPress; the web designer holds the hosting login and we aren’t sure who the domain registrant is. We’ll check on ICANN Lookup before kickoff.</p>
<p>(Why section 7 earns its place: Admin is the only Google Ads access level that can add users and accept manager-account links, per {SRC['gads_access']}, and a Business Profile has exactly one primary owner, per {SRC['gbp']}. You want both to be you before an agency starts. Checking the domain on {SRC['icann']} takes a minute.)</p>
<p><b>8. Budget.</b> Agency fee: $1,500 to $3,000 a month. Ad spend: $3,000 to $5,000 a month to start. A website rebuild is possible next year but not in this scope.</p>
<p><b>9. Timeline and constraints.</b> Want to start by Feb. 1. Busiest months are the summer heat and any freeze week, when spring and opener calls spike. We’re licensed and insured; ads must not promise prices we can’t honor.</p>
<p><b>10. What we want back.</b> A proposal of five pages or fewer by Jan. 15, including a 90-day plan, who works on the account, all fees listed separately from ad spend, the contract term and how we’d measure success. The owner and the office manager decide together by Jan. 25.</p>
<!--fig:sample-->
<p>Notice what the sample doesn’t include: a list of “services we need.” That’s on purpose. Tell the agency the goal and let them propose the mix. If three agencies each say “Google Ads first, Business Profile second, SEO later,” that’s a signal. If one says “rebuild the website before anything,” ask them to show why with your numbers.</p>
<p>Context helps too. The Woodlands CDP had 114,436 residents in the 2020 Census and a median household income of $140,701 (2020-2024), per {SRC['census']}. A line like that in your brief tells an agency from outside Houston who it’s actually advertising to.</p>"""),

            ("How many agencies should you send it to?", f"""<p>Three or four. Fewer and you don’t have a comparison. More and you’ll spend your January on sales calls, and the good agencies will notice they’re one of nine and put in less effort.</p>
<!--fig:shortlist-->
<p>Before you send, check each agency for a few minutes: real case studies, real reviews, a named person you’d work with. Then send the same brief to all of them on the same day with the same deadline. Offer a 30-minute call to each for questions. Give every agency the answers you gave the others, so nobody has an inside track.</p>
<p>Don’t ask for free creative or a full campaign build as part of the proposal. A short 90-day plan is fair. Ad copy, keyword lists and mockups are work, and agencies that hand them out free are usually recycling them.</p>
<!--fig:steps-->"""),

            ("How to compare marketing agency proposals", f"""<p>Score each proposal on the same seven lines before you look at price. Then look at price. Doing it in that order keeps the cheapest one from winning just because the number was smaller.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>What to score</th><th>Weight</th><th>A strong proposal</th><th>A weak one</th></tr></thead>
<tbody>
<tr><td>Understood the business</td><td>20</td><td>Uses your numbers and towns; pushes back on something</td><td>Could be about any company</td></tr>
<tr><td>Who does the work</td><td>15</td><td>Names the person and their experience</td><td>“Our team of experts”</td></tr>
<tr><td>First 90 days</td><td>15</td><td>Week-by-week, with tracking fixed first</td><td>“Launch and optimize”</td></tr>
<tr><td>Measurement</td><td>15</td><td>Leads, booked jobs and cost per job</td><td>Impressions, reach, “engagement”</td></tr>
<tr><td>Ownership and contract</td><td>15</td><td>Accounts in your name, short term, clear exit</td><td>12-month lock-in, vague on access</td></tr>
<tr><td>Cost clarity</td><td>10</td><td>Fee, setup, tools and ad spend listed apart</td><td>One bundled number</td></tr>
<tr><td>Proof</td><td>10</td><td>References you can call, similar local work</td><td>Logos with no context</td></tr>
</tbody></table></div>
<p>Score each line 1 to 5, multiply by the weight, and add them up. The weights are ours; change them if, say, you care more about proof than cost clarity. What matters is that every proposal gets the same test.</p>
<p>The first row is the one we’d weigh most. A proposal that quotes your goal back to you, mentions Magnolia or Tomball by name and questions one of your assumptions was written by someone who read the brief. For the questions to ask on the follow-up call, use our list of {L('/blog/questions-before-hiring-marketing-agency/', 'questions to ask before hiring a marketing agency')}. Google offers its own list for SEO hires, including “What kind of results do you expect to see, and in what timeframe?” on {SRC['needseo']}.</p>"""),

            ("Comparing price without getting fooled", f"""<p>Agency pricing comes in different shapes: flat retainers, a percentage of ad spend, hourly, or a mix. Put every proposal into the same shape before you compare. Our post on {L('/blog/marketing-agency-pricing-models-retainer-vs-percentage/', 'retainer vs percentage-of-spend pricing')} explains each model.</p>
<!--fig:yearone-->
<p>The simplest way: total the first 12 months of everything that isn’t ad spend. Monthly fee times twelve, plus setup, plus tools, plus any percentage of your planned spend. In the illustrative chart, the cheapest monthly fee isn’t the cheapest year once the setup fee and the percentage are added.</p>
<p>A Texas detail that catches people: sales tax. The Comptroller lists web hosting and website creation and maintenance as data processing services, with 20% of the charge exempt, per {SRC['txtax']}. Advertising management is treated differently. If one proposal includes website work, ask whether the price includes tax so you’re comparing like with like.</p>
<p>Then read the contract terms before deciding. A low fee with a 12-month lock-in and fuzzy account ownership can be the most expensive option of all. Our guide to {L('/blog/marketing-agency-contract-red-flags/', 'marketing agency contract red flags')} covers the clauses to check. If you’re still working out how much to spend in total, start with {L('/blog/set-a-marketing-budget-small-business/', 'how to set a marketing budget')}.</p>"""),

            ("Five gaps that make a brief hard to answer", f"""<p>Each of these leaves an agency guessing, and guesses are what the brief was supposed to replace.</p>
<ul>
<li><b>No budget.</b> “We’re flexible” gets you proposals sized to the agency’s minimum, not your business. Give a range.</li>
<li><b>Goals in words, not numbers.</b> “More leads” and “brand awareness” can’t be measured. “From 8 to 14 installs a month” can.</li>
<li><b>A shopping list instead of a goal.</b> Asking for “SEO, Facebook and a blog” tells the agency what to sell you, not what you need.</li>
<li><b>Hiding the bad news.</b> Your last agency left on bad terms, your reviews dipped, your website is slow. Say it. Agencies will find it in the first week anyway.</li>
<li><b>No decision process.</b> If nobody knows who decides or by when, proposals sit for a month and the good agencies move on.</li>
</ul>
<p>If you’re not sure who your best customer is, spend an hour on {L('/blog/how-to-find-your-target-audience/', 'finding your target audience')} before filling in section 3. It sharpens everything else in the brief.</p>"""),

            ("After you pick an agency", f"""<p>Keep the brief. It becomes the yardstick for the relationship. At the day-90 review, put it next to the report and ask whether the goal in section 2 is closer. Our post on {L('/blog/what-to-expect-first-90-days-marketing-agency/', 'what to expect in the first 90 days with a marketing agency')} covers what should happen week by week after you sign.</p>
<p>And send a short note to the agencies you didn’t pick. It costs you two minutes, and Houston and The Woodlands are smaller business communities than they look.</p>
<p>If you want to send us your brief, finished or half-done, <a href="/contact/">get in touch</a>. A senior strategist will read it and come back with a custom plan for your goal, service area and budget, built around what you wrote rather than a package. You can also see what our {L('/services/search-marketing/', 'search marketing')} and {L('/services/paid-social-advertising/', 'paid social')} teams do first.</p>"""),
        ],
        "faq": [
            ("What is the difference between a marketing brief and an RFP?",
             "A marketing brief explains your business, goal, customers, budget and current marketing so an agency can propose a plan. An RFP, or request for proposal, is a more formal version that adds required proposal formats, deadlines, evaluation criteria and sometimes legal terms. Most small and mid-sized local businesses only need a brief with a short section on what they want back and how they’ll decide."),
            ("Should I tell marketing agencies my budget?",
             "Yes. Give a range for the agency fee and a separate range for ad spend. Without a budget, agencies either guess low and propose too little to work or guess high and propose things you can’t afford, and you can’t compare the results. Sharing a range doesn’t mean every agency will quote the top of it; good ones will tell you if less would do."),
            ("How long should a marketing brief be?",
             "One to two pages is plenty for a local business hiring an agency for ads, SEO or social media. The ten sections in our template each need a few sentences. Longer briefs often bury the goal and the budget, which are the two things agencies need most. Attach supporting files such as past reports or brand guidelines separately rather than pasting them in."),
            ("How long does it take to hire a marketing agency?",
             "For a local business, about four to six weeks from sending a brief to signing is typical. Allow a week for agencies to ask questions, two to three weeks for proposals, and a week or two for follow-up calls, reference checks and contract review. Rushing it into a few days usually means skipping references and the contract read, which is where most regrets start."),
            ("Do I have to pay an agency to write a proposal?",
             "Usually not for a standard proposal with a strategy outline, pricing and a 90-day plan. That’s part of how agencies win business. If you ask for finished ad copy, a full keyword build, design mockups or a detailed audit, expect some agencies to decline or to ask for a paid discovery project. Asking for less up front tends to get better proposals."),
        ],
        "figures": {
            "vague": {
                "type": "compare",
                "title": "A one-line ask vs a real brief",
                "left": {"title": "“What would you charge?”", "items": ["Five quotes for five different jobs", "Agencies guess your budget", "Services chosen by the seller", "No way to score answers", "Sales calls do the deciding"]},
                "right": {"title": "A two-page brief", "items": ["Everyone quotes the same goal", "Budget range stated up front", "Agencies propose the mix", "Same scorecard for all", "You decide on paper first"]},
                "alt": "Comparison of a one-line request and a written marketing brief when hiring an agency in Houston and The Woodlands",
                "caption": "The brief is less about informing agencies than about making their answers comparable.",
            },
            "sections": {
                "type": "checklist",
                "title": "The ten sections of a marketing brief",
                "sub": "A few sentences each; two pages total",
                "items": ["The business and its most profitable service", "One goal in numbers, 12 months out", "Who buys, and who you don’t want", "Service area: towns, ZIPs, no-go zones", "Numbers you know: job value, close rate, leads", "What’s running now, and past agencies", "Who owns each account and login", "Budget: agency fee and ad spend, separately", "Timeline, busy seasons and constraints", "What you want back, by when, who decides"],
                "alt": "Checklist of the ten sections in a marketing brief template for hiring an agency in Houston and The Woodlands",
                "caption": "Sections 7 and 8 are the ones owners skip and regret.",
            },
            "area": {
                "type": "map",
                "title": "The sample brief’s service area",
                "sub": "Hypothetical garage door company based in The Woodlands",
                "highlight": ["The Woodlands", "Spring", "Conroe", "Magnolia", "Tomball", "Kingwood"],
                "note": "Hypothetical example",
                "alt": "Map of a hypothetical service area for a marketing brief covering The Woodlands, Spring, Conroe, Magnolia, Tomball and Kingwood near Houston",
                "caption": "Naming towns, plus the places you won’t drive, saves an agency from targeting all of Harris County.",
            },
            "sample": {
                "type": "stats",
                "title": "The sample brief in four numbers",
                "stats": [["90→130", "Booked repairs a month, 12-month goal"], ["8→14", "Installs a month, the real priority"], ["$3K-$5K", "Starting monthly ad spend"], ["60%", "Calls that become booked jobs"]],
                "note": "Hypothetical example",
                "alt": "Key numbers from a sample marketing brief for a hypothetical The Woodlands garage door company hiring a Houston agency",
                "caption": "Four numbers an agency can actually plan around. Most briefs we see have none.",
            },
            "shortlist": {
                "type": "funnel",
                "title": "From long list to signed agency",
                "stages": [["Agencies researched", "8-10"], ["Brief sent", "3-4"], ["Proposals back", "3"], ["Follow-up calls", "2"], ["Signed", "1"]],
                "note": "Typical numbers for a local business search",
                "alt": "Funnel showing how a Houston and The Woodlands business narrows marketing agencies from research to a signed contract",
                "caption": "Most of the cutting happens before anyone sees your brief.",
            },
            "yearone": {
                "type": "bars",
                "title": "Year-one cost of three proposals",
                "sub": "Fees, setup, tools and % of spend; ad spend not included",
                "items": [["A: $2.5K/mo flat", 30000, "$30K"], ["B: $1.8K/mo + 15% + setup", 30300, "$30.3K"], ["C: $2.2K/mo + $500 setup", 26900, "$26.9K"]],
                "highlight": [2],
                "note": "Illustrative example: $4,000 a month in ad spend; B’s setup fee is $1,500",
                "alt": "Illustrative bar chart comparing year-one costs of three marketing agency proposals for a Houston and The Woodlands business",
                "caption": "The lowest monthly fee, Proposal B, ends up the most expensive year once the percentage is added.",
            },
            "steps": {
                "type": "steps",
                "title": "Running the search in six steps",
                "sub": "About four to six weeks for a local business",
                "steps": [["Fill in the brief", "Ten sections, two pages, budget included"], ["Shortlist", "Three or four agencies after a quick check"], ["Send and answer", "Same day, same deadline, 30-minute Q&A each"], ["Score", "Seven lines, same weights, before price"], ["Check", "Call two references, read the contract"], ["Decide", "Tell everyone, winner and the rest"]],
                "alt": "Six-step process for hiring a marketing agency with a brief for Houston and The Woodlands businesses",
                "caption": "The reference calls in step five catch more problems than any proposal.",
            },
        },
    },
]
