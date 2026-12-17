"""Batch 24 (module x_a): a diagnostic decision tree for Houston and The Woodlands owners whose business phone went
quiet, and a plain-English buyer's explainer of what a marketing agency actually does.

Research, phone post: Google Business Profile Help on performance metrics (the Calls metric counts taps on the call
button); GBP Help on Google updates (suggested edits, 4 days to accept or reject, may publish if public info supports
them, blue text in the editor); GBP Help on suspended or disabled profiles (appeals tool, one appeal, evidence, don't
make a new profile); GBP Help on local ranking (relevance, distance, prominence; more reviews and positive ratings can
help); Google Ads Help on declined payments (ads might stop; Billing summary; backup payment method), "Limited by
budget" (Campaigns > filter by Status), call assets (schedule numbers for when you can take calls; numbers are
verified; dynamic numbers need domain proof) and conversion tracking status (Misconfigured; Awaiting conversions = none
in 7 days); web.dev on Core Web Vitals thresholds (LCP 2.5 s, INP 200 ms, CLS 0.1, 75th percentile); Apple Support on
Screen Unknown Callers (Settings > Apps > Phone; Never, Ask Reason for Calling, Silence); BrightLocal Local Consumer
Review Survey 2026 (1,002 US adults; 97% read reviews; 31% require 4.5 stars, 68% require 4+; 74% care about the last
three months; 89% expect owners to respond); Texas Tribune, March 2026, on Census estimates (Houston metro +126,720 in
2025, Harris County +48,695, Montgomery and Fort Bend in the top 10); Texas Tribune on Hurricane Beryl (CenterPoint's
original 2.26 million outages). Time-to-impact figures and funnel numbers are labeled as our experience or
illustrative. Left out: carrier "Spam Likely" labeling (affects outbound calls, not inbound) and Google's retired GBP
call history feature, which we couldn't confirm the status of.

Research, agency post: BLS Occupational Outlook Handbook, May 2025 medians (marketing managers $166,790; graphic
designers $62,960; market research analysts $78,760); Google Ads Help on access levels (Email-only, Billing,
Read-only, Standard, Admin) and manager accounts (anyone with admin access can unlink at any time); GBP Help on owners
and managers (primary owner; managers can't add or remove users; More > Business Profile settings > People and
access); GA4 Help on roles (Administrator, Editor, Marketer, Analyst, Viewer); Google Partners requirements (70%
optimization score, $10,000 spend over 90 days, 50% of account strategists certified); Meta Business Help title page
on giving a partner access to business assets. Pricing ranges are labeled as our experience and match the existing
pricing posts. Houston-specific salary tables from BLS OEWS weren't reachable as HTML, so national medians are used
and labeled as national.
"""

A = lambda url, name: f'<a href="{url}" target="_blank" rel="noopener">{name}</a>'  # noqa: E731

SRC = {
    # phone post
    "gbpperf": A("https://support.google.com/business/answer/9918094?hl=en", "Google’s Business Profile help on performance"),
    "gbpupd": A("https://support.google.com/business/answer/3480441?hl=en", "Google’s help page on Google updates"),
    "gbpsusp": A("https://support.google.com/business/answer/4569145?hl=en", "Google’s suspended-profile help page"),
    "rank": A("https://support.google.com/business/answer/7091?hl=en", "Google’s local ranking help page"),
    "adspay": A("https://support.google.com/google-ads/answer/1723046?hl=en", "Google Ads help on declined payments"),
    "budget": A("https://support.google.com/google-ads/answer/6385220?hl=en", "Google Ads help on “Limited by budget”"),
    "callasset": A("https://support.google.com/google-ads/answer/2453991?hl=en", "Google’s call assets help page"),
    "convstatus": A("https://support.google.com/google-ads/answer/1722021", "Google’s conversion status help page"),
    "cwv": A("https://web.dev/articles/defining-core-web-vitals-thresholds", "web.dev"),
    "apple": A("https://support.apple.com/111106", "Apple Support"),
    "bl": A("https://www.brightlocal.com/research/local-consumer-review-survey/", "BrightLocal’s 2026 Local Consumer Review Survey"),
    "growth": A("https://www.texastribune.org/2026/03/26/texas-population-census-migration-waller-county/", "the Texas Tribune"),
    "beryl": A("https://www.texastribune.org/2024/07/08/hurricane-beryl-texas-damage-updates-rain/", "the Texas Tribune"),
    # agency post
    "blsmgr": A("https://www.bls.gov/ooh/management/advertising-promotions-and-marketing-managers.htm", "the Bureau of Labor Statistics"),
    "blsgd": A("https://www.bls.gov/ooh/arts-and-design/graphic-designers.htm", "BLS"),
    "blsmra": A("https://www.bls.gov/ooh/business-and-financial/market-research-analysts.htm", "BLS"),
    "adsaccess": A("https://support.google.com/google-ads/answer/9978556?hl=en", "Google Ads help on access levels"),
    "mcc": A("https://support.google.com/google-ads/answer/6139186?hl=en", "Google’s manager account help page"),
    "gbpusers": A("https://support.google.com/business/answer/3403100?hl=en", "Google’s owners and managers help page"),
    "ga4": A("https://support.google.com/analytics/answer/9305587?hl=en", "Google Analytics help on roles"),
    "partners": A("https://support.google.com/google-ads/answer/9702452?hl=en", "Google’s Partners requirements"),
    "metapartner": A("https://www.facebook.com/business/help/1717412048538897", "Meta’s help page on partner access"),
}

L = lambda href, text: f'<a href="{href}">{text}</a>'  # noqa: E731

