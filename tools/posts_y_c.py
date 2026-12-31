"""Batch 25 (module y_c): two posts for Houston and The Woodlands small business owners.

1. small-business-marketing-trends-2027: verdict list. Each 2026 development gets one verified evidence line, a
   "matters for you if" line and a verdict (act now / watch / ignore).
2. january-marketing-ideas-small-business: calendar-driven January 2027 idea list for Houston, each idea with a
   ready-to-use example (ad copy, post, email or script).

Research, trends post: Google's I/O 2026 Search post (AI Mode over one billion monthly users; agentic calling and
booking for local services); Pew Research Center, July 22, 2025 (8% vs 15% click rate with and without an AI summary,
1% clicked a link inside it); Seer Interactive's September 2025 CTR update (organic CTR on AI Overview queries 1.76% to
0.61%, paid 19.70% to 6.34%); BrightLocal local AI visibility study, Sept. 16, 2026 (AI Overviews show about 2.5
businesses on average; 71.7-78.2% of picks within 10 km); BrightLocal Local Consumer Review Survey 2026 (45% use
ChatGPT or other AI for local recommendations; 47% won't use a business with fewer than 20 reviews); Search Engine
Roundtable on Ask Maps (March 12, 2026); PPC Land on Maps AI calling salons, groomers and garages (Nov. 16, 2026);
Search Engine Roundtable on the Sept. 1, 2026 AI Max auto-upgrade; Google Ads blog on the DSA upgrade (DSA sunset
February 2027); PPC Land's Google Marketing Live 2026 recap (AI Mode ads need AI Max or PMax); Google's call ads
transition notice (serving ends February 2027); Google's LSA-to-Google-Ads transition guide; Search Engine Journal on
PMax channel prioritization (Oct. 14, 2026); PPC Land on ChatGPT Ads Manager opening to US businesses (May 5, 2026;
$60 default CPM max, CPC with $3-5 suggested starting bids, Free and Go users only, earlier $50,000 minimum);
TechCrunch on Meta using AI chat data for ads (policy update by Dec. 16, 2025; no opt-out; sensitive topics
excluded); Meta Engineering on Andromeda and Jon Loomer on creative diversification; Meta for Developers on removal of
detailed targeting exclusions (2025); TechCrunch on Threads ads worldwide (Jan. 21, 2026); Axios on the TikTok USDS
joint venture closing (Jan. 23, 2026); Apple Newsroom on Apple Business (launched April 14, 2026) and MediaPost on Ads
on Maps (Aug. 14, 2026); FTC Consumer Review rule announcement and December 2025 warning letters, Benesch on the
$53,088 per-violation figure; PPC Land on Google's April 2026 ban on staff names and review quotas; K&L Gates on
Texas SB 140 one year in (Sept. 2026); Texas Attorney General on the TDPSA; Haynes Boone on TRAIGA (effective
Jan. 1, 2026); Burr & Forman on the FCC revoke-all rule delayed to Jan. 31, 2027; Google's October 2025 Privacy
Sandbox update (Chrome keeps third-party cookies); Google's guide to optimizing for generative AI features (no
llms.txt needed); Search Engine Roundtable on Q&A removed from Maps; AdWave's Q2 2026 CTV CPM roundup ($25.90
streaming upfront CPM, $30 daily minimums on self-serve tools); Search Engine Journal on Business Profile tools in
the Gemini app (June 2026).

Research, January post: ABC13 on the 2027 Chevron Houston Marathon (race weekend Jan. 13-17; marathon and half Sun.,
Jan. 17; 5K Sat., Jan. 16; about 40,000 participants); Fox 26 on RODEOHOUSTON 2027 (March 2-21; lineup Jan. 7;
individual tickets on sale Jan. 14); Click2Houston on the Downtown Rodeo Parade (Feb. 27, 2027); Royal Museums
Greenwich (Lunar New Year Sat., Feb. 6, 2027, Year of the Goat); IRS IR-2026-149, Dec. 7, 2026 (2027 filing season
prep; 1099-K at $20,000 and 200 transactions; no paper refund checks) and the IRS's 2026 filing-season start (Jan.
26, 2026); KPRC on Houston's average last freeze (about Feb. 15 at Bush, Jan. 26 at Hobby) and NWS first-freeze
averages; Google Business Profile special hours help; NRF's Jan. 27, 2026 Valentine's Day release ($29.1 billion).
MLK Day (Mon., Jan. 18, 2027), New Year's Day (Fri., Jan. 1) and Valentine's Day (Sun., Feb. 14) are calendar facts.
Left out because we couldn't confirm them for 2027: the IRS's 2027 opening day for e-file, Houston's 2027 MLK parade
start times and routes, marathon expo hours, and any district-by-district list of MLK Day student holidays.
"""

A = lambda url, name: f'<a href="{url}" target="_blank" rel="noopener">{name}</a>'  # noqa: E731

