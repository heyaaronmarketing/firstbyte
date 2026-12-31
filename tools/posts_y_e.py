"""Batch 25 (module y_e): three measurement posts for Houston and The Woodlands business owners, each a different format.

1. google-analytics-4-for-beginners: guided tour of the five GA4 reports an owner needs, with verified menu paths,
   what each number means and what to ignore. Setup of form and call tracking is left to
   track-form-submissions-phone-calls-ga4-google-ads, which this post links.
2. utm-parameters-explained: explainer, naming-convention table, ready-made links (Google Business Profile, email,
   SMS, QR codes on print, social bios, Meta ads), where to read the data, mistakes that break tracking.
3. what-is-a-good-website-conversion-rate: benchmark table from verified sources, how to calculate the rate properly,
   then fixes ranked by effort vs impact. Funnel diagnosis stays in clicks-to-customers-conversion-funnel and the
   scorecard in measure-marketing-success-metrics; both are linked.

Research, GA4 post (Google Analytics Help, checked December 2026):
- Traffic acquisition: Reports > Acquisition > Traffic acquisition; default dimension is the session channel group;
  includes returning users; "If you can't find the report, it may have been removed"; Editors can add it back.
- User acquisition: Reports > Acquisition > User acquisition; shows how new users first found the site.
- Landing page: Reports > Engagement > Landing page (first page view of each session; sessions, key events...).
- Pages and screens: Reports > Engagement > Pages and screens.
- Demographic details: Reports > User Attributes > Demographic details; city/region/country derived from IP
  addresses; "data thresholds may be applied when user counts are low".
- Engaged session: lasts longer than 10 seconds, has a key event, or has 2+ page or screen views; engagement rate is
  the share of engaged sessions; bounce rate is the share of sessions that were not engaged.
- Key events: conversions renamed key events to unify measurement with Google Ads; marked on the Key events page in
  Admin.
- Data retention: 2 or 14 months for standard properties; affects only explorations and funnel reports; Admin >
  Data Settings > Data Retention; Editor role.
- Search Console: Admin > Product links > Search Console Links; collection unpublished by default, publish from
  Library; reports Google Organic Search Queries and Google Organic Search Traffic; 16 months max; 48-hour lag.
- Business objectives: Generate leads, Drive sales, Understand web and/or app traffic, View user engagement &
  retention, Other; changed in Admin > Property details.
- Lead acquisition: Reports > Acquisition > Lead acquisition (or Generate leads > Lead acquisition); new leads =
  unique users with a generate_lead event; qualify_lead and close_convert_lead for later stages.
- Realtime: Reports > Realtime; active users in last 5 and 30 minutes.
- Texas Tribune on Hurricane Beryl: about 2.26 million CenterPoint outages at peak (July 2024).

Research, UTM post:
- Google Analytics Help, URL builders: utm_id, utm_source, utm_medium, utm_campaign, utm_source_platform, utm_term,
  utm_content, utm_creative_format and utm_marketing_tactic (last two not currently reported); "always use
  utm_source, utm_medium, and utm_campaign"; values are case sensitive; missing values show as (not set); Campaign
  URL Builder at ga-dev-tools.web.app/ga4/campaign-url-builder/; Google's own example source "billboard".
- Google Analytics Help, default channel group rules: Email (source or medium email|e-mail|e_mail|e mail), SMS
  (source or medium exactly sms), Organic Social (social source list OR medium social, social-network,
  social-media, sm, social network, social media), Paid Social (social source AND medium ^(.*cp.*|ppc|retargeting|
  paid.*)$), Organic Search (search source OR medium organic), Referral (medium referral, app or link), Display
  (display, banner, expandable, interstitial, cpm), Unassigned when nothing matches.
- Google Ads Help, auto-tagging: GCLID; on by default for new accounts; Admin > Account settings > Auto-tagging; in
  GA4 auto-tagging takes priority over manual tagging, with no override.
- BrightLocal on GBP UTM tracking: untagged GBP traffic shows as direct or organic; suggested source google, medium
  organic, campaign gbp-listing / gbp-appt / gbp-menu; lowercase with dashes; redirects can strip tags.
- Jon Loomer on Meta URL parameters: "Build a URL parameter"; {{campaign.name}}, {{adset.name}}, {{ad.name}},
  {{placement}}, {{site_source_name}} and ID equivalents.
- TechCrunch (April 18, 2023): Instagram allows up to five links in a profile.
- Mailchimp Help: "Google Analytics link tracking" checkbox in an email's Settings & Tracking section.

Research, conversion rate post:
- WordStream/LocaliQ 2026 Google Ads benchmarks: 13,474 US search campaigns, April 1, 2025 to March 31, 2026,
  medians. All-industry conversion rate 8.18%, CPL $66.69; Home & Home Improvement 8.05%; Attorneys & Legal 5.55%;
  Dentists 10.67%; Physicians & Surgeons 12.43%; Health & Fitness 6.94%; Restaurants & Food 8.05%; Real Estate
  3.70%; Automotive Repair 15.51%; Beauty & Personal Care 10.35%; Business Services 4.85%; Finance & Insurance
  2.64% lowest; conversion rate rose for 87% of industries.
- PPC Land on WordStream's 2026 Facebook ads benchmarks (Sept. 14, 2026): lead campaigns conversion rate 8.54%,
  CPL $27.39; Home & Home Improvement 5.32%.
- Unbounce Conversion Benchmark Report (2024 edition): median landing page conversion rate 6.6%, 41K+ pages, 464M+
  visitors; industry medians range 3.8% to 12.3%.
- Contentsquare 2026 Digital Experience Benchmarks (99 billion sessions, 6K+ sites): returning visitors convert at
  2.9%, new visitors 1.7%; paid search 2.8%; organic social 0.7%; mobile 69.9% of traffic; desktop conversion rate
  74% higher than mobile.
- web.dev case study, Milliseconds Make Millions (Google, 55 and Deloitte; 37 brand sites, 30M+ sessions): a 0.1s
  mobile speed improvement raised progression to the form submission page by 21.6% on lead generation sites.
- Google Ads Help, call tracking with Google forwarding numbers (minimum call length set by the advertiser).
- web.dev Core Web Vitals: LCP within 2.5 seconds is "good".
Left out: a single "average website conversion rate" for local service sites (no verified source measures it the way
owners do; our 2%-5% sitewide range is labeled as our experience), Unbounce's per-industry medians (only in a chart
image), the HBR lead-response figures (could not open the original; linked our speed-to-lead post instead), whether
GA4's social source list includes fb/ig short codes (so the Meta example hard-codes the source).
"""

A = lambda url, name: f'<a href="{url}" target="_blank" rel="noopener">{name}</a>'  # noqa: E731

SRC = {
    # GA4 post
    "ta": A("https://support.google.com/analytics/answer/12923437?hl=en", "Google’s Traffic acquisition help page"),
    "ua": A("https://support.google.com/analytics/answer/12922540?hl=en", "the User acquisition help page"),
    "lp": A("https://support.google.com/analytics/answer/12931766?hl=en", "Google’s Landing page report help"),
    "pp": A("https://support.google.com/analytics/answer/12926732?hl=en", "Pages and screens"),
    "demo": A("https://support.google.com/analytics/answer/12948931?hl=en", "Google’s Demographic details help page"),
    "eng": A("https://support.google.com/analytics/answer/12195621?hl=en", "Google’s definition of an engaged session"),
    "keyev": A("https://support.google.com/analytics/answer/13965727?hl=en", "Google’s key events documentation"),
    "retention": A("https://support.google.com/analytics/answer/7667196?hl=en", "GA4’s data retention help page"),
    "gsc": A("https://support.google.com/analytics/answer/10737381?hl=en", "Google’s Search Console integration help"),
    "objectives": A("https://support.google.com/analytics/answer/16109068?hl=en", "Google’s business objectives page"),
    "leadacq": A("https://support.google.com/analytics/answer/16376749?hl=en", "Google’s Lead acquisition help page"),
    "rt": A("https://support.google.com/analytics/answer/9271392?hl=en", "Realtime"),
    "beryl": A("https://www.texastribune.org/2024/07/08/hurricane-beryl-texas-damage-updates-rain/", "the Texas Tribune"),
    # UTM post
    "utm": A("https://support.google.com/analytics/answer/10917952?hl=en", "Google’s URL builder help page"),
    "builder": A("https://ga-dev-tools.web.app/ga4/campaign-url-builder/", "Campaign URL Builder"),
    "channels": A("https://support.google.com/analytics/answer/9756891?hl=en", "GA4’s default channel group rules"),
    "autotag": A("https://support.google.com/google-ads/answer/3095550?hl=en", "Google Ads’ auto-tagging help page"),
    "bl": A("https://www.brightlocal.com/learn/google-business-profile/reporting/google-business-profile-utm-tracking/", "BrightLocal’s Business Profile UTM guide"),
    "metaurl": A("https://www.jonloomer.com/url-parameters-facebook-ads/", "Jon Loomer’s guide to Meta URL parameters"),
    "ig5": A("https://techcrunch.com/2023/04/18/instagram-takes-on-linktree-and-others-with-support-for-up-to-5-links-in-bio/", "TechCrunch"),
    "mc": A("https://mailchimp.com/help/integrate-google-analytics-with-mailchimp/", "Mailchimp’s help page"),
    # conversion rate post
    "ws": A("https://www.wordstream.com/blog/2026-google-ads-benchmarks", "WordStream and LocaliQ’s 2026 Google Ads benchmarks"),
    "fb": A("https://ppc.land/facebook-lead-costs-hold-at-27-39-as-traffic-clicks-drop-to-0-60/", "WordStream’s 2026 Facebook ads benchmarks, via PPC Land"),
    "ub": A("https://unbounce.com/conversion-benchmark-report/", "Unbounce’s Conversion Benchmark Report"),
    "cs": A("https://contentsquare.com/guides/digital-experience-benchmark/conversions/", "Contentsquare’s 2026 Digital Experience Benchmarks"),
    "speed": A("https://web.dev/case-studies/milliseconds-make-millions", "the Milliseconds Make Millions study"),
    "calls": A("https://support.google.com/google-ads/answer/6095883?hl=en", "Google forwarding numbers"),
    "cwv": A("https://web.dev/articles/vitals", "Core Web Vitals"),
}