POSTS = [
    # ------------------------------------------------------------------ post 1: phone not ringing
    {
        "slug": "why-is-my-business-phone-not-ringing",
        "title": "Why Is My Business Phone Not Ringing? 12 Causes and How to Check Each",
        "seo_title": "Why Is My Business Phone Not Ringing? 12 Causes",
        "desc": "Calls dropped and you don’t know why? A decision tree for Houston and The Woodlands owners: 12 causes, how to check each one in minutes, and the fix.",
        "category": "Strategy",
        "icons": ["Google Business Profile", "Google Ads", "Google Analytics"],
        "art": "b3",
        "hero": "phone",
        "hero_alt": "Illustration of a phone for diagnosing why a Houston or The Woodlands business phone stopped ringing",
        "related": ["call-tracking-which-ads-make-phone-ring", "google-ads-not-converting-clicks-no-calls", "google-business-profile-suspended-reinstatement"],
        "sections": [
            (None, f"""<p>Say it’s the second Tuesday in March. Your plumbing company in Spring averaged around 30 calls a week all winter, and this week the count is nine. Nobody changed anything. Or nobody thinks they did.</p>
<p><b>The short answer:</b> when a business phone stops ringing, the cause is almost always one of three things. Something got switched off (ads paused, a listing suspended, a number changed, the site went down). Something slowly slipped (rankings, reviews, a new competitor, the season). Or calls are still arriving and nobody is hearing them. Check in that order.</p>
<p>That order matters because the first group is fast to find and fast to fix, and the third group is embarrassing but common. Most owners in Houston and The Woodlands start with the second group, because “our rankings dropped” feels like the obvious story. It usually takes a week to prove or disprove, while a declined card can be found in two minutes.</p>
<p>This page is built as a decision tree. Start at the top, answer each question honestly, and you’ll land on one of 12 causes with a specific check and fix for each. There’s a symptom, check and fix table near the end if you’d rather skip straight to it.</p>"""),

            ("Why is my business phone not ringing? Start with the tree", f"""<p>Work through these questions in order. Each one takes a few minutes, and each one rules out a whole branch of causes.</p>
<!--fig:tree-->
<p>Two rules before you start. First, write down the date the drop started, as exactly as you can. Most of the causes below leave a date stamp somewhere: a billing email, a Business Profile notice, a website deploy, a cold front. Matching dates is how you go from guessing to knowing. Second, don’t change three things at once while you diagnose. If you raise the ad budget, rewrite the Business Profile and ask for reviews in the same afternoon, you’ll never know which one worked.</p>"""),

            ("Is the phone actually quiet, or is the report wrong?", f"""<p>This is the first branch, and it’s the one people skip. A drop in reported calls and a drop in actual calls are different problems with different fixes.</p>
<p><b>Cause 1: calls ring somewhere nobody hears them.</b> Call forwarding that pointed at an employee who left. A voicemail box that filled up in December. A VoIP system whose after-hours rule got changed during a phone provider switch, so calls after 4 p.m. now go to a recording. A new receptionist who lets the second line ring out. None of this shows up in a marketing dashboard, which is exactly why it goes unnoticed for weeks.</p>
<p><b>Cause 2: your own phone is screening strangers.</b> This one is newer, and it catches owners who answer calls on their personal iPhone. Under Settings &gt; Apps &gt; Phone, Apple’s Screen Unknown Callers setting has three options: Never, Ask Reason for Calling, and Silence, which sends calls from numbers not in your contacts straight to voicemail, per {SRC['apple']}. Every new customer is, by definition, an unknown caller. If that setting changed after an update or a well-meaning family member fixed your spam problem, your marketing is working and your phone is hanging up on it. Some callers will explain themselves to a screening prompt. Plenty of people calling a plumber at 7 a.m. won’t.</p>
<!--fig:phonetest-->
<p><b>Cause 3: the tracking broke, and the calls never stopped.</b> If your carrier’s call log shows normal volume but your call tracking or Google Ads shows a cliff, the phone is fine and the reporting isn’t. Common culprits: a website redesign that removed the tracking script, a call tracking number that was released when a bill wasn’t paid, or a conversion action in Google Ads that stopped recording. Google Ads flags a conversion action as Misconfigured when recording has stopped because of a setup error or broken tag, and as Awaiting conversions when none were recorded in the last seven days, per {SRC['convstatus']}. Check it under Goals &gt; Conversions &gt; Summary.</p>
<p>A broken report isn’t harmless, by the way. If Google’s automated bidding thinks your ads stopped producing calls, it adjusts to chase whatever it can still measure, which can turn a reporting bug into a real drop a few weeks later. Our guides to {L('/blog/call-tracking-which-ads-make-phone-ring/', 'call tracking')} and {L('/blog/track-form-submissions-phone-calls-ga4-google-ads/', 'tracking calls and forms in GA4 and Google Ads')} cover the setup in detail.</p>"""),

            ("Did calls drop overnight or slide over weeks?", f"""<p>If the calls really did stop, the shape of the drop tells you where to look. Pull your carrier’s call log or your tracking report for the last 90 days and look at it by week.</p>
<!--fig:shape-->
<p>A cliff points to something that switched off on a specific day. A slope points to something that eroded: rankings, reviews, competition or demand. It’s rare for a slow cause to produce a cliff, and almost as rare for a switch-off to produce a gentle slope. The one exception is a slow cause that crosses a threshold, like a star rating that slips from 4.5 to 4.4 and falls below what a lot of shoppers will consider.</p>
<!--fig:speed-->"""),

            ("The overnight drops: something got switched off", f"""<p><b>Cause 4: the wrong number is showing.</b> Search your business on Google and Apple Maps from a phone that isn’t logged into your accounts, and tap call. Is it your number? Google can change your profile based on outside sources such as user reports and licensed data, and in the profile editor, text in blue shows information Google changed, per {SRC['gbpupd']}. When someone suggests an edit that needs your review, you get four days to accept or reject it, and if you don’t respond, Google may publish it if other public information supports it. A suggested edit that swaps your main line for an old tracking number, or a competitor’s, can go live while you’re busy running jobs. If you see calls from people who were trying to reach someone else, our post on {L('/blog/google-business-listing-scam-calls/', 'Google listing scam calls')} is worth a read too.</p>
<p><b>Cause 5: your Business Profile was suspended or disabled.</b> If your profile vanished from Maps or shows a notice in the dashboard, use Google’s appeals tool, signed in to the account that owns the profile. The tool shows the decision, the date and the policy involved. Appeals can only be submitted once, so attach evidence that matches the profile’s name and address (registration, license, utility bill), and don’t create a new profile for the same business, per {SRC['gbpsusp']}. Our {L('/blog/google-business-profile-suspended-reinstatement/', 'reinstatement guide')} walks through what evidence works. Moving offices is a common trigger, and we wrote separately about {L('/blog/change-business-address-google-without-suspension/', 'changing your address without getting suspended')}.</p>
<p><b>Cause 6: listing details changed.</b> No suspension, but the profile now says “Closed” on Saturdays, or special holiday hours from Thanksgiving are still marking you closed, or your primary category got swapped from “Air conditioning contractor” to something broader. Google’s own description of local ranking puts relevance first, meaning how well the profile matches what someone searched, per {SRC['rank']}. Change the category and you change which searches you show up for. In the Business Profile performance view, the Calls metric counts taps on the call button on your profile, per {SRC['gbpperf']}, so a drop there with steady website calls points squarely at the listing.</p>
<p><b>Cause 7: the ads stopped.</b> When a card is declined, your Google Ads might stop running until payment goes through. The Billing summary page lists each declined payment with the date and reason, per {SRC['adspay']}. Add a backup payment method so this can’t happen twice. A suspended ad account or a disabled Meta ad account produces the same cliff; we cover both in {L('/blog/google-ads-account-suspended-fix/', 'fixing a suspended Google Ads account')} and {L('/blog/meta-ad-account-disabled-restricted-fix/', 'fixing a disabled Meta ad account')}.</p>
<p><b>Cause 8: the ads are running, but throttled.</b> Three versions of this. A campaign marked Limited by budget, which you’ll find on the Campaigns page by filtering on Status, per {SRC['budget']}. Ads or assets that were disapproved and quietly stopped showing. Or a call asset schedule that’s narrower than your actual hours: Google lets you show your number only when you can take calls, per {SRC['callasset']}, which is smart until someone sets it to 9 to 5 and your techs start taking calls at 7. The same page notes Google verifies that phone numbers represent the business, so a new tracking number can sit unapproved. If the ads are getting clicks but no calls, that’s a different problem, and our {L('/blog/google-ads-not-converting-clicks-no-calls/', '12-point audit for clicks with no calls')} is the place to go.</p>
<p><b>Cause 9: the website is down, slow or broken.</b> Load your site on a phone over cellular data, then tap the phone number. Does it dial? A redesign that changed a <code>tel:</code> link to plain text, a plugin update that broke the header, or an expired domain can each end calls on the day it happens. Speed counts too. Google’s web.dev team defines a good mobile experience as Largest Contentful Paint within 2.5 seconds, Interaction to Next Paint within 200 milliseconds and layout shift of 0.1 or less, measured at the 75th percentile of visits, per {SRC['cwv']}. Our post on {L('/blog/how-fast-should-your-website-load/', 'how fast your website should load')} explains how to test it. If the drop began right after a relaunch, read {L('/blog/website-redesign-without-losing-seo-rankings/', 'redesigning without losing rankings')} before you touch anything else.</p>"""),

            ("Why are my calls slowly drying up?", f"""<p>If nothing switched off, the cause is usually in this group. These take longer to diagnose, and the fixes take longer to work.</p>
<p><b>Cause 10: your reviews changed.</b> Count your reviews and check your rating against where they were three months ago, then read the newest five. Shoppers are pickier than they were. {SRC['bl']} of 1,002 U.S. adults found 31% will only use a business rated 4.5 stars or higher, up from 17% a year earlier, and 74% care about reviews from the last three months. A run of two or three bad reviews, or simply no new ones since summer, can cost you calls without any visible event. If reviews actually vanished, our post on {L('/blog/why-are-my-google-reviews-disappearing/', 'why Google reviews disappear')} explains the usual causes.</p>
<!--fig:reviews-->
<p><b>Cause 11: a competitor moved in, or moved up.</b> Search your three most valuable terms from a few places in your service area and write down who shows up in the map pack. Do it from your shop and from a customer’s neighborhood 10 miles away; if you’re based in The Woodlands, try Spring or Magnolia. Google ranks local results on relevance, distance and prominence, and prominence draws on things like how many sites link to you and how many reviews you have, per {SRC['rank']}. A new competitor with 200 reviews two exits up I-45 changes the map for everyone near them.</p>
<p>Greater Houston makes this more likely than most places. The Houston metro added 126,720 people in 2025, the most of any U.S. metro, and Montgomery and Fort Bend counties both ranked in the top 10 U.S. counties for growth, per {SRC['growth']}. New rooftops in Magnolia, Conroe, Cypress and Fulshear bring new customers, and they bring new businesses chasing them. Our guides to {L('/blog/rank-in-google-map-pack-houston/', 'ranking in the Google map pack')} and {L('/blog/houston-growth-corridors-new-customers-2027/', 'Houston’s growth corridors')} go deeper.</p>
<!--fig:map-->
<p><b>Cause 12: it’s the season, or the weather.</b> Before you blame anything above, compare this month to the same month last year, not to last month. HVAC calls in Katy fall off after the first real cold front. Pool service in The Woodlands slows in November. Roofers get flooded after hail and starve in a dry spell. And a hard freeze or a hurricane rewrites the calendar entirely: after Hurricane Beryl, CenterPoint faced an original 2.26 million outages, per {SRC['beryl']}, and plenty of businesses that week had customers who couldn’t call anyone at all. Our {L('/blog/seasonal-marketing-greater-houston/', 'guide to Houston’s marketing seasons')} lays out the normal rhythm by industry, so you can tell a dip from a problem.</p>"""),

            ("Symptom, check, fix: all 12 causes on one page", f"""<p>If you already have a hunch, start with its row. If you don’t, go top to bottom; the rows are in the order we’d check them.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>#</th><th>Symptom</th><th>Check</th><th>Fix</th></tr></thead>
<tbody>
<tr><td>1</td><td>Carrier log shows calls, staff say it’s quiet</td><td>Call your own number from an unknown cell, during and after hours</td><td>Fix forwarding, voicemail and after-hours rules; assign who answers</td></tr>
<tr><td>2</td><td>Lots of short calls or voicemails with no message</td><td>Settings &gt; Apps &gt; Phone &gt; Screen Unknown Callers on every phone that answers</td><td>Set it to Never on business lines</td></tr>
<tr><td>3</td><td>Dashboard shows zero; carrier log looks normal</td><td>Google Ads: Goals &gt; Conversions &gt; Summary; test call through each tracking number</td><td>Reinstall tags, restore numbers, re-test before trusting bids</td></tr>
<tr><td>4</td><td>Callers asking for another business</td><td>Tap call on your Google and Apple listings from a logged-out phone</td><td>Correct the number; reject the Google update; check directories</td></tr>
<tr><td>5</td><td>Profile missing from Maps</td><td>Business Profile dashboard notice; appeals tool</td><td>One well-documented appeal; never create a duplicate</td></tr>
<tr><td>6</td><td>Profile calls down, website calls steady</td><td>Hours, special hours, primary category, phone number in the profile editor</td><td>Fix details; remove stale holiday hours</td></tr>
<tr><td>7</td><td>Ad calls went to zero on one day</td><td>Billing summary; account status banners in Google Ads and Meta</td><td>Pay, add a backup card, appeal any suspension</td></tr>
<tr><td>8</td><td>Ad calls down, spend down</td><td>Campaign status filter; disapproved ads; call asset schedule</td><td>Raise budget or narrow targeting; fix ads; match schedule to real hours</td></tr>
<tr><td>9</td><td>All channels down from one date</td><td>Load site on cellular; tap the number; check the last site update</td><td>Restore the <code>tel:</code> link, roll back the update, renew the domain</td></tr>
<tr><td>10</td><td>Gradual decline, worse after a bad review</td><td>Rating and review count now vs 90 days ago</td><td>Steady review requests; reply to every review</td></tr>
<tr><td>11</td><td>Gradual decline in one part of town</td><td>Map pack for your top terms from several ZIP codes</td><td>Local SEO work, service-area pages, more reviews, ads where you slipped</td></tr>
<tr><td>12</td><td>Same dip as last year</td><td>Year-over-year calls for the same weeks</td><td>Shift budget to peak weeks; plan offers for the slow ones</td></tr>
</tbody></table></div>"""),

            ("What if the phone rings but nothing books?", f"""<p>Sometimes the complaint is “the phone isn’t ringing” and the real problem is that it rings and nothing comes of it. Every call has to survive several steps between a search in Pearland and a booked job, and each step leaks.</p>
<!--fig:leak-->
<p>The last two steps are the ones owners control completely. A call that rings out at 6:15 p.m. is lost to whoever answers next, and a caller who gets a vague “we’ll call you back” often doesn’t wait. Our post on {L('/blog/speed-to-lead-response-time-follow-up-crm/', 'speed to lead and follow-up')} covers the answering side. If you can, record calls (with the proper disclosure) and listen to ten from last month. It’s the fastest way to tell a marketing problem from a phone-handling problem.</p>"""),

            ("Which check should you run first?", f"""<p>If you only have an hour this week, do it in this order. Call your own number from an unknown phone, during hours and after. Check Settings on every phone that answers business calls. Open the Google Ads Billing summary and the Campaigns page status filter. Tap call on your Google Business Profile from a logged-out phone. Load your website on cellular and tap the number. That’s five checks, and in accounts we’ve run, the cliff-shaped drops almost always turn up somewhere in them.</p>
<p>If all five pass, you’re in slow-slide territory. Pull 12 months of calls by week, compare year over year, look at your review count, and run the map pack checks from a few ZIP codes around Houston and The Woodlands. That gives you a real answer in a week instead of a guess in an afternoon.</p>
<p>And if the tree points at something bigger, like rankings that slipped across the north side or campaigns that need rebuilding, that’s where our {L('/services/search-marketing/', 'search marketing')} team spends its days. If you’d like a second set of eyes on why the phone went quiet, <a href="/contact/">get in touch</a>, tell us when the drop started and what you’ve already checked, and a senior strategist will come back with a plan built around what’s actually broken.</p>"""),
        ],
        "faq": [
            ("Why did my Google Business Profile calls suddenly drop?",
             "Check four things in order. Confirm the profile isn’t suspended or showing a notice. Open the editor and look for blue text, which marks details Google changed. Check that hours, special hours and the primary category are right. Then tap call from a logged-out phone to confirm the number. If all four are fine, compare your rating, review count and map position to three months ago."),
            ("Why are calls to my business going straight to voicemail on my iPhone?",
             "The most common reason is the Screen Unknown Callers setting under Settings, Apps, Phone. If it’s set to Silence, any number not saved in your contacts goes straight to voicemail, which means every new customer does. Set it to Never on any phone that answers business calls. Also check Focus modes, call forwarding and whether your voicemail box is full."),
            ("Can Google change my business phone number without asking me?",
             "Yes. Google can update a Business Profile using outside sources such as user suggestions and licensed data. For suggested edits that need your review, Google sends a notice and gives you four days to accept or reject. If you don’t respond, Google may publish the change when other public information supports it. Check your profile monthly and keep the number on your website consistent."),
            ("Why did my Google Ads calls stop overnight?",
             "An overnight stop usually means something switched off. Check the Billing summary for a declined payment, look for account suspension or policy banners, and filter campaigns by status for disapproved ads or budget limits. Then check the call asset schedule and whether a new tracking number is still waiting on verification. If clicks continue but calls don’t, the problem is more likely the landing page."),
            ("Is it normal for business calls to drop around the holidays?",
             "For many Houston service businesses, yes. Calls often soften from mid-December through New Year’s as people travel and put off non-urgent work, then recover in January. The way to tell a seasonal dip from a real problem is to compare the same weeks last year. If this year is far below last year’s holiday weeks, run the full checklist."),
        ],
        "figures": {
            "tree": {
                "type": "steps",
                "title": "The decision tree: calls dropped, now what?",
                "sub": "Answer in order. Each question rules out a branch.",
                "steps": [
                    ["1. Is the phone quiet or just the report?", "Compare your carrier’s call log with tracking. If the carrier shows calls, it’s tracking (cause 3)."],
                    ["2. Does a stranger’s call get through?", "Call from an unknown cell, in hours and after. If not, check forwarding and screening (causes 1-2)."],
                    ["3. Cliff or slope?", "Chart calls by week for 90 days. A cliff means something switched off. A slope means something eroded."],
                    ["4. Cliff: what changed that day?", "Number, profile status, listing details, ad billing, ad limits, website (causes 4-9)."],
                    ["5. Slope: what eroded?", "Reviews, map position, a new competitor, or the season (causes 10-12)."],
                    ["6. Fix one thing, then measure", "Change a single variable and give it two to four weeks before the next."],
                ],
                "alt": "Decision tree for diagnosing why a Houston or The Woodlands business phone stopped ringing, from tracking checks to seasonality",
                "caption": "Questions 1 and 2 take ten minutes and settle a surprising share of cases before anyone opens an ad account.",
            },
            "phonetest": {
                "type": "checklist",
                "title": "The 15-minute phone test",
                "sub": "Run it from a phone that isn’t saved in any of your contacts",
                "items": [
                    "Call the main number during business hours",
                    "Call it again after hours and on a Saturday",
                    "Tap call on your Google Business Profile",
                    "Tap call on Apple Maps and your website",
                    "Call each tracking number in your ads",
                    "Check Screen Unknown Callers on every answering phone",
                    "Confirm voicemail isn’t full and the greeting is current",
                    "Note who answered, how fast, and what they said",
                ],
                "alt": "Checklist for testing whether calls reach a Houston or The Woodlands business phone line",
                "caption": "If a stranger can’t get through, nothing in your marketing reports matters yet.",
            },
            "shape": {
                "type": "compare",
                "title": "Read the shape of the drop",
                "left": {"title": "Slow slide over weeks", "items": ["Reviews slowed or rating slipped", "A competitor opened nearby", "Map rankings eroded in some ZIPs", "Seasonal demand fell off", "Fix takes weeks to months"]},
                "right": {"title": "Cliff on one day", "items": ["Card declined or account suspended", "Profile suspended or details changed", "Wrong number published", "Website or tel: link broke", "Fix often takes an hour"]},
                "alt": "Comparison of a sudden call drop and a gradual decline for Houston and The Woodlands businesses, with likely causes for each",
                "caption": "Check the cliff causes first even if you suspect a slide. They’re cheaper to rule out.",
            },
            "speed": {
                "type": "bars",
                "title": "How fast each cause shows up in calls",
                "sub": "Typical days from the cause to a visible drop, in accounts we’ve run",
                "items": [
                    ["Card declined, ads stop", 1, "Same day"],
                    ["Website or tel: link breaks", 1, "Same day"],
                    ["Profile suspended", 1, "Same day"],
                    ["Wrong number published", 3, "1-3 days"],
                    ["Bad reviews pile up", 30, "Weeks"],
                    ["Competitor opens nearby", 75, "Months"],
                ],
                "highlight": [0, 1, 2],
                "note": "Illustrative example based on our experience, not a benchmark",
                "alt": "Bar chart of how quickly different causes reduce phone calls for Houston and The Woodlands businesses",
                "caption": "If you can name the day calls fell, you’re almost certainly looking at one of the top three bars.",
            },
            "reviews": {
                "type": "stats",
                "title": "What shoppers check before they call",
                "stats": [["31%", "only use businesses rated 4.5 stars or higher"], ["68%", "require at least four stars"], ["74%", "care about reviews from the last three months"], ["89%", "expect owners to respond to reviews"]],
                "note": "Source: BrightLocal Local Consumer Review Survey 2026, 1,002 U.S. adults",
                "alt": "Review statistics that affect phone calls for Houston and The Woodlands local businesses in 2026",
                "caption": "A quiet review profile reads as a quiet business, even when the rating is fine.",
            },
            "map": {
                "type": "map",
                "title": "Where new competition tends to show up",
                "sub": "Fast-growing suburbs bring customers, and the businesses chasing them",
                "highlight": ["Magnolia", "Conroe", "Cypress", "Katy", "Fulshear", "Tomball", "Spring"],
                "note": "Growth context: Texas Tribune on 2025 Census estimates",
                "alt": "Map of fast-growing Houston suburbs around The Woodlands, Conroe, Cypress and Katy where new competitors open",
                "caption": "Run your map pack checks from at least one ZIP code in each direction you serve.",
            },
            "leak": {
                "type": "funnel",
                "title": "Where a call can leak",
                "stages": [["Searched", "100"], ["Saw your listing or ad", "60"], ["Tapped call", "12"], ["Someone answered", "8"], ["Booked a job", "5"]],
                "note": "Illustrative example",
                "alt": "Funnel showing where phone calls leak between search and booking for Houston and The Woodlands service businesses",
                "caption": "The bottom two steps happen inside your building, and they’re the cheapest to fix.",
            },
        },
    },

    # ------------------------------------------------------------------ post 2: what does a marketing agency do
    {
        "slug": "what-does-a-marketing-agency-do",
        "title": "What Does a Marketing Agency Do? A Straight Answer for Business Owners",
        "seo_title": "What Does a Marketing Agency Do? A Straight Answer",
        "desc": "What a marketing agency does day to day: who’s on the team, deliverables by service, what you should own, pricing, and the red flags, for Houston owners.",
        "category": "Strategy",
        "icons": ["Google Ads", "Meta", "Google Analytics"],
        "art": "b6",
        "hero": "tools",
        "hero_alt": "Illustration of tools for what a marketing agency does for Houston and The Woodlands business owners",
        "related": ["choose-digital-marketing-agency-the-woodlands-houston", "marketing-agency-pricing-models-retainer-vs-percentage", "who-owns-google-ads-account-switch-agencies"],
        "sections": [
            (None, f"""<p>A marketing agency is a rented marketing department. You pay a monthly fee and get a strategist, specialists and designers who plan your campaigns, run your ads, write and design what customers see, manage your search presence, and report what your money produced. You keep the accounts, the customers and the final say.</p>
<p>That’s the whole definition. The rest of this page is what it looks like in practice, because “we handle your marketing” is the sentence every agency uses and almost nobody explains.</p>
<p>We’re an agency in The Woodlands, so read this with that in mind. We’ve tried to write the version we’d want a friend to read before signing with anyone, us included: what happens in a normal week, who does the work, what you should receive, what you should own, and how to tell a good agency from one that will quietly bill you for a year.</p>"""),

            ("What does a marketing agency do day to day?", f"""<p>Less glamorous work than the website suggests. Most of an agency’s week on a small-business account is watching numbers, adjusting campaigns, producing new creative, fixing small problems before they turn into big ones, and talking to you.</p>
<!--fig:month-->
<p>On a Google Ads account, “day to day” means reading the search terms report and adding negative keywords so you stop paying for “free,” “jobs” and the town in Louisiana that shares your street’s name. It means moving budget between campaigns, checking that calls are recording, and testing new ad copy. On Meta (Facebook and Instagram), it means rotating creative before people get tired of it, which can happen within weeks for a local audience in Sugar Land or Kingwood. For SEO, it’s fixing technical issues, publishing pages, building local citations and links, and keeping your Google Business Profile active.</p>
<p>There’s also unglamorous work you’ll never see unless it breaks: renewing tracking numbers, updating a tag after a website change, appealing a disapproved ad, answering a policy email from Google at 8 p.m. A decent agency handles that without a ticket from you.</p>
<p>In Houston, part of the job is also the calendar and the weather. When a hurricane heads for the Gulf, someone should be pausing promotional ads, switching on storm messaging and updating your Business Profile hours, without waiting for you to call. Before the rodeo, back-to-school or a hard freeze, the creative and budget should already be planned. An agency serving The Woodlands and the rest of the north side should know that IRONMAN weekend closes roads around your customers, and that a Katy business and a Conroe business don’t share the same slow months.</p>"""),

            ("Who’s actually on the team?", f"""<p>A small business rarely needs a full-time person in every one of these seats. That’s the main argument for an agency: you buy slices of several specialists instead of one generalist who has to do everything.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Role</th><th>What they do on your account</th><th>How often you’ll hear from them</th></tr></thead>
<tbody>
<tr><td>Strategist or account lead</td><td>Sets goals and budget split, decides what to test, owns results, runs your meetings</td><td>Weekly or every other week</td></tr>
<tr><td>Paid search specialist</td><td>Builds and manages Google Ads and Microsoft Ads: keywords, bids, negatives, ad copy, call tracking</td><td>Usually through the strategist</td></tr>
<tr><td>Paid social specialist</td><td>Runs Meta, Instagram and TikTok ads: audiences, creative testing, lead forms, budget pacing</td><td>Usually through the strategist</td></tr>
<tr><td>SEO specialist</td><td>Technical fixes, local SEO, Business Profile, content plans, links and citations</td><td>Monthly</td></tr>
<tr><td>Designer and video editor</td><td>Ad creative, social posts, landing pages, brand assets</td><td>When reviewing creative</td></tr>
<tr><td>Copywriter</td><td>Ad copy, website pages, emails, scripts for radio or streaming TV</td><td>When approving copy</td></tr>
<tr><td>Developer</td><td>Website builds and fixes, landing pages, tracking and tag setup</td><td>During projects</td></tr>
</tbody></table></div>
<p>At a small agency, one person may wear two of those hats. That’s fine as long as somebody clearly owns each job. The question to ask before you sign is simple: who exactly will touch my account each week, and how senior are they?</p>
<!--fig:salaries-->
<p>Those are national medians from {SRC['blsmgr']}: $166,790 for marketing managers, $62,960 for {SRC['blsgd']} graphic designers, and $78,760 for market research analysts and marketing specialists, per {SRC['blsmra']}, all as of May 2025. Houston pay varies, and salary is before payroll taxes, benefits and software. The point isn’t that agencies are cheap. It’s that hiring the same mix of skills in-house means several salaries, while most small businesses in Houston need a fraction of each. If you’re weighing those options, we compared them in {L('/blog/fractional-cmo-vs-agency-vs-in-house-houston/', 'fractional CMO vs agency vs in-house')}.</p>"""),

            ("What you should get from each service", f"""<p>“Deliverables” is agency jargon for the stuff you can point at. Here’s what each service should produce, and what we’d expect you to see at least monthly. Most agencies offer some mix of these; few do all of them well, so ask which ones they’re strongest at.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Service</th><th>The ongoing work</th><th>What you should see</th></tr></thead>
<tbody>
<tr><td>Google Ads and search</td><td>Keywords, negatives, bids, ad tests, landing pages, call and form tracking</td><td>Leads by campaign, cost per lead, search terms you’re now blocking, what was tested</td></tr>
<tr><td>Paid social (Meta, TikTok)</td><td>Audiences, creative rotation, lead forms or landing pages, budget pacing</td><td>New creative each month, cost per lead, lead quality notes, what was turned off</td></tr>
<tr><td>SEO and local SEO</td><td>Technical fixes, page content, Business Profile, citations, links, reviews</td><td>Pages shipped, rankings for real buying terms, map pack position by area, calls from organic</td></tr>
<tr><td>Website</td><td>Design, build, speed, forms, tracking; then updates and fixes</td><td>A site you own, working forms, page speed results, a change log</td></tr>
<tr><td>Branding and creative</td><td>Logo, colors, voice, photo and video, ad templates</td><td>Source files in your hands, usage guide, a library you can reuse</td></tr>
<tr><td>Streaming TV, radio, billboards</td><td>Planning, buying, production, placement checks</td><td>Where and when it ran, impressions or plays delivered, response measured where possible</td></tr>
</tbody></table></div>
<p>A monthly report should answer three questions in plain English: how many leads or sales came in, what they cost, and what the agency is changing next month and why. A 40-page PDF of impressions and “engagement” doesn’t answer any of them. Our post on {L('/blog/measure-marketing-success-metrics/', 'which marketing metrics matter')} lists the numbers worth asking for. You can see how we approach each channel on our {L('/services/search-marketing/', 'search marketing')}, {L('/services/paid-social-advertising/', 'paid social')} and {L('/services/web-design-seo-pr/', 'web design and SEO')} pages.</p>
<!--fig:hours-->"""),

            ("What do you own, and what does the agency do?", f"""<p>Simple rule: the agency does the work, and you own everything the work runs on. Accounts, data, domain, website, creative files. If the relationship ends, you should be able to hand logins to the next team the same afternoon.</p>
<!--fig:own-->
<p>The platforms are built to support this. Google Ads has five access levels, from Email-only up to Admin, and only Admin can manage users, link Google Analytics and unlink manager accounts, per {SRC['adsaccess']}. Agencies normally manage your account through their own manager account; anyone with admin access on your side can unlink it at any time, per {SRC['mcc']}. Your Google Business Profile should have you as primary owner and the agency as a manager, since managers can edit the profile and reply to reviews but can’t add or remove users, per {SRC['gbpusers']}. In Google Analytics, keep the Administrator role yourself and give the agency Editor or Marketer, per {SRC['ga4']}. On Meta, the agency should request partner access to assets inside your business portfolio rather than owning the ad account, as described on {SRC['metapartner']}.</p>
<p>If you already have an agency and aren’t sure who owns what, check today, while everyone is friendly. Our posts on {L('/blog/who-owns-google-ads-account-switch-agencies/', 'who owns your Google Ads account')} and {L('/blog/get-website-domain-back-from-web-designer/', 'getting your domain back from a web designer')} cover the fixes.</p>"""),

            ("What does the agency need from you?", f"""<p>This part gets left out of sales calls, and it’s where a lot of agency relationships go wrong. An agency can’t answer your phone, and it can’t tell a good lead from a bad one without your help.</p>
<p>What we ask of owners, and what any good agency will ask: answer the phone or have someone who will, because the best campaign in Houston can’t fix missed calls. Tell us which leads turned into jobs and which were junk, at least monthly. Send real photos of your team and your work; a phone video of a technician in a Conroe attic beats stock footage every time. Approve creative within a few days. And tell us when something changes: a new service, a price increase, a tech who quit, a slow week you want filled.</p>
<!--fig:shift-->
<p>The first two or three months are heavier on both sides. That’s setup: tracking, account structure, landing pages, the first round of creative. After that the work shifts toward testing and improving, and your time commitment usually drops to a short call and a few approvals a month.</p>"""),

            ("How does marketing agency pricing work?", f"""<p>Four models cover almost everything you’ll be quoted. A monthly retainer, which is a flat fee for a defined scope. A percentage of ad spend, usually with a minimum. A project fee for one-off work like a website or a rebrand. And, less often, pay per lead. Ad spend is almost always billed separately and paid straight to Google or Meta from your own card, which is how it should be.</p>
<p>In our experience, small-business retainers in Houston commonly run $1,500 to $5,000 a month, percentage pricing typically runs 10% to 20% of ad spend with a floor, and websites are quoted as projects. The trade-offs between those models, with the math at different spend levels, are in our post on {L('/blog/marketing-agency-pricing-models-retainer-vs-percentage/', 'retainer vs percentage pricing')}, and the full all-in budget picture is in {L('/blog/digital-marketing-cost-the-woodlands-houston/', 'what digital marketing costs in The Woodlands and Houston')}. We won’t repeat them here.</p>
<p>One thing worth knowing about the Google Partner badge many agencies display: it requires a 70% optimization score across managed accounts, $10,000 in ad spend over 90 days and at least half of account strategists certified, per {SRC['partners']}. It tells you an agency is active and certified. It doesn’t tell you they’re good at your kind of business.</p>"""),

            ("Red flags and green flags", f"""<p>You learn most about an agency in the first two meetings and the first contract draft.</p>
<!--fig:flags-->
<p>The single strongest green flag we know: the agency asks about your margins, your close rate and how you answer the phone before they talk about channels. An agency that leads with “we’ll get you on page one” hasn’t learned enough about your business to promise anything. For the contract side, read {L('/blog/marketing-agency-contract-red-flags/', 'marketing agency contract red flags')} before you sign, and if you’re already working with someone and the numbers feel off, {L('/blog/signs-your-marketing-agency-isnt-working/', 'signs your agency isn’t working')} is a fair gut check. If you’re comparing shortlists, our {L('/blog/choose-digital-marketing-agency-the-woodlands-houston/', 'guide to choosing an agency in The Woodlands and Houston')} and the list of {L('/blog/questions-before-hiring-marketing-agency/', 'questions to ask before hiring')} go further than we can here.</p>
<p>One more test that costs nothing: ask to see a real monthly report from a current client, with the name removed. You’ll learn more from that page than from the pitch deck. Look for leads and cost per lead near the top, a short list of what changed, and a plan for next month. If they can’t show you one, ask why.</p>"""),

            ("Do you actually need a marketing agency?", f"""<p>Not always. If you’re a new business with no budget beyond a few hundred dollars a month, you’ll get more from doing the basics yourself: a complete Business Profile, a steady trickle of reviews, a simple site with a working phone number. Our {L('/blog/diy-vs-hiring-an-agency/', 'DIY vs hiring an agency')} post helps you decide where that line is. And if your phone already rings more than you can answer, marketing isn’t your bottleneck.</p>
<p>An agency makes sense when you have a real budget for ads, a growth goal you can put a number on, and no one in-house with the time or the specialist skills to run it. That describes a lot of established service businesses, practices and brands across Houston, Katy, Spring and The Woodlands. It also helps if you want one team accountable for search, social, creative and the website, instead of four vendors pointing at each other.</p>
<p>If you’re trying to figure out what an agency would actually do for your business, tell us about it: what you sell, where your customers are, what’s working and what you want next year to look like. A senior strategist will put together a custom plan showing the work, the team and the budget. To start that conversation, <a href="/contact/">get in touch</a>.</p>"""),
        ],
        "faq": [
            ("What is the difference between a marketing agency and an advertising agency?",
             "An advertising agency traditionally focuses on creating and placing ads, such as TV spots, radio, print and billboards. A marketing agency usually covers more of the path to a sale, including search, social, websites, SEO, email and reporting on leads. Today the lines blur, and many agencies do both. Ask what share of their work is strategy and digital campaigns versus producing and buying media."),
            ("Do marketing agencies post on social media for you?",
             "Some do, and it’s usually a separate service from paid social ads. Organic social management means planning, creating and posting content on your pages, and sometimes replying to comments. Paid social means running targeted ads with a budget. Many local businesses get more leads from the paid side, so ask any agency which one they’re quoting and what each includes."),
            ("How long does it take a marketing agency to get results?",
             "Paid search and paid social can produce leads within the first few weeks once tracking and campaigns are live, though the first two or three months are mostly about learning what works. SEO usually takes several months to show meaningful ranking and traffic gains. Be wary of any agency that guarantees rankings or a specific number of leads before it has seen your data."),
            ("Should I hire a marketing agency or a freelancer?",
             "A freelancer can be a good fit for one well-defined job, such as running a single Google Ads account or designing a logo, and often costs less. An agency makes more sense when you need several skills working together, such as ads, creative, website and SEO, or when you need coverage if one person is sick or leaves. Either way, keep ownership of every account."),
            ("What should a marketing agency report every month?",
             "At minimum: leads or sales by channel, cost per lead, total spend, and what changed during the month and why. Good reports also note lead quality, list tests that were run and their results, and state the plan for next month. You should be able to read it in ten minutes. If the report is mostly impressions and reach, ask for lead and revenue numbers instead."),
        ],
        "figures": {
            "month": {
                "type": "steps",
                "title": "A normal month on a small-business account",
                "sub": "What a mid-size retainer usually covers after setup",
                "steps": [
                    ["Week 1: review", "Last month’s leads, cost and quality. Agree on what to test and where budget moves."],
                    ["Week 2: build", "New ad creative and copy, landing page edits, SEO pages in progress."],
                    ["Week 3: launch and watch", "Tests go live. Daily checks on spend, search terms and tracking."],
                    ["Week 4: tune", "Pause losers, shift budget to winners, fix anything that broke."],
                    ["Every week", "Negative keywords, review replies, policy emails, small website fixes."],
                    ["Month end", "A plain-English report and a 30-minute call with your strategist."],
                ],
                "alt": "Steps showing what a marketing agency does in a typical month for a Houston or The Woodlands small business",
                "caption": "The ‘every week’ row is the part that quietly stops when an agency is overloaded.",
            },
            "salaries": {
                "type": "stats",
                "title": "What the same skills cost as hires",
                "stats": [["$166.8K", "median pay, marketing managers"], ["$78.8K", "median pay, marketing specialists and analysts"], ["$63K", "median pay, graphic designers"]],
                "note": "Source: BLS Occupational Outlook Handbook, national medians, May 2025. Excludes benefits and taxes.",
                "alt": "National median salaries for marketing managers, marketing specialists and graphic designers relevant to Houston businesses",
                "caption": "Three salaries before benefits, software or ad spend. Most small businesses need a slice of each.",
            },
            "hours": {
                "type": "bars",
                "title": "Where agency hours go on a typical account",
                "sub": "Share of monthly time after the setup period",
                "items": [
                    ["Campaign management and tuning", 35, "35%"],
                    ["Creative and copy", 25, "25%"],
                    ["Reporting and strategy", 15, "15%"],
                    ["SEO and Business Profile", 15, "15%"],
                    ["Tracking and website fixes", 10, "10%"],
                ],
                "highlight": [0],
                "note": "Illustrative example; the split varies with the services you buy",
                "alt": "Bar chart of how marketing agency hours are spent on a Houston or The Woodlands small-business account",
                "caption": "If reporting takes more time than tuning, you’re paying for slides.",
            },
            "own": {
                "type": "checklist",
                "title": "Accounts that should be in your name",
                "sub": "The agency gets access. You keep ownership.",
                "items": [
                    "Google Ads (you as Admin)",
                    "Google Business Profile (you as primary owner)",
                    "Google Analytics 4 (you as Administrator)",
                    "Google Tag Manager and Search Console",
                    "Meta business portfolio and ad account",
                    "Domain registrar and website hosting",
                    "Call tracking numbers",
                    "Source files for logos, ads and video",
                ],
                "alt": "Checklist of marketing accounts a Houston or The Woodlands business should own when hiring an agency",
                "caption": "Ask for this in writing before the first invoice, not when you’re leaving.",
            },
            "shift": {
                "type": "columns",
                "title": "How the work shifts over the first six months",
                "sub": "Share of agency time spent on setup vs ongoing improvement",
                "labels": ["Mo 1", "Mo 2", "Mo 3", "Mo 4", "Mo 5", "Mo 6"],
                "values": [80, 55, 35, 20, 15, 15],
                "highlight": [0, 1],
                "y_label": "Setup share",
                "note": "Illustrative example",
                "alt": "Column chart of setup work declining over the first six months with a marketing agency for a Houston business",
                "caption": "Your time follows the same curve. Expect more approvals early and fewer later.",
            },
            "flags": {
                "type": "compare",
                "title": "Red flags and green flags",
                "left": {"title": "Red flags", "items": ["Agency owns your ad account", "Guarantees rankings or leads", "Reports reach, not leads", "Long lock-in, no exit terms", "Can’t name who does the work"]},
                "right": {"title": "Green flags", "items": ["You own every account", "Asks about margins and close rate", "Reports leads and cost per lead", "Clear scope and exit terms", "You meet the people on it"]},
                "alt": "Comparison of red flags and green flags when hiring a marketing agency in Houston or The Woodlands",
                "caption": "Two red flags in one sales meeting is usually enough to walk.",
            },
        },
    },
]