SRC = {
    # trends post
    "io26": A("https://blog.google/products-and-platforms/products/search/search-io-2026/", "Google’s I/O 2026 Search announcement"),
    "pew": A("https://www.pewresearch.org/short-reads/2025/07/22/google-users-are-less-likely-to-click-on-links-when-an-ai-summary-appears-in-the-results/", "Pew Research Center"),
    "seer": A("https://www.seerinteractive.com/insights/aio-impact-on-google-ctr-september-2025-update", "Seer Interactive’s click-through study"),
    "blai": A("https://www.brightlocal.com/research/local-ai-visibility-study/", "BrightLocal’s local AI visibility study"),
    "blrev": A("https://www.brightlocal.com/research/local-consumer-review-survey/", "BrightLocal’s 2026 Local Consumer Review Survey"),
    "askmaps": A("https://www.seroundtable.com/ask-maps-google-gemini-41068.html", "Search Engine Roundtable"),
    "appt": A("https://ppc.land/google-maps-ai-now-calls-us-salons-groomers-and-garages-to-find-open-slots/", "PPC Land"),
    "aimax": A("https://seroundtable.com/google-ads-migrate-ai-max-sep1-41829.html", "Search Engine Roundtable"),
    "dsa": A("https://blog.google/products/ads-commerce/dsa-upgrade-to-ai-max-2026/", "Google’s upgrade timeline"),
    "gml": A("https://ppc.land/google-marketing-live-2026-every-announcement-that-actually-matters", "PPC Land’s Google Marketing Live recap"),
    "callads": A("https://support.google.com/google-ads/answer/16598240?hl=en", "Google’s call ads transition notice"),
    "lsa": A("https://support.google.com/google-ads/answer/17213585", "Google’s LSA transition guide"),
    "chan": A("https://searchenginejournal.com/google-ads-introduces-channel-prioritization-and-budget-allocation/592833", "Search Engine Journal"),
    "chatads": A("https://ppc.land/openai-opens-chatgpt-ads-manager-to-all-us-businesses-with-cpc-bidding/", "PPC Land"),
    "metaai": A("https://techcrunch.com/2025/10/01/meta-plans-to-sell-targeted-ads-based-on-data-in-your-ai-chats", "TechCrunch"),
    "andromeda": A("https://engineering.fb.com/2024/12/02/production-engineering/meta-andromeda-advantage-automation-next-gen-personalized-ads-retrieval-engine/", "Meta’s engineering team"),
    "loomer": A("https://www.jonloomer.com/meta-andromeda-creative-diversification/", "Jon Loomer"),
    "dte": A("https://developers.facebook.com/blog/post/2025/01/21/removal-of-detailed-targeting-exclusions/", "Meta removed detailed targeting exclusions"),
    "threads": A("https://techcrunch.com/2026/01/21/threads-rolls-out-ads-to-all-users-worldwide", "TechCrunch"),
    "ttdeal": A("https://www.axios.com/2026/01/23/tiktok-deal-trump-app-ban", "Axios"),
    "applebiz": A("https://www.apple.com/newsroom/2026/03/introducing-apple-business-a-new-all-in-one-platform-for-businesses-of-all-sizes/", "Apple’s announcement"),
    "mapsads": A("https://www.mediapost.com/publications/article/417237/apple-maps-rolls-out-ads-targets-madison-avenue.html", "MediaPost"),
    "ftcrule": A("https://www.ftc.gov/news-events/news/press-releases/2024/08/federal-trade-commission-announces-final-rule-banning-fake-reviews-testimonials", "the FTC’s rule on fake reviews"),
    "ftcwarn": A("https://www.ftc.gov/news-events/news/press-releases/2025/12/ftc-warns-10-companies-about-possible-violations-agencys-new-consumer-review-rule", "warning letters to 10 companies"),
    "benesch": A("https://www.beneschlaw.com/insight/five-stars-zero-tolerance-ftc-turns-up-enforcement-under-consumer-review-rule/", "Benesch"),
    "staff": A("https://ppc.land/google-tightens-maps-review-policy-staff-names-and-quotas-now-banned/", "PPC Land"),
    "klg": A("https://www.klgates.com/thought-leadership/Litigation-Minute-Text-Message-Marketing-in-Texas-One-Year-After-SB-140-9-14-2026", "K&amp;L Gates"),
    "tdpsa": A("https://www.texasattorneygeneral.gov/consumer-protection/file-consumer-complaint/consumer-privacy-rights/texas-data-privacy-and-security-act", "the Texas Attorney General"),
    "traiga": A("https://www.haynesboone.com/news/publications/texas-responsible-artificial-intelligence-governance-act-what-businesses-need-to-know", "Haynes Boone"),
    "revoke": A("https://www.burr.com/telephone-consumer-protection-act/the-fcc-delays-effective-date-of-tcpa-revoke-all-rule-until-january-31-2027", "pushed to January 31, 2027"),
    "cookies": A("https://privacysandbox.google.com/blog/update-on-plans-for-privacy-sandbox-technologies", "Google said in October 2025"),
    "gguide": A("https://developers.google.com/search/docs/fundamentals/ai-optimization-guide", "Google’s own guide"),
    "qa": A("https://www.seroundtable.com/google-maps-qa-feature-ask-40594.html", "Search Engine Roundtable"),
    "adwave": A("https://adwave.com/resources/average-ctv-cpm-q2-2026", "AdWave’s Q2 2026 CTV roundup"),
    "gemini": A("https://www.searchenginejournal.com/google-is-adding-business-profile-tools-to-the-gemini-app/578824/", "Business Profile tools in the Gemini app"),
    # January post
    "marathon": A("https://abc13.com/post/chevron-houston-marathon-2027-what-know-plan-run-full-race-aramco-half-are-5k/19221034/", "ABC13"),
    "rodeo": A("https://www.fox26houston.com/news/2027-houston-rodeo-genre-calendar-concert-lineup", "Fox 26"),
    "parade": A("https://www.click2houston.com/news/local/2026/10/29/the-voice-of-rodeohouston-named-as-2027-downtown-parade-grand-marshal/", "Click2Houston"),
    "lny": A("https://www.rmg.co.uk/stories/time/lunar-new-year-dates-animals-zodiac", "Royal Museums Greenwich"),
    "irs27": A("https://irs.gov/newsroom/irs-reminder-get-ready-now-for-2027-filing-season", "the IRS’s Dec. 7, 2026 reminder"),
    "irs26": A("https://www.irs.gov/newsroom/irs-announces-first-day-of-2026-filing-season-online-tools-and-resources-help-with-tax-filing", "Jan. 26, 2026"),
    "lastfreeze": A("https://www.click2houston.com/weather/2026/02/20/are-freezes-finished-in-houston/", "KPRC"),
    "firstfreeze": A("https://www.click2houston.com/weather/2023/11/15/chief-meteorologist-frank-billingsley-on-when-to-expect-a-houston-freeze", "National Weather Service figures cited by KPRC"),
    "hours": A("https://support.google.com/business/answer/6303076?hl=en", "Google’s special hours help page"),
    "nrf": A("https://nrf.com/media-center/press-releases/valentine-s-day-spending-expected-to-reach-new-records", "the National Retail Federation"),
}

L = lambda href, text: f'<a href="{href}">{text}</a>'  # noqa: E731