L = lambda href, text: f'<a href="{href}">{text}</a>'  # noqa: E731

POSTS = [
    # ------------------------------------------------------------------ post 1: GA4 guided tour
    {
        "slug": "google-analytics-4-for-beginners",
        "title": "Google Analytics 4 for Beginners: The 5 Reports Small Business Owners Need",
        "seo_title": "Google Analytics 4 for Beginners: 5 Reports You Need",
        "desc": "A guided tour of the five GA4 reports a Houston or The Woodlands business owner needs: menu paths, what each number means and what to ignore.",
        "category": "Strategy",
        "icons": ["Google Analytics", "Search Console", "Google Business Profile"],
        "art": "b5",
        "hero": "growth",
        "hero_alt": "Illustration of a rising chart for a beginner’s guide to Google Analytics 4 reports for Houston and The Woodlands businesses",
        "related": ["track-form-submissions-phone-calls-ga4-google-ads", "measure-marketing-success-metrics", "call-tracking-which-ads-make-phone-ring"],
        "sections": [
            (None, f"""<p>Picture a Monday morning in The Woodlands. You run a pest control company, your web designer said Google Analytics is “all set up,” and you finally log in. You get a line chart, a number labeled Users, and a sidebar full of words you’d never use about your own business. You close the tab and go back to the schedule.</p>
<p>That’s how most owners use GA4. It doesn’t have to be.</p>
<p><b>The short answer:</b> a small business owner needs five GA4 reports. Traffic acquisition shows where visits come from. Landing page shows where they arrive. Events, with your key events marked, shows who became a lead. Demographic details by city shows whether visitors are in your service area. The Search Console queries report shows what they Googled. The rest can wait.</p>
<p>This post is a guided tour of those five, with the menu paths as they appear in GA4 at the end of 2026, what each number means in plain English, and what you can safely skip. It assumes GA4 is already installed. If your form fills and phone calls aren’t tracked yet, do that first with our guide to {L('/blog/track-form-submissions-phone-calls-ga4-google-ads/', 'tracking form submissions and phone calls in GA4')}. This tour picks up where that one ends.</p>
<!--fig:route-->"""),

            ("Before the tour: four settings that decide whether the reports are worth reading", f"""<p>Ten minutes in Admin (the gear icon, bottom left) saves you from reading reports that are quietly wrong. You need the Editor role or higher for most of this.</p>
<p><b>Key events are marked.</b> GA4 now calls conversions “key events,” a change Google made to line Analytics up with Google Ads, per {SRC['keyev']}. If nothing is marked as a key event, every report’s key events column reads zero and you’ll conclude the website produces no leads. In Admin, open the Key events page and check that your form submission and phone-click events are on the list.</p>
<p><b>Data retention is at 14 months.</b> Go to Admin &gt; Data Settings &gt; Data Retention. Standard properties can keep event data for 2 or 14 months, and the setting only affects explorations and funnel reports, per {SRC['retention']}. The five reports below aren’t affected, so don’t panic if it was set to 2. Change it anyway; you’ll want a year-over-year comparison in an exploration someday.</p>
<p><b>Search Console is linked.</b> Admin &gt; Product links &gt; Search Console Links. Linking isn’t enough on its own: the Search Console collection of reports is unpublished by default, and you publish it from the Library at the bottom of the Reports menu, per {SRC['gsc']}.</p>
<p><b>You know which business objectives were picked.</b> When a property is created, Google asks for objectives like Generate leads or Drive sales, and you can change them under Admin &gt; Property details, per {SRC['objectives']}. The choice changes how the Reports menu is grouped. If a report isn’t where we say it is, that’s usually why. Google’s own help page notes a report “may have been removed or isn’t in your default view,” and an Editor can add it back, per {SRC['ta']}.</p>
<!--fig:setup-->"""),

            ("Report 1: Traffic acquisition (where did visitors come from?)", f"""<p><b>Menu path:</b> Reports &gt; Acquisition &gt; Traffic acquisition. The default view groups every session by channel, per {SRC['ta']}: Organic Search, Direct, Paid Search, Organic Social, Referral, Email and so on.</p>
<p>Each row is a channel. The columns that matter:</p>
<ul>
<li><b>Sessions:</b> visits. One person can have several.</li>
<li><b>Engaged sessions</b> and <b>engagement rate:</b> visits that weren’t a quick bounce (the definition is further down, and it’s looser than you think).</li>
<li><b>Key events:</b> how many form fills, calls or other actions you marked as important came from that channel.</li>
<li><b>Session key event rate:</b> the share of sessions with at least one key event. This is the closest thing GA4 has to a conversion rate by channel.</li>
</ul>
<!--fig:channels-->
<p>Read the key events column first and the sessions column second. A channel that sends a third of your traffic and almost no leads is telling you something. So is a small channel that converts well. In the example above, paid search sends about half the sessions of organic search and more leads. That doesn’t mean you should turn off SEO. It means the ads are hitting people ready to call, and the organic traffic includes a lot of research.</p>
<p>Two adjustments make this report much more useful. Click the dropdown above the first column and switch it to <b>Session source / medium</b>. Now you’ll see google / organic separately from bing / organic, google / cpc, facebook / referral and the newsletter. Then use the date picker to compare against the same period last year rather than last month.</p>
<p><b>What to ignore:</b> Direct as a measure of how famous you are. Plenty of “direct” visits are people tapping links in text messages, PDFs, emails and QR codes that carried no label. Our post on {L('/blog/utm-parameters-explained/', 'UTM parameters')} shows how to tag those links so they land in the right row. And skip the User acquisition report next door for now. It only shows how <i>new</i> users first found you, per {SRC['ua']}, which undercounts the channels your repeat customers use.</p>
<p>A note for 2026: visits from AI assistants usually arrive as referrals with the assistant’s domain as the source. If you care whether ChatGPT is sending people to you, this is where you’d see it. Our guide to {L('/blog/show-up-in-chatgpt-ai-search-aeo/', 'showing up in ChatGPT and AI search')} covers the other side of that.</p>"""),

            ("Report 2: Landing page (where did they arrive?)", f"""<p><b>Menu path:</b> Reports &gt; Engagement &gt; Landing page. It lists the first page of each session and how many sessions began there, along with key events and engagement time, per {SRC['lp']}.</p>
<p>This is the front door report. Most owners look at the most-viewed pages instead, but a page that people reach after three clicks isn’t the one making the first impression. The landing page is.</p>
<p>Sort by sessions and read the top ten rows with one question in mind: does the page that gets the traffic produce the leads? Say a pest control company in Spring sees this:</p>
<ul>
<li>A blog post on termite swarms brings 400 sessions a month from all over Texas and produces no leads. That’s fine. It’s an informational page, and nobody hires an exterminator from a page about bug biology.</li>
<li>The termite treatment service page brings 300 sessions and one lead. That’s a problem worth an afternoon, because those visitors were looking for exactly what you sell.</li>
</ul>
<p>To check whether ad traffic lands on the right page, click the blue plus sign next to the first column header and add <b>Session primary channel group</b> as a second dimension. If your Google Ads clicks are landing on the homepage instead of a service page, that’s a fix our {L('/blog/landing-pages-101/', 'landing pages guide')} walks through.</p>
<p><b>What to ignore:</b> a handful of rows labeled “(not set).” Those are sessions where GA4 didn’t record a page at the start. A few percent is normal. If it’s a big slice of your traffic, ask whoever installed the tag.</p>
<p>The related {SRC['pp']} report (Reports &gt; Engagement &gt; Pages and screens) counts every page view, wherever it happened in the visit. It’s useful for one quick check: if your form sends people to a thank-you page, that page’s views should roughly match the leads in your inbox.</p>"""),

            ("Report 3: Events and key events (did anyone become a lead?)", f"""<p><b>Menu path:</b> Reports &gt; Engagement &gt; Events. Every action GA4 records shows up here as an event.</p>
<p>The list will be longer than you expect, because GA4 collects several events on its own: page_view, session_start, first_visit, user_engagement, scroll and click. You can ignore all of those. Look for the events that represent a person raising their hand, usually something like generate_lead, form_submit, or a phone-click event your developer named. The ones marked as key events are the ones that feed the key events column in every other report.</p>
<p>If your site sends a generate_lead event, there’s a better view. <b>Reports &gt; Acquisition &gt; Lead acquisition</b> (or Generate leads &gt; Lead acquisition, if your property uses that collection) shows new leads by channel, per {SRC['leadacq']}. It counts unique users with a generate_lead event, so a person who submits the form twice counts once. It also has room for qualified and converted leads, if you ever send those stages back to GA4.</p>
<!--fig:leadfunnel-->
<p>Now the uncomfortable part. GA4 counts a form submission. It doesn’t know if the form was a real homeowner in Kingwood, a vendor selling SEO, or a bot. And a click on your phone number isn’t a phone call; someone can tap it and hang up before it rings. That’s why the numbers in this report should be checked against your inbox and your call log every month. Our post on {L('/blog/call-tracking-which-ads-make-phone-ring/', 'call tracking')} covers how to count actual calls, and {L('/blog/measure-marketing-success-metrics/', 'how to measure marketing success')} covers how to connect leads to booked jobs, which GA4 can’t see on its own.</p>
<p><b>What to ignore:</b> event counts for the automatic events, and “event count per user.” Neither tells you anything you can act on.</p>"""),

            ("Report 4: Demographic details by city (are they in your service area?)", f"""<p><b>Menu path:</b> Reports &gt; User Attributes &gt; Demographic details. The default dimension is country. Click the dropdown and switch to <b>City</b>.</p>
<p>GA4 works out city, region and country from IP addresses, per {SRC['demo']}, so treat it as a rough map rather than a street address. In properties we’ve looked at, a fair share of phone visitors from Spring, Conroe and The Woodlands show up as “Houston,” because that’s where their carrier’s network says they are. The pattern still holds: if you serve Montgomery County and most of your traffic says Houston, Spring, The Woodlands and Conroe, you’re reaching the right people.</p>
<!--fig:citymap-->
<p>What you’re looking for is the mismatch. A Katy remodeler with 35% of sessions from Dallas has a blog that ranks for the wrong audience, or an ad campaign with location settings that are too loose. A Clear Lake dentist with heavy traffic from Pearland and League City might be missing a page for those towns. If you serve a wide area, our guide to {L('/blog/power-of-local-landing-pages/', 'local landing pages')} is the next read.</p>
<p><b>What to ignore:</b> age, gender and interests. Google may apply data thresholds when user counts are low, per {SRC['demo']}, so small sites see gaps and odd numbers. For a local service business, where people are matters far more than which interest bucket Google put them in.</p>"""),

            ("Report 5: Search Console queries (what did they type into Google?)", f"""<p><b>Menu path:</b> Reports &gt; Search Console &gt; Queries, once you’ve linked Search Console and published the collection. Google calls it the Google Organic Search Queries report, and there’s a companion Google Organic Search Traffic report by landing page, per {SRC['gsc']}.</p>
<p>This is the only place in GA4 that shows the words people typed before they found you in regular (unpaid) Google results. The columns:</p>
<ul>
<li><b>Organic Google Search clicks:</b> how many times someone clicked through to your site.</li>
<li><b>Impressions:</b> how many times your site showed up in results for that query.</li>
<li><b>Click-through rate:</b> clicks divided by impressions.</li>
<li><b>Average position:</b> roughly where you ranked, averaged over every time you appeared.</li>
</ul>
<p>Two things to look for. First, queries with a lot of impressions and few clicks; you’re showing up but not getting picked, which often means a weak page title or a ranking around position 8 to 15. Second, town-name searches like “pest control spring tx” or “roof repair kingwood.” Those tell you which places already associate you with the service, and which ones don’t.</p>
<p>Search Console data reaches GA4 about 48 hours after Google collects it, and the reports hold up to 16 months, per {SRC['gsc']}. So don’t look for yesterday’s numbers.</p>
<p><b>What to ignore:</b> average position for queries with a handful of impressions. One appearance at position 3 tells you very little. If you’re new to how rankings move, {L('/blog/how-long-does-seo-take-houston-the-woodlands/', 'how long SEO takes in Houston')} sets realistic expectations.</p>"""),

            ("What does engagement rate mean in GA4?", f"""<p>An engaged session is one that lasts longer than 10 seconds, includes a key event, or has two or more page views. Engagement rate is the share of sessions that meet any of those, and bounce rate is simply the share that don’t, per {SRC['eng']}.</p>
<!--fig:engaged-->
<p>That definition is generous. Ten seconds is enough to glance at a page and leave. It’s also unforgiving in the one case that matters to a local business: someone lands on your service page from a phone, sees your number, taps it and calls within eight seconds. Unless that tap is marked as a key event, GA4 files the visit as a bounce.</p>
<p>So use engagement rate to compare pages against each other, not as a scorecard. A service page at 30% next to similar pages at 65% probably loads slowly or answers the wrong question. A sitewide engagement rate of 58% versus 61% last month means almost nothing.</p>"""),

            ("What can you safely ignore in GA4?", f"""<p>A lot. GA4 was built to serve apps, online stores and publishers along with local businesses, so most of the menu isn’t meant for you.</p>
<!--fig:ignore-->
<p>A few specific things beginners lose time on:</p>
<ul>
<li><b>Users versus active users versus total users.</b> They’re slightly different counts of people. For a small business, sessions and key events are easier to reason about.</li>
<li><b>Average engagement time.</b> A long time on a contact page can mean someone is confused.</li>
<li><b>Realtime</b>, except for testing. {SRC['rt']} shows activity over the last 30 minutes, which is handy right after you change a form: submit a test and watch the event appear. As a daily habit, it’s a slot machine.</li>
<li><b>Monetization</b>, unless you sell online.</li>
<li><b>Explorations</b>, until the five standard reports feel routine. They’re powerful and easy to build wrong.</li>
</ul>"""),

            ("The GA4 numbers in plain English", f"""<p>Keep this next to the screen for the first few months.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>What GA4 says</th><th>What it means</th><th>What to do with it</th></tr></thead>
<tbody>
<tr><td>Sessions</td><td>Visits. A visit ends after a period of inactivity</td><td>Compare by channel and landing page</td></tr>
<tr><td>Engaged sessions</td><td>Visits over 10 seconds, with 2+ pages or with a key event</td><td>Compare pages to each other</td></tr>
<tr><td>Key events</td><td>Actions you marked as important (form, call click)</td><td>Check against your inbox and call log monthly</td></tr>
<tr><td>Session key event rate</td><td>Share of visits with at least one key event</td><td>Your rough conversion rate by channel or page</td></tr>
<tr><td>Direct</td><td>No source was recorded, not only typed visits</td><td>Tag your links so fewer visits land here</td></tr>
<tr><td>Unassigned</td><td>Traffic GA4 couldn’t sort into a channel</td><td>Usually a tagging mistake; fix the link</td></tr>
<tr><td>(not set)</td><td>A value GA4 didn’t receive</td><td>Ignore small amounts; ask your developer about large ones</td></tr>
<tr><td>Average position</td><td>Average Google ranking for a query</td><td>Trust it only with meaningful impressions</td></tr>
</tbody></table></div>"""),

            ("How often should a small business owner check Google Analytics?", f"""<p>Once a month, for about 15 minutes, using the five reports in the order above. Weekly checks mostly produce noise for a business with a few thousand visits a month, and daily checks produce anxiety.</p>
<p>Compare each month to the same month last year, not to the month before. Houston has seasons that have nothing to do with your marketing. AC companies get slammed in July. Pool builders slow down in December. A hard freeze sends plumbing traffic through the roof for a week. Storms bend the numbers too: when Hurricane Beryl hit in July 2024, CenterPoint had about 2.26 million outages at the peak, per {SRC['beryl']}, so a lot of Houston businesses had a strange July 2024 that makes July 2025 look like a miracle. Add a note in your calendar when something like that happens, so next year’s comparison makes sense.</p>
<p>The habit matters more than the tool. Open the reports, write down four numbers (sessions, key events, leads you actually received, and jobs booked), and ask one question per report. That’s a better system than most of the dashboards we inherit.</p>
<p>GA4 tells you what happened on the website. It can’t tell you which leads turned into paying customers or what a customer is worth, and that’s where the useful decisions about budget live. When you get to that point, our {L('/services/search-marketing/', 'search marketing team')} works across GA4, Google Ads and Search Console for businesses in Houston and The Woodlands. If you’d like a senior strategist to set these five reports up around your goals and tell you what your numbers are actually saying, <a href="/contact/">get in touch</a>.</p>"""),
        ],
        "faq": [
            ("Is Google Analytics 4 free for small businesses?",
             "Yes. The standard version of Google Analytics 4 costs nothing and is what nearly every small business uses. The paid version, Analytics 360, is built for large companies with very high traffic and needs like longer data retention and service agreements. A local service business in Houston or The Woodlands will not hit the limits of the free version. The real cost is the time to set up tracking correctly."),
            ("Why does GA4 show fewer leads than I actually got?",
             "Usually because some leads never touch the website form. Phone calls from your Google Business Profile, texts, walk-ins and referrals are invisible to GA4 unless you track them separately. It can also mean the form event fires only on some versions of the form, ad blockers stopped the tag, or visitors declined cookies. Compare your inbox and call log to GA4 each month and note the gap."),
            ("Where did Universal Analytics data go and can I still see it?",
             "Universal Analytics stopped processing data in July 2023, and Google later deleted the old properties and their data. GA4 does not import history from it. If you exported reports or used a connector before the shutdown, those files are what remains. For trend comparisons today, the earliest data you have is from whenever GA4 was installed on your site, which is another reason to keep the tag in place during redesigns."),
            ("Can I see which pages people visited before they filled out my contact form?",
             "Not in the standard reports, which summarize visits rather than individual paths. A path exploration in GA4 can show common sequences of pages before a key event, and a funnel exploration can show how many visitors moved from a service page to the contact page to the thank-you page. Both live under Explore. Start with the Landing page report first, since it answers the most useful version of that question."),
            ("How long after installing GA4 will I see data?",
             "Realtime activity appears within seconds, so you can confirm the tag works by visiting your own site and watching the Realtime report. Standard reports usually fill in within a day or two. Search Console figures arrive in GA4 about 48 hours after Google collects them. Give a new setup a full month before drawing conclusions, and a full year before trusting seasonal comparisons."),
        ],
        "figures": {
            "route": {
                "type": "steps",
                "title": "The 15-minute GA4 tour",
                "sub": "Five reports, in the order we read them",
                "steps": [["Traffic acquisition", "Which channels send visits and leads"], ["Landing page", "Which pages greet visitors, and which convert"], ["Events", "Whether key events (leads) are firing"], ["Demographic details", "Whether visitors are in your service area"], ["Search Console queries", "What people typed into Google"]],
                "alt": "Five-step tour of the Google Analytics 4 reports a Houston or The Woodlands small business owner should read each month",
                "caption": "Same order every month, so the numbers become familiar instead of alarming.",
            },
            "setup": {
                "type": "checklist",
                "title": "Check these in Admin before reading any report",
                "sub": "Editor access needed for most of them",
                "items": ["Form submits and phone clicks are marked as key events", "Event data retention set to 14 months", "Search Console linked under Product links", "Search Console collection published from the Library", "Business objectives match what you actually want", "Your own office traffic isn’t swamping small numbers", "At least two people at the business have admin access"],
                "alt": "Checklist of Google Analytics 4 admin settings for small businesses in Houston and The Woodlands",
                "caption": "Most confusing GA4 numbers we see trace back to one of these.",
            },
            "channels": {
                "type": "bars",
                "title": "Sessions don’t equal leads",
                "sub": "Traffic acquisition for one month: key events by channel",
                "items": [["Organic Search (1,140 sessions)", 38, "38 leads"], ["Paid Search (620 sessions)", 41, "41 leads"], ["Direct (510 sessions)", 22, "22 leads"], ["Organic Social (260 sessions)", 3, "3 leads"], ["Referral (140 sessions)", 6, "6 leads"]],
                "highlight": [1],
                "note": "Illustrative example",
                "alt": "Bar chart of leads by channel in a GA4 Traffic acquisition report for a Houston or The Woodlands service business",
                "caption": "Read the key events column before the sessions column.",
            },
            "leadfunnel": {
                "type": "funnel",
                "title": "What GA4 counts vs. what you bank",
                "stages": [["Sessions", "2,700"], ["Engaged sessions", "1,550"], ["Key events in GA4", "110"], ["Real leads", "84"], ["Booked jobs", "31"]],
                "note": "Illustrative example. The last two rows come from your inbox, call log and CRM, not GA4.",
                "alt": "Funnel from GA4 sessions to booked jobs for a small business in Houston and The Woodlands",
                "caption": "GA4 stops at the third row. The gap below it is spam, duplicates and tire-kickers.",
            },
            "citymap": {
                "type": "map",
                "title": "Where should your GA4 city report point?",
                "sub": "A Woodlands-based service business: most sessions should come from these towns",
                "highlight": ["The Woodlands", "Spring", "Conroe", "Shenandoah", "Magnolia", "Tomball", "Houston"],
                "note": "Illustrative example. GA4 places visitors by IP address, so many phone visits show as Houston.",
                "alt": "Map of Greater Houston towns a The Woodlands business should see in its GA4 Demographic details city report",
                "caption": "Look for the mismatch: lots of sessions from places you don’t serve.",
            },
            "engaged": {
                "type": "stats",
                "title": "What counts as an engaged session in GA4",
                "stats": [["10 sec", "a visit longer than 10 seconds"], ["2 pages", "two or more page views"], ["1 event", "any key event, like a form submit"], ["48 hrs", "lag before Search Console data appears"]],
                "note": "Source: Google Analytics Help",
                "alt": "Stats explaining GA4 engaged sessions and Search Console data lag for Houston and The Woodlands businesses",
                "caption": "Meet any one of the first three and the visit counts as engaged.",
            },
            "ignore": {
                "type": "compare",
                "title": "Where to spend your 15 minutes",
                "left": {"title": "Safe to skip for now", "items": ["Users vs. active users", "Average engagement time", "Realtime (except for tests)", "Age, gender and interests", "Monetization reports", "Explorations"]},
                "right": {"title": "Read every month", "items": ["Key events by channel", "Leads by landing page", "Sessions by city", "Search queries and clicks", "Same month, last year"]},
                "alt": "Comparison of GA4 reports to skip and reports to read for small businesses in Houston and The Woodlands",
                "caption": "Everything on the left is real data. It just rarely changes a decision for a local business.",
            },
        },
    },

    # ------------------------------------------------------------------ post 2: UTM parameters
    {
        "slug": "utm-parameters-explained",
        "title": "UTM Parameters Explained: How to Track Where Your Customers Come From",
        "seo_title": "UTM Parameters Explained: Track Where Customers Come From",
        "desc": "What UTM parameters are, a naming convention that holds up, and ready-made links for Google Business Profile, email, QR codes and social bios.",
        "category": "Strategy",
        "icons": ["Google Analytics", "Google Business Profile", "Meta"],
        "art": "b6",
        "hero": "pins",
        "hero_alt": "Illustration of map pins for a guide to UTM parameters and tracking customer sources for Houston and The Woodlands businesses",
        "related": ["track-form-submissions-phone-calls-ga4-google-ads", "google-business-profile-number-one-asset", "eddm-direct-mail-cost-the-woodlands-houston"],
        "sections": [
            (None, f"""<p>Myth: “Direct” traffic in Google Analytics is people who typed your web address because they already know you.</p>
<p>Some of it is. A lot of it is people who tapped a link in a text message, a newsletter, a PDF estimate or a QR code on the side of your truck, and arrived with nothing telling Google Analytics where they came from. GA4 can’t guess, so it files them under Direct, and the campaign that sent them gets no credit.</p>
<p><b>The short answer:</b> UTM parameters are tags you add to the end of a link, like <code style="word-break:break-all">?utm_source=newsletter&amp;utm_medium=email&amp;utm_campaign=ac-tuneup</code>, that tell Google Analytics where a visitor came from. Add them to every link you place outside your own website, except Google Ads, which tags its own clicks.</p>
<p>That part takes a minute to learn. What trips people up is the rest: a naming convention that still makes sense in a year, the right tags for the places Houston and The Woodlands businesses actually put links, and the small mistakes that send your data into a bucket called Unassigned. This post covers all three, with links you can copy.</p>
<!--fig:anatomy-->"""),

            ("What are UTM parameters, exactly?", f"""<p>They’re name-and-value pairs after a question mark at the end of a URL. Your website ignores them. Google Analytics reads them and records the values as the source of the visit.</p>
<p>Google documents nine of them, per {SRC['utm']}. A local business needs three every time and one more most of the time.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Parameter</th><th>What it answers</th><th>Example</th><th>Do you need it?</th></tr></thead>
<tbody>
<tr><td>utm_source</td><td>Who sent the visit?</td><td>google, newsletter, instagram, yard-sign</td><td>Always</td></tr>
<tr><td>utm_medium</td><td>What kind of channel?</td><td>email, sms, social, paid-social, organic</td><td>Always</td></tr>
<tr><td>utm_campaign</td><td>Which promotion or placement?</td><td>ac-tuneup-2027, gbp-listing</td><td>Always</td></tr>
<tr><td>utm_content</td><td>Which version, button or location?</td><td>header-button, katy-sign</td><td>Most of the time</td></tr>
<tr><td>utm_term</td><td>Which paid keyword?</td><td>emergency-plumber</td><td>Rarely, for non-Google paid search</td></tr>
<tr><td>utm_id</td><td>Campaign ID for data imports</td><td>spring27</td><td>Only if you import cost data</td></tr>
<tr><td>utm_source_platform</td><td>Which buying platform?</td><td>search-ads-360</td><td>Rarely</td></tr>
<tr><td>utm_creative_format, utm_marketing_tactic</td><td>Creative type, targeting</td><td>video, remarketing</td><td>No (Google says they aren’t reported yet)</td></tr>
</tbody></table></div>
<p>Google’s guidance is to “always use utm_source, utm_medium, and utm_campaign.” Leave one off and the report shows “(not set)” in its place. Values are case sensitive, so <code style="word-break:break-all">Facebook</code> and <code style="word-break:break-all">facebook</code> become two different sources, per {SRC['utm']}. That one rule causes more messy reports than everything else on this page combined.</p>
<!--fig:params-->
<p>You don’t have to type these by hand. Google’s free {SRC['builder']} takes your page address and the values, and spits out the finished link.</p>"""),

            ("Which links need UTM tags, and which don’t?", f"""<p>Tag any link that you control, that lives off your website, and that someone might click to reach your site: your Google Business Profile, emails, texts, QR codes, social profiles, organic social posts, partner and sponsor pages, Nextdoor, press releases and Meta ads.</p>
<p>Don’t tag three kinds of links.</p>
<p><b>Google Ads.</b> Auto-tagging adds a click ID (the GCLID) to every ad click, and it’s on by default for new accounts. You can confirm it under Admin &gt; Account settings &gt; Auto-tagging. Google warns that in GA4, auto-tagging takes priority over manual tags with no way to override it, so adding UTMs on top just invites conflicting data, per {SRC['autotag']}.</p>
<p><b>Links between pages on your own site.</b> A UTM on an internal link (say, a homepage banner tagged “utm_source=homepage”) rewrites where the visit came from. The Google search or Facebook ad that actually brought the person loses the credit.</p>
<p><b>Links to other sites.</b> A UTM on a link to your Yelp page or your booking software’s domain tells your Analytics nothing, because the visit isn’t happening on your site. If your online booking lives on another domain, that’s a cross-domain tracking job for your developer, not a UTM job.</p>
<!--fig:tagornot-->"""),

            ("A UTM naming convention for a small business", f"""<p>The point of a naming convention is that two people tagging links six months apart produce the same values. Without one, you end up with “email,” “Email,” “e-mail” and “newsletter” as four mediums, and a report nobody trusts.</p>
<p>Write these rules down in a shared sheet, and log every link you create in the same sheet.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Field</th><th>Rule</th><th>Good</th><th>Bad</th></tr></thead>
<tbody>
<tr><td>Everything</td><td>Lowercase, hyphens between words, no spaces</td><td>spring-ac-tuneup</td><td>Spring AC Tuneup</td></tr>
<tr><td>Source</td><td>The specific site, sender or object</td><td>instagram, newsletter, yard-sign</td><td>social, marketing</td></tr>
<tr><td>Medium</td><td>Pick from the list GA4 recognizes (below)</td><td>email, sms, social, paid-social</td><td>newsletter-blast, insta</td></tr>
<tr><td>Campaign</td><td>What you’re promoting, plus a date if it repeats</td><td>ac-tuneup-2027-05</td><td>campaign1, test</td></tr>
<tr><td>Content</td><td>Which version, button or physical location</td><td>header-button, cypress-sign-2</td><td>link</td></tr>
</tbody></table></div>
<p>The medium is the field that matters most, because GA4 uses it to sort visits into channels. Its default channel rules are published, per {SRC['channels']}. A medium of email (or e-mail, e_mail) lands in Email. A medium of exactly sms lands in SMS. A medium of social, social-media or sm lands in Organic Social. A medium matching “paid” or containing “cp” (like cpc), combined with a social source like facebook, lands in Paid Social. A medium of organic with a search engine as the source lands in Organic Search, and referral or link lands in Referral.</p>
<p>Anything GA4 doesn’t recognize goes to Unassigned. That includes made-up mediums like “print” or “qr.” You have two honest options: accept that your print traffic sits in Unassigned (fine, as long as it’s labeled consistently), or have someone build a custom channel group in GA4 Admin that gives print its own row.</p>"""),

            ("Ready-made UTM links you can copy", f"""<p>Swap in your own domain and page. Everything else can stay as written, which is the whole point of a convention.</p>
<h3>Google Business Profile</h3>
<p><code style="word-break:break-all">https://yourbusiness.com/?utm_source=google&amp;utm_medium=organic&amp;utm_campaign=gbp-listing</code></p>
<p>Without tags, clicks from your Business Profile show up in Analytics as either direct or organic, mixed in with everything else, per {SRC['bl']}. Using source google and medium organic keeps these visits in the Organic Search channel, where they belong, while the campaign value separates them from regular search results. Use gbp-appt for the appointment link if your category offers one, and gbp-menu for restaurants. To add it, search your business name on Google while signed in, choose Edit profile, then Contact, and paste it into the Website field. For everything else your profile can do, see {L('/blog/google-business-profile-number-one-asset/', 'why your Google Business Profile is your number one asset')}.</p>
<h3>Email newsletters</h3>
<p><code style="word-break:break-all">https://yourbusiness.com/specials/?utm_source=newsletter&amp;utm_medium=email&amp;utm_campaign=2027-02-newsletter&amp;utm_content=main-button</code></p>
<p>If you send through Mailchimp, there’s a “Google Analytics link tracking” checkbox in each email’s Settings &amp; Tracking section that adds tags for you, per {SRC['mc']}. Turn it on, then click a link in a test send and check what it wrote. If the medium isn’t email, fix it once in the template. Our {L('/blog/email-marketing-basics/', 'email marketing basics')} post covers the rest of the setup.</p>
<h3>Text messages</h3>
<p><code style="word-break:break-all">https://yourbusiness.com/book/?utm_source=appointment-text&amp;utm_medium=sms&amp;utm_campaign=reminders</code></p>
<p>Texts are the biggest source of fake “direct” traffic for service businesses. Every reminder, follow-up and “here’s your estimate” text with a link should carry a tag.</p>
<h3>Social profiles and bios</h3>
<p><code style="word-break:break-all">https://yourbusiness.com/?utm_source=instagram&amp;utm_medium=social&amp;utm_campaign=bio-link</code></p>
<p>Instagram has let profiles show up to five links since April 2023, per {SRC['ig5']}. Tag each one with a different content value (bio-book, bio-menu) so you can tell them apart. Do the same for the website field on your Facebook page, TikTok profile and LinkedIn company page, changing only the source.</p>
<h3>Meta ads</h3>
<p><code style="word-break:break-all">utm_source=facebook&amp;utm_medium=paid-social&amp;utm_campaign={{{{campaign.name}}}}&amp;utm_content={{{{ad.name}}}}</code></p>
<p>In Ads Manager, these go in the URL parameters field in the ad’s Tracking section, where a “Build a URL parameter” link helps you fill them in. The double-brace values are Meta’s dynamic parameters, which fill in your real campaign and ad names on every click, per {SRC['metaurl']}. Name your campaigns in lowercase with hyphens and the convention holds. We hard-code the source as facebook so GA4 reliably files Instagram placements under Paid Social too; if you need the split, add <code style="word-break:break-all">{{{{placement}}}}</code> to the content value.</p>"""),

            ("QR codes on print: tag the location, not only the medium", f"""<p>Print is where UTMs pay for themselves, because print otherwise leaves no trace at all. A QR code on a door hanger, yard sign, truck wrap, postcard or billboard can carry a tagged link, and Google’s own documentation uses “billboard” as an example source, per {SRC['utm']}.</p>
<p><code style="word-break:break-all">https://yourbusiness.com/?utm_source=yard-sign&amp;utm_medium=print&amp;utm_campaign=spring-2027&amp;utm_content=cypress</code></p>
<p>Use the content value for location. Say a roofer puts out yard signs in Cypress and Katy, sends a mailer to Kingwood and rents a billboard on I-45 near Conroe. With one content value per place, a single report shows which neighborhood is scanning.</p>
<!--fig:qrmap-->
<p>Two practical tips. First, don’t print the long tagged link inside the QR code. Point the code at a short address on your own domain (yourbusiness.com/sign) that redirects to the tagged URL. You can change where it goes later without reprinting, and the code is simpler, so it scans from farther away. Second, test that redirect. BrightLocal warns that tags can get stripped when a URL redirects, per {SRC['bl']}, so scan the code with your phone and confirm the tags survive to the final page.</p>
<p>And keep your expectations honest. QR scans only count the people who scanned. Most people who see a billboard on the Grand Parkway Google your name later instead, which shows up as branded search. Our posts on {L('/blog/billboard-advertising-cost-houston/', 'billboard costs in Houston')} and {L('/blog/eddm-direct-mail-cost-the-woodlands-houston/', 'EDDM direct mail in The Woodlands and Houston')} cover how to measure that lift.</p>"""),

            ("Where do you see UTM data in Google Analytics 4?", f"""<p>Open Reports &gt; Acquisition &gt; Traffic acquisition, per {SRC['ta']}. The default view groups sessions by channel, which shows your mediums at work: Email, SMS, Organic Social. Then click the dropdown above the first column and switch to <b>Session source / medium</b> to see newsletter / email or yard-sign / print. Switch it to <b>Session campaign</b> to compare campaigns, and add Session manual ad content as a second dimension (the blue plus sign) to see your content values.</p>
<p>Look at the key events column, not only sessions. A newsletter that sends 90 visits and 9 booked appointments is doing more than an Instagram bio that sends 400 visits and none. If you’re new to that report, our tour of {L('/blog/google-analytics-4-for-beginners/', 'the five GA4 reports small business owners need')} explains each column.</p>
<!--fig:direct-->
<p>The chart above is the pattern you’re hoping for after a month of consistent tagging. Total traffic doesn’t change. What changes is how much of it you can explain.</p>"""),

            ("Mistakes that break UTM tracking", f"""<p>Most broken tracking we see comes down to a short list.</p>
<!--fig:mistakes-->
<p><b>Mixed capitals.</b> Values are case sensitive, so “Email” and “email” split your data in two. Lowercase everything, every time.</p>
<p><b>Tags on internal links.</b> A UTM on your own homepage banner rewrites where the visit came from. Track internal clicks with events instead.</p>
<p><b>Manual tags on Google Ads.</b> Auto-tagging wins in GA4 anyway, per {SRC['autotag']}. Manual tags just add noise in Google Ads reports and confuse whoever inherits the account.</p>
<p><b>A second question mark.</b> If your page URL already has a question mark (some booking pages do), add your tags with an ampersand instead: <code style="word-break:break-all">?location=katy&amp;utm_source=...</code>. Two question marks break the tags.</p>
<p><b>Mediums GA4 doesn’t know.</b> “newsletter” is a fine source and a bad medium. As a medium, it lands in Unassigned.</p>
<p><b>Redirects and link shorteners that drop the tags.</b> Test every printed and shortened link on a phone before it goes out.</p>
<p><b>No shared log.</b> If the only record of your naming convention is in one person’s head, it stops working when they go on vacation.</p>
<p>Once tags are clean, the next step is tying each source to real leads and booked jobs rather than visits, which is where {L('/blog/track-form-submissions-phone-calls-ga4-google-ads/', 'form and call tracking')} and {L('/blog/call-tracking-which-ads-make-phone-ring/', 'call tracking')} come in. Our {L('/services/search-marketing/', 'search marketing team')} sets this up for businesses across Houston and The Woodlands as part of our ongoing work. If you’d rather hand off the naming sheet, the tagged links and the report that shows which of them produce customers, <a href="/contact/">get in touch</a> and tell us where your customers come from today.</p>"""),
        ],
        "faq": [
            ("Do UTM parameters affect SEO or Google rankings?",
             "Not in a way that matters for a small business. Google generally treats a tagged link as the same page, and links you place on your own profiles and emails are not what drives rankings. The bigger risk is internal: tagging links within your own website, which muddies your analytics. Keep UTMs on links that live outside your site, and keep your page addresses themselves clean."),
            ("Should I add UTM tags to my Google Business Profile website link?",
             "Yes. Without tags, Business Profile clicks get mixed into general organic or direct traffic in Google Analytics, so you can’t see how much your profile actually sends. A link tagged with source google, medium organic and a campaign like gbp-listing keeps those visits in the Organic Search channel while letting you filter them out. Test the link after saving it to make sure redirects keep the tags."),
            ("What is the difference between utm_source and utm_medium?",
             "Source is the specific sender, such as instagram, newsletter or yard-sign. Medium is the type of channel, such as social, email or print. GA4 uses the medium, sometimes together with the source, to sort visits into channels like Email, Organic Social and Paid Social. A useful rule: many sources can share one medium, and the medium should come from the list of values GA4 recognizes."),
            ("Why is my UTM traffic showing as Unassigned in GA4?",
             "Usually because the medium does not match any of GA4’s default channel rules. Values like print, qr, flyer or newsletter as a medium are not recognized, so the visits land in Unassigned. Capital letters and typos can cause the same thing. Either switch to recognized mediums such as email, sms or social, or create a custom channel group in GA4 that gives your print traffic a named row."),
            ("Can I track QR codes on business cards and flyers?",
             "Yes. Point the QR code at a tagged link, ideally through a short redirect on your own domain so you can change the destination later without reprinting. Use the content value to tell cards, flyers and signs apart. Scans then show up in GA4 under the source and campaign you chose. Remember this only counts people who scanned; many people will search your name instead."),
        ],
        "figures": {
            "anatomy": {
                "type": "steps",
                "title": "Anatomy of a tagged link",
                "sub": "Read left to right: the page, then one tag after the ? and each &",
                "steps": [["Page address", "yourbusiness.com/ is where the visitor lands"], ["utm_source", "newsletter: who sent the visit"], ["utm_medium", "email: the channel GA4 sorts it into"], ["utm_campaign", "ac-tuneup: what you were promoting"], ["utm_content", "main-button: which link or version"]],
                "alt": "Diagram of the parts of a UTM-tagged link for tracking marketing in Houston and The Woodlands",
                "caption": "The question mark starts the tags. Each ampersand adds one more.",
            },
            "params": {
                "type": "stats",
                "title": "UTM rules from Google’s own documentation",
                "stats": [["3", "parameters Google says to always use"], ["9", "UTM parameters GA4 documents"], ["Aa≠aa", "values are case sensitive"], ["0", "manual tags needed on auto-tagged Google Ads"]],
                "note": "Source: Google Analytics Help and Google Ads Help",
                "alt": "Stats on UTM parameter rules from Google for small businesses in Houston and The Woodlands",
                "caption": "The case-sensitivity rule is the one that breaks the most reports.",
            },
            "tagornot": {
                "type": "compare",
                "title": "Which links get UTM tags?",
                "left": {"title": "Don’t tag", "items": ["Google Ads (auto-tagged)", "Links between your own pages", "Links to Yelp or other sites", "Your regular Google listing"]},
                "right": {"title": "Tag every time", "items": ["Google Business Profile links", "Emails and text messages", "QR codes on print", "Social bios and posts", "Meta ads and partner links"]},
                "alt": "Comparison of links that should and should not get UTM tags for Houston and The Woodlands businesses",
                "caption": "If it lives off your site and points at your site, tag it.",
            },
            "qrmap": {
                "type": "map",
                "title": "One content value per place",
                "sub": "A roofer’s print campaign, tagged by location",
                "highlight": ["Cypress", "Katy", "Kingwood", "Conroe", "The Woodlands", "Houston"],
                "note": "Illustrative example: utm_content=cypress, katy, kingwood, i45-conroe",
                "alt": "Map of QR code and print campaign locations tagged with UTM parameters across Houston and The Woodlands",
                "caption": "One Traffic acquisition report then shows which neighborhood is scanning.",
            },
            "direct": {
                "type": "bars",
                "title": "Same traffic, explained better",
                "sub": "Share of sessions labeled Direct, before and after tagging every outside link",
                "items": [["Before tagging", 34, "34%"], ["After 1 month", 22, "22%"], ["After 3 months", 15, "15%"]],
                "highlight": [2],
                "note": "Illustrative example",
                "alt": "Bar chart of Direct traffic share falling after UTM tagging for a Houston or The Woodlands business",
                "caption": "Direct never hits zero. Some people really do type your address.",
            },
            "mistakes": {
                "type": "checklist",
                "title": "Before any tagged link goes out",
                "sub": "Thirty seconds of checking saves a month of bad data",
                "items": ["All values lowercase, hyphens instead of spaces", "Medium is one GA4 recognizes (email, sms, social...)", "Not an internal link and not a Google Ads ad", "Only one question mark in the whole URL", "Redirect or shortener keeps the tags (test on a phone)", "Logged in the shared UTM sheet"],
                "alt": "Checklist for UTM-tagged links before use by Houston and The Woodlands businesses",
                "caption": "The shared sheet is the item people skip and the one that keeps the system alive.",
            },
        },
    },

    # ------------------------------------------------------------------ post 3: conversion rate benchmarks
    {
        "slug": "what-is-a-good-website-conversion-rate",
        "title": "What Is a Good Website Conversion Rate? Benchmarks and How to Raise Yours",
        "seo_title": "What Is a Good Website Conversion Rate? 2026 Benchmarks",
        "desc": "Verified 2026 conversion rate benchmarks, how to calculate your rate without fooling yourself, and fixes ranked by effort and impact for Houston businesses.",
        "category": "Websites",
        "icons": ["Google Analytics", "Google Ads", "Meta"],
        "art": "b1",
        "hero": "filter",
        "hero_alt": "Illustration of a filter for a guide to website conversion rate benchmarks for Houston and The Woodlands businesses",
        "related": ["clicks-to-customers-conversion-funnel", "what-makes-a-homepage-convert", "landing-pages-101"],
        "sections": [
            (None, f"""<p>8.18%. That’s the median conversion rate for Google search ads in WordStream and LocaliQ’s 2026 benchmarks, across 13,474 U.S. campaigns, per {SRC['ws']}. It gets quoted as “the average website conversion rate” all the time. It isn’t. It’s the share of ad clicks that converted, on pages built for those ads.</p>
<p>Your website as a whole will almost certainly convert lower, and that’s fine.</p>
<p><b>The short answer:</b> for a local service business, converting 2% to 5% of all website sessions into calls or form fills is a reasonable range in our experience. Dedicated ad landing pages should do better: Unbounce’s median is 6.6%, and Google search ads convert at a median 8.18%. Compare your rate against your own past numbers first.</p>
<p>This post does three things. It puts the benchmarks that hold up side by side, with what each one actually measures. It shows how to calculate your own rate so the number means something. Then it ranks the fixes by how much work they take against how much they usually move the number, so a Houston or The Woodlands business can start with the cheap ones.</p>"""),

            ("What is a good website conversion rate in 2026?", f"""<p>Here are the benchmarks we trust, all published in the last two years, with sample sizes you can check. Notice how different the denominators are.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Benchmark</th><th>What it measures</th><th>Rate</th><th>Source</th></tr></thead>
<tbody>
<tr><td>Google search ads, all industries</td><td>Conversions per ad click, median</td><td>8.18%</td><td>WordStream/LocaliQ 2026</td></tr>
<tr><td>Meta lead campaigns</td><td>Conversions per click, median</td><td>8.54%</td><td>WordStream 2026</td></tr>
<tr><td>Landing pages, all industries</td><td>Conversions per visitor, median</td><td>6.6%</td><td>Unbounce</td></tr>
<tr><td>Websites, returning visitors</td><td>Conversions per session</td><td>2.9%</td><td>Contentsquare 2026</td></tr>
<tr><td>Websites, paid search sessions</td><td>Conversions per session</td><td>2.8%</td><td>Contentsquare 2026</td></tr>
<tr><td>Websites, new visitors</td><td>Conversions per session</td><td>1.7%</td><td>Contentsquare 2026</td></tr>
<tr><td>Websites, organic social sessions</td><td>Conversions per session</td><td>0.7%</td><td>Contentsquare 2026</td></tr>
</tbody></table></div>
<p>Sources: {SRC['ws']}; {SRC['fb']}; {SRC['ub']} (more than 41,000 landing pages and 464 million visitors); {SRC['cs']} (99 billion sessions across more than 6,000 sites, many of them online stores).</p>
<!--fig:bench-->
<p>The pattern is what matters. Traffic that arrives with intent, on a page built for one action, converts at 6% to 9%. Whole websites, with every blog reader, job seeker and existing customer in the denominator, convert at 1% to 3%. A local service site usually lands a bit above the whole-website numbers, because a phone call or a form fill is an easier yes than a purchase. That’s where our 2% to 5% range comes from.</p>"""),

            ("Conversion rate benchmarks by industry", f"""<p>Industry changes the number more than anything you do on the page. Here are Google search ad conversion rates for the industries we hear from most in Houston and The Woodlands, from the same 2026 WordStream and LocaliQ report, per {SRC['ws']}.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Industry (Google search ads)</th><th>Median conversion rate</th></tr></thead>
<tbody>
<tr><td>Automotive repair, service and parts</td><td>15.51%</td></tr>
<tr><td>Physicians and surgeons</td><td>12.43%</td></tr>
<tr><td>Dentists and dental services</td><td>10.67%</td></tr>
<tr><td>Beauty and personal care</td><td>10.35%</td></tr>
<tr><td>Home and home improvement</td><td>8.05%</td></tr>
<tr><td>Restaurants and food</td><td>8.05%</td></tr>
<tr><td>Health and fitness</td><td>6.94%</td></tr>
<tr><td>Attorneys and legal services</td><td>5.55%</td></tr>
<tr><td>Business services</td><td>4.85%</td></tr>
<tr><td>Real estate</td><td>3.70%</td></tr>
<tr><td>Finance and insurance (lowest in the report)</td><td>2.64%</td></tr>
</tbody></table></div>
<p>The spread makes sense once you think about the decision. Someone whose car is making a noise needs a shop today and calls the first decent result. Someone choosing a lawyer or a mortgage reads, compares and leaves several times first. Conversion rates also rose for 87% of industries year over year in that report, per {SRC['ws']}, so a rate that looked great in 2024 might be average now.</p>
<p>Meta is a different animal. Lead campaigns converted at a median 8.54%, but Home and Home Improvement was one of the weakest at 5.32%, per {SRC['fb']}. Many of those conversions happen on Meta’s instant forms, not your website, so they don’t belong in your website conversion rate at all.</p>"""),

            ("How do you calculate website conversion rate?", f"""<p>Conversion rate is conversions divided by sessions (or visitors), times 100. The formula is easy. Getting honest inputs isn’t.</p>
<!--fig:calc-->
<p>Run it through once with made-up numbers. Say a Pearland HVAC company had 3,200 sessions last month. GA4 shows 96 form submissions, and Google’s call tracking logged 41 calls from the website number. That looks like (96 + 41) ÷ 3,200 = 4.3%.</p>
<p>Then the cleanup. Twelve form fills were spam or vendors pitching services. Nine were existing customers asking about a bill. Six of the calls were under 30 seconds and went nowhere. Real new-customer conversions: 110. Real rate: 3.4%.</p>
<p>That gap between 4.3% and 3.4% is why we don’t trust anyone’s conversion rate until we’ve seen how it was counted. Four rules keep it honest:</p>
<ul>
<li><b>Count people, not events.</b> A form that fires its tracking event twice on one submission doubles your rate on paper. GA4’s key event setup is covered in our guide to {L('/blog/track-form-submissions-phone-calls-ga4-google-ads/', 'tracking form submissions and phone calls')}.</li>
<li><b>Count calls.</b> For many Houston service businesses, half or more of the leads are phone calls. With {SRC['calls']}, you set the minimum call length that counts, so a 10-second hang-up doesn’t inflate the number.</li>
<li><b>Take out what isn’t new business.</b> Bill-pay pages, careers pages and client logins pull in sessions that were never going to convert.</li>
<li><b>Compare like with like.</b> Same denominator, same date range, same definition, every month. A rate by channel or by landing page is more useful than a single sitewide number.</li>
</ul>
<p>GA4 gives you a rough version as Session key event rate in the Traffic acquisition and Landing page reports. It’s a fine starting point, but it counts every key event, spam included.</p>
<!--fig:honest-->"""),

            ("How much traffic do you need before the rate means anything?", f"""<p>More than most small sites get in a week, which is why weekly conversion rates mostly measure luck.</p>
<p>Run the math on a typical local site. At 1,000 sessions a month and a true rate of 3%, you’d expect about 30 conversions. But a few leads either way is normal noise: one month brings 26, the next 35, and nothing about the website changed. That’s a swing from 2.6% to 3.5%, which looks like a big win or a scary drop if you read it as a trend.</p>
<p>A few rules of thumb we use:</p>
<ul>
<li><b>Judge monthly, not weekly,</b> unless you get thousands of sessions a week.</li>
<li><b>Wait for about 100 conversions</b> before calling a change on a page a success or a failure. On a small site that can take two or three months, and that’s fine.</li>
<li><b>Change one thing at a time</b> on the pages that matter. If you shorten the form, add reviews and change the headline in the same week, you’ll never know which one worked.</li>
<li><b>Watch the count, too.</b> A rate can rise because traffic fell. Ninety leads from 2,000 sessions (4.5%) beats 70 leads from 1,400 sessions (5%) for a business that needs jobs on the calendar.</li>
</ul>
<p>Google Ads and Meta both have built-in experiment tools that split traffic for you, and they help on bigger budgets. For most small businesses in Houston and The Woodlands, a clean before-and-after comparison against the same season last year is enough.</p>"""),

            ("Is your conversion rate low, or is the traffic wrong?",f"""<p>Before you change a single button, check who’s visiting. A low conversion rate is often a traffic problem wearing a website costume.</p>
<!--fig:wrongtraffic-->
<p>Say a Conroe plumber’s site gets lots of visits from a blog post on water heater sizing that ranks nationally, plus ad clicks from all over Harris County because the location targeting was set to “Houston area.” The plumber doesn’t serve Clear Lake or Sugar Land. Those sessions drag the rate down, and no amount of button testing will fix that.</p>
<p>Three quick checks. In GA4, look at sessions by city (Reports &gt; User Attributes &gt; Demographic details, switched to City), at conversion rate by landing page, and at conversion rate by channel. If blog traffic is huge and converts at 0.2% while service pages convert at 6%, you don’t have a website problem. You have a mix problem, and your sitewide rate is the wrong number to watch. Our {L('/blog/clicks-to-customers-conversion-funnel/', 'conversion funnel guide')} walks through finding exactly which stage leaks.</p>"""),

            ("Fixes ranked by effort vs. impact", f"""<p>This ranking comes from our own work on Houston-area service sites rather than a published study, and your order may differ. Start at the top. Most sites have two or three of the first five problems, and those fixes cost an afternoon each.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Fix</th><th>Effort</th><th>Typical impact</th><th>Why</th></tr></thead>
<tbody>
<tr><td>Test every form and phone link (and fix what’s broken)</td><td>Low</td><td>High</td><td>A form that doesn’t send converts at 0%, and nobody notices</td></tr>
<tr><td>Tap-to-call number at the top of every mobile page</td><td>Low</td><td>High</td><td>Most visits are on phones, and many customers would rather call</td></tr>
<tr><td>Cut the form to name, phone, ZIP and a short message</td><td>Low</td><td>High</td><td>Every extra field is a reason to quit</td></tr>
<tr><td>Say which towns you serve near the top</td><td>Low</td><td>Medium</td><td>A Katy visitor wants to know you come to Katy before reading further</td></tr>
<tr><td>Put reviews next to the call to action</td><td>Low</td><td>Medium</td><td>Proof works best where the decision happens</td></tr>
<tr><td>Send ads to matching service pages, not the homepage</td><td>Medium</td><td>High</td><td>Someone searching “slab leak repair” wants that page</td></tr>
<tr><td>Fix mobile speed (images, scripts, hosting)</td><td>Medium</td><td>Medium to high</td><td>Slow pages lose people before they see the offer</td></tr>
<tr><td>Make the offer and next step specific (pricing range, timing)</td><td>Medium</td><td>High</td><td>Vague pages make people call three competitors to compare</td></tr>
<tr><td>Add online booking or text-to-chat</td><td>Medium</td><td>Medium</td><td>Gives the after-hours visitor a way in</td></tr>
<tr><td>Full redesign</td><td>High</td><td>Uncertain</td><td>Often fixes the look and keeps the real problems</td></tr>
</tbody></table></div>
<!--fig:effort-->
<p>On mobile and speed, the data backs up the ranking. Phones account for 69.9% of website traffic in Contentsquare’s 2026 benchmarks, and desktop converts 74% better than mobile, per {SRC['cs']}. That gap is your opportunity, since most of your visitors are on the weaker device. And when Google, 55 and Deloitte studied 37 brand sites, a 0.1-second improvement in mobile load time raised the share of lead-generation visitors reaching the form page by 21.6%, per {SRC['speed']}. Google’s own “good” mark for the main content loading is 2.5 seconds, per {SRC['cwv']}. Our post on {L('/blog/how-fast-should-your-website-load/', 'how fast your website should load')} has the rest of the targets.</p>
<!--fig:mobile-->
<p>For the page itself, {L('/blog/what-makes-a-homepage-convert/', 'what makes a homepage convert')} goes block by block, and {L('/blog/landing-pages-101/', 'Landing Pages 101')} covers pages built for ads.</p>"""),

            ("What happens after the conversion matters just as much", f"""<p>A conversion rate measures the moment someone raises their hand. It doesn’t measure whether anyone picked up.</p>
<p>We’ve seen Houston businesses spend months improving a form, then lose the gains because new leads sat in an inbox until the next morning. If your conversion rate is fine and your sales aren’t, look there before touching the website again. Our post on {L('/blog/speed-to-lead-response-time-follow-up-crm/', 'speed to lead and follow-up')} covers response times and the systems that help.</p>
<p>Then connect the two ends. A good month isn’t “conversion rate up 0.4 points.” It’s more booked jobs from the same spend. The scorecard in {L('/blog/measure-marketing-success-metrics/', 'how to measure marketing success')} shows how to track the whole chain.</p>
<!--fig:chain-->
<p>Houston’s seasons will move your rate on their own, too. AC companies convert at a much higher clip in the first heat wave of the year than in a mild March. Roofers see the same after hail. Compare each month to the same month last year before deciding something broke.</p>
<p>If you’ve fixed the obvious problems and the rate is still stuck, the cause is usually one of three things: the traffic, the page or the follow-up, and it’s rarely clear from inside the business which one. Our {L('/services/web-design-seo-pr/', 'web design and SEO team')} works on all three for companies in Houston and The Woodlands. If you want a senior strategist to look at your numbers and build a plan around what’s actually holding them down, <a href="/contact/">get in touch</a>.</p>"""),
        ],
        "faq": [
            ("What is a good conversion rate for a small business website?",
             "For a local service business, converting roughly 2% to 5% of all sessions into calls or form fills is a reasonable range in our experience. Dedicated ad landing pages usually convert higher, with Unbounce reporting a 6.6% median and WordStream a median 8.18% for Google search ads in 2026. Your own trend matters more than any benchmark, so measure monthly with the same definition every time."),
            ("Should phone calls count in my website conversion rate?",
             "Yes, if they came from the website. For many home service, medical and legal businesses, calls make up a large share of leads, and leaving them out makes the rate look far worse than it is. Use a tracking number on the site or Google forwarding numbers for ads, set a minimum call length so hang-ups do not count, and add qualified calls to form fills."),
            ("Why is my conversion rate high but I am not getting customers?",
             "Usually the conversions are not real leads. Spam form fills, duplicate tracking events, existing customers asking questions and short accidental calls can all inflate the number. Check your inbox and call log against GA4 for one month. If the leads are real, the problem is likely follow-up speed, pricing or qualification rather than the website, and that needs a different fix."),
            ("How long does it take to improve a website conversion rate?",
             "Quick fixes like repairing a broken form, adding tap-to-call or shortening a form can show up within weeks, as soon as enough visitors pass through. Bigger changes such as new landing pages or speed work need a month or two of data to judge. Low-traffic sites need longer, because a few leads either way swing the percentage. Compare against the same season last year."),
            ("Is a conversion rate of 1% bad?",
             "Not necessarily. A 1% sitewide rate can be normal if most of your traffic comes from blog posts, job seekers or visitors outside your service area. Check the rate on your service pages and for paid traffic separately. If service pages convert near 1% too, start with the low-effort fixes: test the form, add tap-to-call, shorten fields and put reviews near the call to action."),
        ],
        "figures": {
            "bench": {
                "type": "bars",
                "title": "Conversion rate benchmarks don’t measure the same thing",
                "sub": "Median or average rates from four 2024-2026 studies",
                "items": [["Meta lead campaigns", 8.54, "8.54%"], ["Google search ads", 8.18, "8.18%"], ["Landing pages (Unbounce)", 6.6, "6.6%"], ["Returning visitors (CS)", 2.9, "2.9%"], ["Paid search sessions (CS)", 2.8, "2.8%"], ["New visitors (CS)", 1.7, "1.7%"], ["Organic social (CS)", 0.7, "0.7%"]],
                "highlight": [2],
                "note": "Sources: WordStream/LocaliQ 2026; Unbounce; Contentsquare (CS) 2026",
                "alt": "Bar chart of website and ad conversion rate benchmarks relevant to Houston and The Woodlands businesses",
                "caption": "Ad and landing page rates count clicks to one page. Whole-site rates count every visit.",
            },
            "calc": {
                "type": "steps",
                "title": "How to calculate a conversion rate you can trust",
                "steps": [["Pick a denominator", "Sessions or users; stick with it"], ["Count form fills", "Unique submissions, not tracking events"], ["Add real calls", "Website and ad calls over a minimum length"], ["Remove the noise", "Spam, vendors, existing customers"], ["Divide and compare", "Same month last year, by channel and page"]],
                "alt": "Five steps to calculate website conversion rate for a Houston or The Woodlands business",
                "caption": "Step four is where most reported conversion rates fall apart.",
            },
            "honest": {
                "type": "funnel",
                "title": "From reported rate to real rate",
                "stages": [["Sessions", "3,200"], ["Forms + calls tracked", "137 (4.3%)"], ["Minus spam and duplicates", "125"], ["Minus existing customers", "110 (3.4%)"]],
                "note": "Illustrative example: a Pearland HVAC company, one month",
                "alt": "Funnel showing how cleanup changes a website conversion rate for a Houston-area HVAC company",
                "caption": "The real rate is lower, and it’s the one worth improving.",
            },
            "wrongtraffic": {
                "type": "map",
                "title": "Visits from towns you don’t serve",
                "sub": "A Conroe plumber’s service area (highlighted) vs. where loose ad targeting sent clicks",
                "highlight": ["Conroe", "The Woodlands", "Willis", "Montgomery", "Magnolia", "Shenandoah"],
                "note": "Illustrative example. Clicks from Clear Lake, Sugar Land and Katy can’t become customers.",
                "alt": "Map of a Conroe service area versus wider Houston traffic that lowers website conversion rate",
                "caption": "Before fixing the page, fix who’s landing on it.",
            },
            "effort": {
                "type": "compare",
                "title": "Where to start",
                "left": {"title": "What owners often try first", "items": ["Full website redesign", "New colors and fonts", "More ad budget", "A chatbot on every page"]},
                "right": {"title": "What usually moves it first", "items": ["Test forms and phone links", "Tap-to-call on mobile", "Shorter forms", "Service area near the top", "Ads to matching pages"]},
                "alt": "Comparison of low-effort and high-effort website conversion rate fixes for Houston and The Woodlands businesses",
                "caption": "The right column takes days and costs little. Do it before the left.",
            },
            "mobile": {
                "type": "stats",
                "title": "Why mobile is where the rate is won",
                "stats": [["69.9%", "of website traffic is mobile"], ["74%", "higher conversion rate on desktop"], ["21.6%", "more lead-gen visitors reached the form after a 0.1s speedup"], ["2.5s", "Google’s “good” mark for main content load"]],
                "note": "Sources: Contentsquare 2026; Google/55/Deloitte via web.dev; web.dev Core Web Vitals",
                "alt": "Mobile conversion and site speed stats for small business websites in Houston and The Woodlands",
                "caption": "Most visitors are on the device that converts worse. That’s the gap to close.",
            },
            "chain": {
                "type": "checklist",
                "title": "Track the whole chain, not one rate",
                "sub": "Monthly, same definitions every time",
                "items": ["Sessions by channel and landing page", "Conversions: unique forms plus qualified calls", "Conversion rate on service pages", "Median time to first response", "Leads that became booked jobs", "Revenue or job value per lead"],
                "alt": "Checklist of conversion and sales metrics a Houston or The Woodlands business should track monthly",
                "caption": "A higher conversion rate only counts if the bottom two lines go up too.",
            },
        },
    },
]