POSTS = [
    # ------------------------------------------------------------------ post 1: 2027 trends, with verdicts
    {
        "slug": "small-business-marketing-trends-2027",
        "title": "Small Business Marketing Trends for 2027 (and Which Ones to Ignore)",
        "seo_title": "Small Business Marketing Trends for 2027: Act, Watch, Ignore",
        "desc": "Sixteen 2026 marketing changes, each with a verified source, who it matters for and a verdict: act now, watch or ignore. Written for Houston small businesses.",
        "category": "Strategy",
        "icons": ["Google Ads", "Meta", "Google Business Profile"],
        "art": "b2",
        "hero": "growth",
        "hero_alt": "Illustration of a growth chart for small business marketing trends in 2027 for Houston and The Woodlands",
        "related": ["marketing-plan-2027-small-business-houston", "ai-overviews-local-search-houston", "show-up-in-chatgpt-ai-search-aeo"],
        "sections": [
            (None, f"""<p>Seven. That’s how many of the sixteen “2027 trends” below we’d tell a Houston small business to act on this quarter. Five go on a watch list. Four you can ignore, and ignoring them will save you money.</p>
<p><b>The short answer:</b> the small business marketing trends that matter in 2027 are AI answers taking clicks from Google results, Google Ads pushing every Search campaign toward AI Max, Meta rewarding creative variety over targeting tricks, reviews facing real federal and Google enforcement, and Texas texting rules that now cover marketing texts. Act on those. ChatGPT ads and streaming TV are worth watching. The cookie panic is over.</p>
<p>Every trend gets the same three lines: the evidence (a real, linked 2026 development, no predictions dressed up as facts), who it matters for, and our verdict. If a trend only matters to e-commerce brands or national advertisers, we say so. Most trend lists are written for someone with a CMO. This one is for an owner in The Woodlands, Katy or Pearland who has to decide where next month’s budget goes.</p>
<!--fig:numbers-->"""),

            ("How we sorted these 2027 trends", f"""<p>A trend earns <b>act now</b> when it already changed how leads or money flow, and a Houston-area business that does nothing will lose something by spring. It earns <b>watch</b> when it’s real but early, expensive or only useful for a slice of businesses. It earns <b>ignore</b> when the headline is louder than the change, or the change already happened and the advice going around is stale.</p>
<!--fig:sorter-->
<p>We left out the trends we couldn’t pin to a source: anything framed as “consumers will” without data, and anything a vendor announced and then didn’t ship. The budget and calendar side of the year lives in our {L('/blog/marketing-plan-2027-small-business-houston/', '2027 marketing plan for Houston small businesses')} and the {L('/blog/houston-marketing-calendar-2027/', '2027 Houston marketing calendar')}, so we won’t repeat them here.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>#</th><th>Trend</th><th>Verdict</th></tr></thead>
<tbody>
<tr><td>1</td><td>AI Overviews and AI Mode take clicks</td><td>Act now</td></tr>
<tr><td>2</td><td>AI picks a short list of local businesses</td><td>Act now</td></tr>
<tr><td>3</td><td>AI Max becomes the default for Google Search ads</td><td>Act now</td></tr>
<tr><td>4</td><td>Call ads stop serving; LSA moves into Google Ads</td><td>Act now (if it applies)</td></tr>
<tr><td>5</td><td>Meta rewards creative variety, not targeting</td><td>Act now</td></tr>
<tr><td>6</td><td>Review enforcement from the FTC and Google</td><td>Act now</td></tr>
<tr><td>7</td><td>Texas texting and privacy rules</td><td>Act now</td></tr>
<tr><td>8</td><td>ChatGPT ads</td><td>Watch</td></tr>
<tr><td>9</td><td>Apple Business and Ads on Maps</td><td>Watch (claim the listing now)</td></tr>
<tr><td>10</td><td>Streaming TV for small budgets</td><td>Watch</td></tr>
<tr><td>11</td><td>Performance Max channel controls</td><td>Watch</td></tr>
<tr><td>12</td><td>AI agents booking appointments by phone</td><td>Watch</td></tr>
<tr><td>13</td><td>“Third-party cookies are dying”</td><td>Ignore</td></tr>
<tr><td>14</td><td>“TikTok is getting banned”</td><td>Ignore</td></tr>
<tr><td>15</td><td>llms.txt and special AI files</td><td>Ignore</td></tr>
<tr><td>16</td><td>Threads ads for local businesses</td><td>Ignore (for now)</td></tr>
</tbody></table></div>"""),

            ("Trend 1: AI answers take the clicks your website used to get", f"""<p><b>Evidence:</b> Google said at I/O 2026 that AI Mode passed one billion monthly users, per {SRC['io26']}. In {SRC['pew']}’s browsing study, people clicked a result link on 8% of visits when an AI summary appeared, against 15% without one, and only 1% clicked a link inside the summary. {SRC['seer']} found organic click-through on queries with AI Overviews fell from 1.76% to 0.61%, and paid click-through fell too.</p>
<p><b>Matters for you if:</b> your website traffic came from “how much does…” and “how to…” questions. A Spring roofer whose blog ranked for “how long does a roof last in Texas” is feeling this. A plumber who gets calls from the map pack is feeling it less.</p>
<p><b>Verdict: act now.</b> Stop judging content by sessions. Judge it by whether it gets cited and whether it converts the visitors who do arrive. Put plain answers, real prices and your service area in the first lines of your service pages. Our {L('/blog/ai-overviews-local-search-houston/', 'AI Overviews and local search breakdown')} has the data; the how-to is in {L('/blog/show-up-in-chatgpt-ai-search-aeo/', 'how to show up in ChatGPT and AI search')}.</p>
<!--fig:ctr-->"""),

            ("Trend 2: AI now hands customers a short list of local businesses", f"""<p><b>Evidence:</b> {SRC['blai']} (September 2026) found AI Overviews name about 2.5 businesses on average, and between 71.7% and 78.2% of the businesses AI recommended were within 10 km of the searcher. Google launched Ask Maps, a Gemini-powered way to ask Maps questions, on March 12, 2026, per {SRC['askmaps']}. And {SRC['blrev']} found 45% of consumers now use ChatGPT or other AI tools for local recommendations, up from 6%.</p>
<p><b>Matters for you if:</b> customers find you by searching, which is nearly everyone. The squeeze is hardest in crowded categories along I-45 and the Grand Parkway, where twenty businesses used to share a page of results and now two or three get named.</p>
<p><b>Verdict: act now.</b> A short list rewards the businesses with the clearest signals: a complete Google Business Profile, steady recent reviews, consistent name and address across the web, and a site that says what you do and where. Distance matters a lot, so a business in Tomball shouldn’t expect AI to recommend it to someone in Clear Lake.</p>
<!--fig:radius-->"""),

            ("Is AI Max replacing keywords in Google Ads?", f"""<p><b>Evidence:</b> On September 1, 2026, Google began automatically upgrading Search campaigns that used campaign-level broad match or automatically created assets to AI Max, per {SRC['aimax']}. Dynamic Search Ads are being folded into AI Max too, with DSA retired in February 2027, per {SRC['dsa']}. And the new ad placements inside AI Mode need AI Max for Search or Performance Max, according to {SRC['gml']}.</p>
<p><b>Matters for you if:</b> you run Google Ads at all. If an agency or a past setup turned on broad match at the campaign level, your account may already be in AI Max without anyone telling you.</p>
<p><b>Verdict: act now.</b> Keywords aren’t gone, but they’re now one signal among several. Log in, open <i>Campaigns</i>, and check the campaign settings for AI Max. Then read the search terms report weekly for a month. In accounts we’ve run, the first sign of trouble is a Houston HVAC company paying for “hvac jobs” and “ac repair course”. Add those as negatives. Our {L('/blog/negative-keywords-list-houston-service-businesses/', 'negative keyword list for Houston service businesses')} is a good starting point.</p>"""),

            ("Trend 4: call ads end, and LSA moves into Google Ads", f"""<p><b>Evidence:</b> Google stopped letting advertisers create new call ads in February 2026, and existing ones stop serving in February 2027, per {SRC['callads']}. Separately, Local Services Ads began moving into Google Ads as Performance Max campaigns with pay-per-lead goals in August 2026, with more phases through 2027, per {SRC['lsa']}.</p>
<p><b>Matters for you if:</b> you’re a home service business, a law firm or anyone who runs call-only ads or Google Guaranteed ads. That’s a lot of plumbers, electricians and HVAC companies between Conroe and Sugar Land.</p>
<p><b>Verdict: act now (if it applies).</b> Move phone-first ads to Search ads with call assets before February, or a chunk of your call volume just stops. If you run LSA, export your lead history before your migration date, since old reports don’t transfer. Our guide to {L('/blog/local-services-ads-lead-disputes-credits/', 'LSA lead credits and the move to Google Ads')} walks through it.</p>"""),

            ("Trend 5: Meta rewards creative variety, not clever targeting", f"""<p><b>Evidence:</b> Meta’s ad system, Andromeda, picks which ads to show from a huge pool, and {SRC['loomer']} reports that Meta calls creative diversification the best lever advertisers have. {SRC['dte']} in 2025. And per {SRC['metaai']}, Meta updated its privacy policy by December 16, 2025 to use people’s conversations with Meta AI to personalize ads, with no opt-out (sensitive topics like health and politics are excluded). Under the hood, {SRC['andromeda']} describes Andromeda as a retrieval engine that sorts through a far larger pool of ads than before, which is why one ad stretched across five audiences now loses to five different ads shown to one broad audience.</p>
<p><b>Matters for you if:</b> you run Facebook or Instagram ads. The owner who builds one ad and fiddles with interest targeting is now working against the system.</p>
<p><b>Verdict: act now.</b> Give Meta fewer, broader ad sets and more genuinely different ads: a phone video of the owner, a before-and-after, a customer question answered, an offer. Different angles, not five colors of the same graphic. If your results slid last year, our post on {L('/blog/why-facebook-ads-stopped-working/', 'why Facebook ads stopped working')} covers the fixes.</p>"""),

            ("Trend 6: reviews now carry real penalties", f"""<p><b>Evidence:</b> {SRC['ftcrule']} took effect in October 2024 and bans fake reviews, buying reviews and suppressing negative ones. In December 2025 the FTC sent {SRC['ftcwarn']}, and {SRC['benesch']} notes the letters cite penalties of up to $53,088 per violation. In April 2026 Google added staff names and review quotas to its banned practices for Maps reviews, per {SRC['staff']}. Meanwhile {SRC['blrev']} found 47% of consumers won’t use a business with fewer than 20 reviews.</p>
<p><b>Matters for you if:</b> you ask for reviews, offer anything in return, run a staff contest, or filter who gets asked. That last one, sending happy customers a link and unhappy ones a form, is the most common risk we see.</p>
<p><b>Verdict: act now.</b> Ask every customer, the same way, with no reward and no staff names in the request. Our guide to the {L('/blog/fake-reviews-rule-local-businesses/', 'FTC fake reviews rule')} has the full list of what’s allowed.</p>
<!--fig:reviews-->"""),

            ("Trend 7: Texas rules caught up with marketing texts", f"""<p><b>Evidence:</b> Since September 1, 2025, Texas SB 140 has brought marketing text messages under the state’s telephone solicitation law, and one year in, {SRC['klg']} describes ongoing litigation over it. The Texas Data Privacy and Security Act generally exempts SBA-defined small businesses, but they still need consent before selling sensitive data, per {SRC['tdpsa']}. Texas’ AI governance law, TRAIGA, took effect January 1, 2026 (health care providers must disclose AI use in diagnosis or treatment), per {SRC['traiga']}. And the FCC’s rule on honoring opt-outs across all message types was {SRC['revoke']}.</p>
<p><b>Matters for you if:</b> you text customers promotions, especially from a list you bought, scraped or inherited.</p>
<p><b>Verdict: act now.</b> Get written opt-in with clear language, keep a record of it, and honor STOP replies across every channel. Talk to your attorney about whether an exemption covers you. Our {L('/blog/sms-marketing-small-business-texas-rules/', 'SMS rules post for Texas businesses')} has the details.</p>"""),

            ("Which 2027 marketing trends are only worth watching?", f"""<p><b>Trend 8: ChatGPT ads.</b> <i>Evidence:</i> OpenAI opened its Ads Manager to US businesses on May 5, 2026, with CPC bidding beside a $60 default CPM, a suggested $3 to $5 starting bid, and ads shown only to Free and Go users, per {SRC['chatads']}. Earlier in the beta the minimum spend was $50,000. There’s no keyword targeting; you write “context hints”. <i>Matters if:</i> you have budget to test and a product people ask AI about. <b>Verdict: watch.</b> Too new to measure well, and the targeting is loose for a business that only serves Montgomery County.</p>
<p><b>Trend 9: Apple Business and Ads on Maps.</b> <i>Evidence:</i> Apple Business launched April 14, 2026, replacing Apple Business Connect, per {SRC['applebiz']}, and ads on Apple Maps went on sale in the US in August 2026, per {SRC['mapsads']}. <i>Matters if:</i> your customers use iPhones, which is most of them. <b>Verdict: watch the ads; claim the free listing now.</b> Our {L('/blog/apple-business-connect-bing-places-houston/', 'Apple Business and Bing Places guide')} has the steps.</p>
<p><b>Trend 10: streaming TV for small budgets.</b> <i>Evidence:</i> {SRC['adwave']} puts the streaming upfront CPM at $25.90 and found self-serve tools with daily minimums around $30. <i>Matters if:</i> you sell something people plan for (pools, remodels, senior living) and already run search. <b>Verdict: watch.</b> It works as a second channel, rarely as a first. See whether {L('/blog/streaming-tv-ads-worth-it-small-business/', 'streaming TV ads are worth it')} for you.</p>
<p><b>Trend 11: Performance Max channel controls.</b> <i>Evidence:</i> from October 2026 Google began letting advertisers set Display and search partners to low priority, with a spend cap as low as 0%, per {SRC['chan']}. <i>Matters if:</i> you run PMax and suspect your money went to junk placements. <b>Verdict: watch</b>, and test it in one campaign. Our {L('/blog/performance-max-vs-search-campaigns-local/', 'PMax vs. Search comparison')} explains when PMax is worth running at all.</p>
<p><b>Trend 12: AI agents calling your business.</b> <i>Evidence:</i> Google’s Maps AI now calls salons, groomers and garages to find open appointments, per {SRC['appt']}. Google also connected Business Profile to the Gemini app, with {SRC['gemini']} for drafting review replies and updating hours. <i>Matters if:</i> you book appointments by phone. <b>Verdict: watch</b>, and train whoever answers the phone to give a real time slot to a robotic caller. It may be a customer.</p>"""),

            ("Which marketing trends can a small business ignore in 2027?", f"""<p><b>Trend 13: “Third-party cookies are dying.”</b> <i>Evidence:</i> {SRC['cookies']} that Chrome keeps user choice on third-party cookies and retired most Privacy Sandbox technologies. <b>Verdict: ignore the deadline</b>, since there isn’t one. Keep investing in your own tracking (call tracking, form tracking, offline conversions) because phones and browsers still drop data.</p>
<p><b>Trend 14: “TikTok is getting banned.”</b> <i>Evidence:</i> the TikTok USDS joint venture deal closed in January 2026, per {SRC['ttdeal']}. <b>Verdict: ignore.</b> If TikTok suits your customers, it’s a channel decision now, not a political one.</p>
<p><b>Trend 15: llms.txt files and “AI-ready” markup packages.</b> <i>Evidence:</i> {SRC['gguide']} says you don’t need llms.txt or special AI text files to appear in its AI features, and warns against mass-produced content. <b>Verdict: ignore.</b> If someone is selling you an “AI optimization file”, ask them which search engine reads it. And skip the old trick of seeding your own Maps Q&amp;A; Google replaced that section with an AI “Ask” feature, per {SRC['qa']}.</p>
<p><b>Trend 16: Threads ads.</b> <i>Evidence:</i> Threads ads rolled out to all users worldwide in January 2026, per {SRC['threads']}. <b>Verdict: ignore for now</b> as a separate effort. If you run Meta ads, the placement may already be on in Advantage+ placements, and that’s fine. Don’t build a Threads strategy.</p>
<!--fig:noise-->"""),

            ("What to do with this list in January", f"""<p>Seven “act now” items sounds like a lot. Most take an afternoon each, and four of them are checks, not campaigns.</p>
<!--fig:actnow-->
<p>Do them in this order: Google Ads settings (money is leaving today), call ads and LSA (there’s a February deadline), the review request process (legal exposure), texting consent, then your Business Profile and service pages, then new Meta creative. Our {L('/blog/january-marketing-ideas-small-business/', 'January marketing ideas for Houston businesses')} pairs nicely with this list if you want campaigns to run while you clean up.</p>
<p>The owners we see struggle in 2027 won’t be the ones who missed a trend. They’ll be the ones running a 2022 setup inside 2026 tools: auto-upgraded campaigns nobody checked, one Facebook ad running for eight months, a review link sent only to the customers who smiled. Most of the fixes are dull. That’s good news for a small business in The Woodlands or Houston, because dull fixes are cheap.</p>
<p>If you’d like a senior strategist to go through this list against your own accounts and tell you which of the seven are costing you money right now, <a href="/contact/">get in touch</a> with a line about your business and what you spent last year. Our {L('/services/search-marketing/', 'search marketing team')} handles the Google side.</p>"""),
        ],
        "faq": [
            ("What are the biggest marketing changes for small businesses in 2027?",
             "The biggest changes already happened in 2026: Google’s AI Overviews and AI Mode cut clicks to websites, Google moved many Search ad campaigns to AI Max, Meta’s ad system started rewarding varied creative over narrow targeting, the FTC began enforcing its fake review rule, and Texas brought marketing texts under its telephone solicitation law. In 2027 the work is adjusting to those, not chasing new channels."),
            ("Are third-party cookies going away in Chrome in 2027?",
             "No. In October 2025 Google said Chrome would keep user choice on third-party cookies and retired most of its Privacy Sandbox technologies. There is no cookie deadline to plan around. Tracking still has gaps because of phone settings, browsers and consent banners, so small businesses should keep building first-party measurement like call tracking, form tracking and offline conversion uploads."),
            ("Should a small business advertise on ChatGPT?",
             "Probably not yet. OpenAI opened its Ads Manager to US businesses in May 2026 with cost-per-click and cost-per-thousand bidding, but there is no keyword targeting, ads only reach Free and Go users, and measurement is young. A local business with a limited budget will usually get more from Google Search and a well-kept Business Profile. Revisit it once reporting and local targeting improve."),
            ("Is Google AI Max good for local service businesses?",
             "It can be, with supervision. AI Max expands which searches your ads show for and rewrites ad text, which finds new customers but also pays for junk searches like job seekers and DIY questions. Check the search terms report every week for the first month, add negative keywords, set brand and location controls, and make sure conversion tracking counts real calls and forms, not page views."),
            ("Do I need to change how I ask for Google reviews?",
             "If you offer a reward, run staff contests, name employees in the request, or only ask customers you think are happy, yes. The FTC rule bans buying reviews and suppressing negative ones, and Google’s Maps policy bans incentives, review quotas and staff-name requests. Ask every customer the same way, with a plain link and no reward, and reply to every review."),
        ],
        "figures": {
            "numbers": {
                "type": "stats",
                "title": "Four numbers behind the 2027 list",
                "stats": [["1B+", "monthly AI Mode users, per Google"], ["8%", "click rate on Google visits with an AI summary (15% without)"], ["45%", "of consumers use AI tools for local recommendations"], ["$53,088", "maximum FTC penalty per fake-review violation"]],
                "note": "Sources: Google I/O 2026, Pew Research Center, BrightLocal 2026, Benesch on FTC letters",
                "alt": "Key statistics behind 2027 small business marketing trends for Houston and The Woodlands owners",
                "caption": "Two of these are about AI taking clicks. The other two are about trust.",
            },
            "sorter": {
                "type": "steps",
                "title": "How a trend earns its verdict",
                "sub": "The questions we asked about each 2026 change",
                "steps": [["Is it real?", "A dated announcement, policy or study we can link. No source, no entry."], ["Has it already changed lead flow?", "If yes, it’s a candidate for act now."], ["Does it hit a typical local business?", "If it mostly affects national or e-commerce brands, it drops to watch."], ["Is there a deadline or a penalty?", "February 2027 cutoffs and fines push it to the top."], ["Is the advice going around stale?", "If the headline outran the facts, it goes to ignore."]],
                "alt": "Decision steps for sorting 2027 marketing trends into act now, watch or ignore for Houston small businesses",
                "caption": "Two trends landed in different buckets than we expected once we checked the dates.",
            },
            "ctr": {
                "type": "bars",
                "title": "Click-through on queries with AI Overviews",
                "sub": "Before and after, informational searches",
                "items": [["Organic, before", 1.76, "1.76%"], ["Organic, after", 0.61, "0.61%"], ["Paid, before", 19.70, "19.70%"], ["Paid, after", 6.34, "6.34%"]],
                "highlight": [1, 3],
                "note": "Source: Seer Interactive, September 2025 update (3,119 informational queries)",
                "alt": "Bar chart of falling click-through rates on AI Overview searches, relevant to Houston and The Woodlands businesses",
                "caption": "Ads lost clicks too. Being visible and getting the visit are now two different jobs.",
            },
            "radius": {
                "type": "map",
                "title": "AI recommends the business nearby",
                "sub": "Most AI-picked businesses were within about 10 km (6 miles) of the searcher",
                "highlight": ["The Woodlands", "Spring", "Conroe", "Tomball", "Katy", "Pearland"],
                "note": "Source: BrightLocal local AI visibility study, September 2026",
                "alt": "Map of Greater Houston showing how AI local recommendations favor nearby businesses in The Woodlands, Spring, Katy and Pearland",
                "caption": "A second location or a real service-area page matters more than ever across a metro this wide.",
            },
            "reviews": {
                "type": "compare",
                "title": "Review requests in 2027",
                "left": {"title": "Gets you in trouble", "items": ["$10 off for a five-star review", "Staff contest for most reviews", "“Mention Maria by name!”", "Link only to happy customers", "Buying or swapping reviews"]},
                "right": {"title": "Safe and still works", "items": ["Same request to every customer", "No reward of any kind", "Ask within a day of the job", "Plain link to your profile", "Reply to every review, good or bad"]},
                "alt": "Comparison of risky and compliant review request practices for Houston and The Woodlands small businesses in 2027",
                "caption": "The safe column is also the one that builds the steady flow AI short lists seem to favor.",
            },
            "noise": {
                "type": "columns",
                "title": "Our verdicts, by count",
                "sub": "Sixteen trends from 2026",
                "labels": ["Act now", "Watch", "Ignore"],
                "values": [44, 31, 25],
                "highlight": [0],
                "y_label": "Percent of trends",
                "note": "7 act now, 5 watch, 4 ignore",
                "alt": "Column chart of 2027 marketing trend verdicts for Houston and The Woodlands small businesses: act now, watch, ignore",
                "caption": "Nearly half need action, but most of that action is checking settings you already have.",
            },
            "actnow": {
                "type": "checklist",
                "title": "The act-now list, in order",
                "sub": "Most items take an afternoon",
                "items": ["Check Google Ads campaigns for AI Max; read search terms", "Replace call-only ads with call assets before February", "Export LSA lead history before migration", "Rewrite review requests: no rewards, no staff names", "Confirm written opt-in for marketing texts", "Fill every Business Profile field; post weekly", "Put answers and prices at the top of service pages", "Build three new, different Meta ads"],
                "alt": "Checklist of act-now marketing tasks for 2027 for Houston and The Woodlands small businesses",
                "caption": "Do the Google Ads items first. That’s the one where money is leaving every day.",
            },
        },
    },
    # ------------------------------------------------------------------ post 2: January 2027 ideas, Houston edition
    {
        "slug": "january-marketing-ideas-small-business",
        "title": "January Marketing Ideas for Small Businesses (Houston Edition)",
        "seo_title": "January Marketing Ideas for Small Businesses: Houston 2027",
        "desc": "January 2027 marketing ideas for Houston small businesses, date by date: New Year, marathon weekend, rodeo tickets, MLK Day, tax season and Lunar New Year.",
        "category": "Strategy",
        "icons": ["Google Business Profile", "Instagram", "Google Ads"],
        "art": "b4",
        "hero": "ticket",
        "hero_alt": "Illustration of an event ticket for January marketing ideas for small businesses in Houston and The Woodlands",
        "related": ["houston-marketing-calendar-2027", "rodeo-season-marketing-houston-the-woodlands", "seasonal-marketing-greater-houston"],
        "sections": [
            (None, f"""<p>Say it’s Saturday, January 2, and you own a small business somewhere between Kingwood and Katy. December was busy or it was dead, and either way you haven’t thought about marketing since Thanksgiving. Your inbox is full of “New Year, New You” emails from businesses that planned. What can you still do this month that works?</p>
<p><b>The short answer:</b> January 2027 gives Houston small businesses six usable dates: New Year’s week (Jan. 1-3), the rodeo lineup (Jan. 7) and ticket on-sale (Jan. 14), Chevron Houston Marathon weekend (Jan. 13-17), MLK Day (Mon., Jan. 18), the start of tax season (late January) and the run-up to Lunar New Year (Sat., Feb. 6). Pick the two that fit your customers and build one simple campaign for each.</p>
<p>Below, every idea is tied to a date we could verify, and every idea comes with something you can copy: an ad, a post, an email or a phone script. Swap in your details where you see [brackets].</p>
<!--fig:dates-->"""),

            ("What this January list covers, and what it doesn’t", f"""<p>This is a working list for one month. The full-year view, with spring break, IRONMAN Texas, school starts and Black Friday, lives in our {L('/blog/houston-marketing-calendar-2027/', '2027 Houston marketing calendar')}. Budgets and quarterly goals are in the {L('/blog/marketing-plan-2027-small-business-houston/', '2027 marketing plan for Houston small businesses')}. Here we stay inside January and the first week of February, and we go one level deeper: what to say, where, and when to hit publish.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Date (2027)</th><th>What’s happening</th><th>Best fit</th><th>Ready-made example below</th></tr></thead>
<tbody>
<tr><td>Fri., Jan. 1-Sun., Jan. 3</td><td>New Year’s Day and the first weekend</td><td>Gyms, med spas, meal prep, anyone with lapsed customers</td><td>Business Profile post, win-back email</td></tr>
<tr><td>Thu., Jan. 7</td><td>RODEOHOUSTON concert lineup announced</td><td>Restaurants, bars, western wear, salons</td><td>Instagram post</td></tr>
<tr><td>Wed., Jan. 13-Sun., Jan. 17</td><td>Houston Marathon race weekend</td><td>Restaurants, recovery, PT, chiropractors, hotels</td><td>Google Ads copy and keywords</td></tr>
<tr><td>Thu., Jan. 14</td><td>Rodeo individual tickets on sale</td><td>Anyone with a rodeo-season offer</td><td>Gift card bundle email</td></tr>
<tr><td>Mon., Jan. 18</td><td>Martin Luther King Jr. Day</td><td>Appointment businesses, community-minded brands</td><td>Booking text, service post</td></tr>
<tr><td>Late January</td><td>Tax season opens; W-2s arrive</td><td>CPAs, bookkeepers, financial advisors</td><td>Search ad and landing page headline</td></tr>
<tr><td>All month</td><td>Freeze risk</td><td>Plumbers, HVAC, pool services, irrigation</td><td>Paused freeze ad and text</td></tr>
<tr><td>Mid-January for Sat., Feb. 6</td><td>Lunar New Year prep</td><td>Bakeries, restaurants, salons, florists, jewelers</td><td>Preorder post</td></tr>
</tbody></table></div>"""),

            ("1. New Year’s week: update your hours, then win back last year’s customers", f"""<p>New Year’s Day is a Friday, which turns Jan. 1-3 into a long weekend. Two things to do before anything clever.</p>
<p>First, set your holiday hours. In your Business Profile, go to <i>Edit profile</i> &gt; <i>Hours</i> &gt; <i>Special hours</i> and add Jan. 1, per {SRC['hours']}. People searching “open now” in Spring or Cypress on New Year’s morning will skip a profile that might be wrong. While you’re there, add Jan. 18 if you close for MLK Day.</p>
<p>Second, email the people who bought from you in 2025 or early 2026 and haven’t been back. In our experience a win-back email to past customers costs nothing and outperforms a cold ad in the first week of January, when ad auctions fill with gyms and diet brands.</p>
<p><b>Ready-to-use example (Business Profile post, gym or studio):</b><br>
“New year, same us. We’re open 7 a.m. to noon on Jan. 1 and regular hours from Jan. 2. First class is on us for anyone new to [studio name] through Jan. 31. Book on our site or call [phone].”</p>
<p><b>Ready-to-use example (win-back email, any service business):</b><br>
Subject: “It’s been a while, [first name]”<br>
“We haven’t seen you since [month]. If something wasn’t right, reply and tell us. If life just got busy, here’s [offer] through Jan. 31. Book in two minutes: [link]. [Owner name], [business], The Woodlands.”</p>
<p>Signed by a real person, sent from a real inbox, short enough to read on a phone. That’s the whole trick.</p>"""),

            ("2. Jan. 7 and Jan. 14: rodeo lineup day and ticket day", f"""<p>RODEOHOUSTON runs March 2 to 21, 2027. The concert lineup is announced Thursday, Jan. 7, and individual tickets go on sale Thursday, Jan. 14, per {SRC['rodeo']}. For a lot of Houston families, ticket day is when “rodeo season” starts, six weeks before the gates open.</p>
<p>That gives you two easy content days. Lineup day is for reacting: people share and argue about the lineup all day. Ticket day is for selling something that goes with a rodeo night: a pre-show dinner, a blowout, boots, a sitter, a ride.</p>
<p><b>Ready-to-use example (Instagram post, Jan. 7, restaurant or bar):</b><br>
“The lineup’s out. Tell us which night you’re going and we’ll hold you a table for the pre-show. Comment your night below, or book at [link]. Rodeo plates start March 2.”</p>
<p><b>Ready-to-use example (email, Jan. 14, salon or boutique):</b><br>
Subject: “Got your tickets? Get your rodeo look booked”<br>
“Rodeo tickets went on sale today, and our March Saturdays fill first. Book a rodeo blowout or braid for any night March 2-21: [link]. Gift card bundles for a rodeo night out: [link].”</p>
<p>The Downtown Rodeo Parade follows on Saturday, Feb. 27, per {SRC['parade']}. Our {L('/blog/rodeo-season-marketing-houston-the-woodlands/', 'rodeo season marketing guide')} has the full plan from here to closing night.</p>
<!--fig:rodeo-->"""),

            ("3. Jan. 13-17: Houston Marathon weekend", f"""<p>The Chevron Houston Marathon and Aramco Houston Half run Sunday, Jan. 17, the We Are Houston 5K is Saturday, Jan. 16, and race weekend activity starts Jan. 13, per {SRC['marathon']}. Organizers expect around 40,000 participants. Plenty of them are from out of town, staying downtown, eating huge dinners and limping into Monday.</p>
<p>The businesses that win this weekend are close to downtown and show up on “near me” searches: restaurants with big pasta plates, recovery studios, massage, physical therapy, chiropractors and anyone selling compression socks. If you’re in The Woodlands or Sugar Land, the local runners still need you on Monday and Tuesday.</p>
<p><b>Ready-to-use example (Google Ads, Search, radius around downtown, Jan. 13-19):</b></p>
<ul>
<li>Keywords: “sports massage near me”, “post marathon massage houston”, “ice bath houston”, “physical therapy downtown houston”, “pasta restaurant downtown houston”</li>
<li>Negatives: “jobs”, “school”, “certification”, “free”, “results”, “course map”, “registration”</li>
<li>Headline 1: Post-Race Recovery Downtown</li>
<li>Headline 2: Open Sunday After the Race</li>
<li>Description: “Sports massage and cold plunge 1 mile from the finish. Book a slot for Sunday or Monday. Runners get [offer].”</li>
</ul>
<p>Set your ad schedule to run hardest Saturday afternoon through Monday, and put your Sunday hours in your Business Profile. If you’ve never set up a Search campaign, our {L('/blog/small-business-guide-google-ads-2026/', 'small business guide to Google Ads')} covers the basics, and {L('/blog/negative-keywords-list-houston-service-businesses/', 'our negative keyword list')} saves you the obvious waste.</p>
<!--fig:map-->"""),

            ("4. Jan. 18: MLK Day, a long weekend with open calendars", f"""<p>Martin Luther King Jr. Day is Monday, Jan. 18, 2027. Banks, government offices and many schools close, which makes it a three-day weekend for a lot of Houston families. Check your local district’s calendar rather than assuming.</p>
<p>Two honest ways to use it. Appointment businesses (dentists, pediatricians, groomers, auto shops) can fill Monday with people who are off work and finally have time. And businesses that want to mark the day should do something real: volunteer, sponsor a local service project, or highlight a community partner. A “MLK Day Sale!” banner reads badly to most customers, and we’d skip it.</p>
<p><b>Ready-to-use example (text to existing customers, Jan. 14):</b><br>
“Off on Monday, Jan. 18? We’re open 8-4 and have [number] openings for [service]. Reply YES and we’ll text you times. Reply STOP to opt out.” Only send texts to customers who opted in; Texas’ rules on marketing texts tightened in 2025, which we cover in our {L('/blog/sms-marketing-small-business-texas-rules/', 'SMS rules post')}.</p>
<p><b>Ready-to-use example (social post):</b><br>
“Our team is spending Saturday, Jan. 16 with [local organization] in [Conroe / Third Ward / Pasadena]. If you want to join us, details here: [link].” Only post it if it’s true.</p>"""),

            ("5. Late January: tax season for CPAs, bookkeepers and advisors", f"""<p>The IRS hadn’t announced its 2027 opening day when we wrote this. For reference, the 2026 filing season opened {SRC['irs26']}, and {SRC['irs27']} told taxpayers to get ready now. W-2s and most 1099s go out at the end of January. That’s the week your phone starts ringing, so your ads should be live the week before.</p>
<p>There’s a useful content angle in that IRS reminder: payment apps and online marketplaces generally issue Form 1099-K when payments exceed $20,000 and 200 transactions, per {SRC['irs27']}. Side-hustle sellers in Katy and Pearland who got one will be searching. So will people confused by the new law changes the IRS flagged.</p>
<p><b>Ready-to-use example (Google Ads, CPA firm in The Woodlands):</b></p>
<ul>
<li>Keywords: “cpa the woodlands”, “small business tax preparer near me”, “1099-k tax help”, “bookkeeper spring tx”</li>
<li>Negatives: “irs jobs”, “free file”, “turbotax”, “how to become a cpa”</li>
<li>Headline: Local CPA for Small Businesses | Book a Tax Call</li>
<li>Landing page headline: “Got a 1099-K or a new business this year? We’ll sort it before April 15.”</li>
</ul>
<p>Tax firms should also stop advertising for new returns before capacity runs out. Decide your cutoff in January, and when you hit it, switch the campaign to extensions and next-year planning. Our {L('/blog/cpa-accounting-firm-marketing-houston/', 'CPA and accounting firm marketing guide')} goes deeper.</p>"""),

            ("6. All month: have a freeze campaign ready to switch on", f"""<p>Houston’s average last freeze at the official site near Bush Intercontinental is around Feb. 15, and around Jan. 26 at Hobby, per {SRC['lastfreeze']}. The average first freeze arrives in early December, per {SRC['firstfreeze']}. So January is squarely in the window, and in our experience a hard-freeze forecast turns plumbing and HVAC demand on within the same day.</p>
<p>Build the campaign now, pause it, and switch it on the afternoon the forecast turns. Same for a Business Profile post and a text to your maintenance-plan customers.</p>
<p><b>Ready-to-use example (paused Search ad, plumber):</b><br>
Headline: “Burst Pipe? Same-Day Plumber” / “Serving Spring, Conroe &amp; The Woodlands”<br>
Description: “Licensed plumbers on call through the freeze. Call now and talk to a person, not a voicemail.”</p>
<p><b>Ready-to-use example (text to opted-in customers, day before a freeze):</b><br>
“Freeze tonight in [area]. Cover outdoor faucets, drip indoor taps, know where your main shut-off is. If a pipe bursts, call [phone]; we’re answering all night.”</p>
<!--fig:freeze-->"""),

            ("7. Mid-January: Lunar New Year preorders for Feb. 6", f"""<p>Lunar New Year falls on Saturday, Feb. 6, 2027, the Year of the Goat, per {SRC['lny']}. In Houston the celebrations center on Bellaire Boulevard in Chinatown and spread through Sugar Land, Katy and Pearland. Bakeries, restaurants, florists, salons and jewelers get orders, but families plan early. Your announcement should go out by mid-January, with a firm order cutoff.</p>
<p>Get the details right before you get loud. Goat imagery is fine; a dragon from a stock library is not. Our post on {L('/blog/asian-american-marketing-houston/', 'Asian American marketing in Houston')} covers language and cultural basics worth checking.</p>
<p><b>Ready-to-use example (Instagram and Business Profile post, bakery):</b><br>
“Lunar New Year preorders are open. Pineapple cakes, [item] and gift boxes for Feb. 6. Order by Feb. 1 for pickup Feb. 4-6 at our [Sugar Land] shop. Link in bio.”</p>
<!--fig:lny-->
<p>And Valentine’s Day is Sunday, Feb. 14. The National Retail Federation put 2026 Valentine’s spending at $29.1 billion, per {SRC['nrf']}. If you’re a restaurant, florist or jeweler, your Valentine’s reservations and preorders should open the last week of January, right as the Lunar New Year rush ends.</p>"""),

            ("Which January marketing ideas work best for a slow month?", f"""<p>Not every Houston business gets a lift from rodeo tickets or a marathon. If January is just slow for you (many contractors, retailers and B2B firms say so), three ideas work regardless of the calendar.</p>
<p><b>Ask for the reviews you didn’t ask for in December.</b> Send every December customer the same short request with a direct link. No rewards, no staff names; our guide to the {L('/blog/fake-reviews-rule-local-businesses/', 'FTC fake reviews rule')} explains why.</p>
<p><b>Sell the annual plan.</b> January is when people budget. Home service companies can sell maintenance memberships for the year; our {L('/blog/maintenance-plan-membership-marketing-home-services/', 'maintenance plan marketing guide')} has pricing and scripts.</p>
<p><b>Fix the leaks.</b> Test your contact form, call your own number after hours, check that your Business Profile hours are right. If the phone has gone quiet, read {L('/blog/why-is-my-business-phone-not-ringing/', 'why your business phone isn’t ringing')} before you spend on ads.</p>
<!--fig:mistakes-->"""),

            ("How to pick your two January ideas", f"""<p>You don’t need all seven. Most small businesses should run two: one tied to a date your customers care about and one that works the list you already have.</p>
<!--fig:pick-->
<p>A restaurant near downtown takes marathon weekend and the rodeo lineup. A plumber in Conroe takes the freeze campaign and annual plans. A CPA in The Woodlands takes tax season and the win-back email. A bakery in Sugar Land takes Lunar New Year and Valentine’s preorders. Whatever you pick, write it on the calendar with a start date a week earlier than feels necessary. Our {L('/blog/seasonal-marketing-greater-houston/', 'guide to Houston’s marketing seasons')} shows how January fits into the rest of the year.</p>
<p>If you want a senior strategist to pick your two January plays with you and build the ads, posts and emails around them, <a href="/contact/">get in touch</a> and tell us what you sell and which date matters most.</p>"""),
        ],
        "faq": [
            ("When is the Houston Marathon in 2027?",
             "The Chevron Houston Marathon and the Aramco Houston Half Marathon run on Sunday, January 17, 2027. The We Are Houston 5K is Saturday, January 16, and race weekend activity begins January 13. Organizers expect around 40,000 participants. Businesses near downtown should have ads and updated Business Profile hours live by the Wednesday before the race."),
            ("When do Houston Rodeo 2027 tickets go on sale?",
             "Individual RODEOHOUSTON tickets go on sale Thursday, January 14, 2027, one week after the concert lineup is announced on January 7. The rodeo runs March 2 through 21 at NRG Park, and the Downtown Rodeo Parade is February 27. Businesses with a rodeo-season offer should post on lineup day and send their email or promotion on ticket day."),
            ("What marketing should a small business do in January?",
             "Start with what costs nothing: update holiday hours on Google, email lapsed customers with a reason to come back, and ask December customers for reviews. Then pick one or two date-driven campaigns that fit your customers, such as marathon weekend, rodeo tickets, MLK Day appointments, tax season or Lunar New Year, and launch each about a week before the date."),
            ("Is MLK Day a good day for a sale?",
             "For most small businesses we would skip a discount-driven MLK Day sale, because many customers find it tone-deaf. A better use of the day is practical: appointment businesses can fill Monday openings for people who are off work, and businesses that want to recognize the holiday can volunteer or support a local organization and share that honestly."),
            ("When should I start Lunar New Year marketing for February 6, 2027?",
             "Announce preorders and reservations by mid-January, with a firm order cutoff about five days before February 6. Families in Sugar Land, Katy, Pearland and along Bellaire Boulevard plan gatherings and gift boxes early. Check cultural details like the zodiac animal, which is the goat for 2027, before you publish anything."),
        ],
        "figures": {
            "dates": {
                "type": "stats",
                "title": "Four January 2027 dates to plan around",
                "stats": [["Jan 7", "RODEOHOUSTON lineup announced"], ["Jan 14", "Rodeo tickets on sale"], ["Jan 17", "Houston Marathon and Half"], ["Feb 6", "Lunar New Year, Year of the Goat"]],
                "note": "Sources: Fox 26, ABC13, Royal Museums Greenwich",
                "alt": "Key January 2027 marketing dates for Houston and The Woodlands small businesses",
                "caption": "Three of the four land within ten days. Plan them in the same sitting.",
            },
            "rodeo": {
                "type": "steps",
                "title": "From lineup day to opening night",
                "sub": "A simple rodeo-season content run",
                "steps": [["Jan. 7", "React to the lineup. Ask which night people picked."], ["Jan. 14", "Ticket day. Send the offer email and post the booking link."], ["Late January", "Retarget people who engaged with either post."], ["Feb. 27", "Parade day. Post hours and a parade-day special."], ["March 2-21", "Run the offer. Swap creative every week."]],
                "alt": "Timeline of rodeo season marketing steps for Houston and The Woodlands businesses from January lineup day to March",
                "caption": "Ticket day is the closest thing Houston has to a second New Year for restaurants and salons.",
            },
            "map": {
                "type": "map",
                "title": "Where January happens",
                "sub": "Marathon downtown, Lunar New Year southwest, freezes everywhere",
                "highlight": ["Bellaire", "Sugar Land", "Katy", "Pearland", "The Woodlands", "Conroe"],
                "alt": "Map of Greater Houston showing where January 2027 marketing opportunities are, from downtown to Sugar Land and The Woodlands",
                "caption": "Tight radius targeting for event weekends; wide targeting for freeze campaigns.",
            },
            "freeze": {
                "type": "checklist",
                "title": "Freeze kit to build now, use later",
                "sub": "For plumbers, HVAC, pool and irrigation companies",
                "items": ["Paused Search ad group: burst pipe, no heat, frozen pipes", "Freeze landing page with a click-to-call button", "Business Profile post drafted with after-hours number", "Opted-in customer text written and approved", "On-call schedule for the first freeze night", "Budget cap you can raise in one click"],
                "alt": "Checklist of freeze emergency marketing prep for Houston and The Woodlands home service businesses in January",
                "caption": "The ad that goes live in an hour beats the perfect ad that goes live in two days.",
            },
            "lny": {
                "type": "funnel",
                "title": "Lunar New Year preorders, backward",
                "stages": [["Announce preorders", "Jan. 11-15"], ["Reminder post and email", "Jan. 25"], ["Order cutoff", "Feb. 1"], ["Pickup window", "Feb. 4-6"], ["Lunar New Year", "Sat., Feb. 6"]],
                "note": "Our suggested timeline",
                "alt": "Funnel timeline for Lunar New Year 2027 preorder marketing for Houston and Sugar Land bakeries and restaurants",
                "caption": "A firm cutoff sells more than an open-ended “order anytime.”",
            },
            "mistakes": {
                "type": "compare",
                "title": "Two January ads",
                "left": {"title": "Gets scrolled past", "items": ["“New Year, New You!”", "No date, no deadline", "Stock photo of fireworks", "Sends to the homepage", "Runs all month unchanged"]},
                "right": {"title": "Gets booked", "items": ["Names the date: “Off Jan. 18?”", "Offer ends Jan. 31", "Photo of your team or space", "Sends to one booking page", "New ad for each date"]},
                "alt": "Comparison of weak and strong January ads for Houston and The Woodlands small businesses",
                "caption": "Specific beats clever every January, when every feed is full of resolutions.",
            },
            "pick": {
                "type": "bars",
                "title": "How early to launch each January idea",
                "sub": "Days before the date",
                "items": [["Lunar New Year preorders", 24, "24 days"], ["Tax season ads", 10, "10 days"], ["Marathon weekend ads", 5, "5 days"], ["MLK Day booking text", 4, "4 days"], ["Ticket-day email", 1, "Same day"], ["Freeze campaign", 0.5, "Forecast day"]],
                "highlight": [0],
                "note": "Illustrative example: our suggested lead times",
                "alt": "Bar chart of suggested lead times for January 2027 marketing ideas for Houston and The Woodlands businesses",
                "caption": "Order-ahead products need the longest runway. Emergencies need none, only preparation.",
            },
        },
    },
]
