"""Batch 22 (module v_g): a verdict-plus-how-to on Google Business Profile posts for Houston and The Woodlands
businesses, and a copy-and-edit negative keyword list for Houston service businesses running Google Ads.

Research, posts post: Google Business Profile Help, "Create & manage posts" (Update, Offer and Event types; Posts >
Add post; scheduling and the "Repeats" dropdown; "Posts older than 6 months are archived unless a date range is set";
featured posts limited to single-location food and drink businesses in the US and four other countries); Google's
posts content policy (posts with unverified phone numbers, emails or social handles may be removed; use the Call now
button; hotels can't create Offer posts); Search Engine Roundtable, Sept. 25, 2026, on that contact-information change;
Search Engine Roundtable, July 2022, on the six-month highlight window; Google's "How to improve your local ranking"
page (relevance, distance, prominence; no mention of posts); Whitespark's 2026 Local Search Ranking Factors (published
Nov. 6, 2025: frequency of posts ranked 148th, keywords in posts 160th, quantity 168th for pack/Maps; top factors
primary category, proximity, keywords in business title); Sterling Sky's nine-week posting test (3 listings, 441
keywords each, "no measurable impact on rankings in the local pack"; average post CTR about 0.5% per the author's
comment); Sterling Sky's post-performance study (Feb. 2023, roughly 2021 data: offer posts 3.06 clicks vs. 0.76 for
updates, titled posts 1.90 vs. 0.99, photos with text 2.03 vs. 0.59, specials 6.04 vs. reviews 0.71; update-post
duration changed from 7 to 183 days in Jan. 2021); Google's Business Profile photo tips (JPG or PNG, 10 KB to 5 MB,
720 x 720 recommended, 250 x 250 minimum, no heavy filters or AI alteration); Slowtwitch on IRONMAN Texas (April 24,
2027); NOAA on hurricane season dates. Google publishes no post character limit on its help page, so we left the
commonly quoted 1,500 figure out.

Research, negative keywords post: Google Ads Help "About negative keywords" (negative broad, phrase and exact
behavior; negatives don't match close variants, plurals or synonyms; misspellings and casing handled; 16-word rule;
allowed symbols); "About negative keyword lists" (5,000 keywords per list, 20 lists per account, account-level list up
to 1,000); "Set up and apply negative keyword lists" (Tools > Exclusion lists > Negative keyword lists > Apply to
campaigns); "Get negative keyword ideas using the search terms report" (Campaigns > Insights and reports > Search
terms > Add as negative keyword; exact match by default); "About advanced location options" (Presence or interest is
the default); "Optimize Google Ads with AI Max for Search campaigns" (search term matching uses broad match and
keywordless technology; negatives at account, campaign or ad group level still block; brand exclusions are campaign
level; "AI Max" shows as a match type with a source column); Search Engine Roundtable, March 12, 2025 (PMax negative
keyword cap raised from 100 to 10,000 per campaign); Search Engine Land on brand settings moving under AI Max (May 27,
2025); Search Engine Roundtable, Aug. 7, 2026 (ACA and campaign-level broad match campaigns upgraded to AI Max from
Sept. 1, 2026); Search Engine Journal, Nov. 18, 2026 (DSA migrates in February 2027; Mike Ryan's analysis that more
than 25% of impressions attributed to exact match keywords in AI Max campaigns came through search term matching);
TDLR's air conditioning and refrigeration technician page; TSBPE license types. TDLR's and TSBPE's home pages could
not be fetched directly, so we link the pages search returned. We left out any claim about the exact privacy
threshold in the search terms report, because Google doesn't publish one.
"""

A = lambda url, name: f'<a href="{url}" target="_blank" rel="noopener">{name}</a>'  # noqa: E731

SRC = {
    # posts post
    "gposts": A("https://support.google.com/business/answer/7342169?hl=en", "Google’s help page on posts"),
    "gpolicy": A("https://support.google.com/business/answer/7213077?hl=en", "Google’s posts content policy"),
    "serphone": A("https://www.seroundtable.com/unverified-contact-information-google-posts-42159.html", "Search Engine Roundtable"),
    "ser6mo": A("https://www.seroundtable.com/google-posts-expire-after-six-months-33726.html", "Search Engine Roundtable"),
    "grank": A("https://support.google.com/business/answer/7091", "Google’s own explanation of local ranking"),
    "wsp": A("https://whitespark.ca/local-search-ranking-factors/", "Whitespark’s 2026 Local Search Ranking Factors"),
    "sstest": A("https://www.sterlingsky.ca/do-google-posts-impact-ranking/", "Sterling Sky’s nine-week test"),
    "ssstudy": A("https://www.sterlingsky.ca/google-posts/", "Sterling Sky’s study of post performance"),
    "gphoto": A("https://support.google.com/business/answer/6123536", "Google’s photo guidance"),
    "ironman": A("https://www.slowtwitch.com/triathlon/ironman-releases-full-2027-american-and-canadian-race-schedule/", "IRONMAN’s 2027 schedule, via Slowtwitch"),
    "noaa": A("https://www.noaa.gov/news-release/noaa-predicts-below-normal-2026-atlantic-hurricane-season", "NOAA"),
    # negative keywords post
    "negs": A("https://support.google.com/google-ads/answer/2453972?hl=en", "Google’s negative keyword help page"),
    "neglists": A("https://support.google.com/google-ads/answer/2453983?hl=en", "Google’s page on negative keyword lists"),
    "applylists": A("https://support.google.com/google-ads/answer/7449003?hl=en", "Google’s setup instructions"),
    "str": A("https://support.google.com/google-ads/answer/7102466", "Google’s search terms report guide"),
    "geo": A("https://support.google.com/google-ads/answer/1722038?hl=en", "Google’s location options page"),
    "aimax": A("https://support.google.com/google-ads/answer/15910187", "Google’s AI Max help page"),
    "pmax10k": A("https://www.seroundtable.com/google-ads-negative-keywords-10000-39044.html", "Search Engine Roundtable"),
    "brandmove": A("https://searchengineland.com/google-ads-brand-controls-ai-max-new-search-campaigns-458954", "Search Engine Land"),
    "aimig": A("https://seroundtable.com/google-ads-migrate-ai-max-sep1-41829.html", "Search Engine Roundtable"),
    "sej": A("https://searchenginejournal.com/google-ads-ai-max-is-making-more-decisions-for-you-heres-what-to-audit-now/596972", "Search Engine Journal"),
    "tdlr": A("https://www.tdlr.texas.gov/acr/technician-apply.htm", "TDLR"),
    "tsbpe": A("https://tsbpe.texas.gov/license-types", "the Texas State Board of Plumbing Examiners"),
}

L = lambda href, text: f'<a href="{href}">{text}</a>'  # noqa: E731

PRE = '<div class="tbl bp-tbl"><pre style="margin:0;padding:18px;font-size:13px;line-height:1.55;background:rgba(255,255,255,.04);border-radius:12px;white-space:pre-wrap"><code>'
ENDPRE = '</code></pre></div>'

POSTS = [
    # ------------------------------------------------------------------ post 1: GBP posts verdict + how-to
    {
        "slug": "google-business-profile-posts-do-they-work",
        "title": "Do Google Business Profile Posts Help? What Houston Businesses Should Post (and Skip)",
        "seo_title": "Do Google Business Profile Posts Help? Houston Guide",
        "desc": "Do Google Business Profile posts help rankings or just customers? What tests show, and what Houston and The Woodlands businesses should post and skip.",
        "category": "Local marketing",
        "icons": ["Google Business Profile", "Google", "Google Analytics"],
        "art": "b3",
        "hero": "pins",
        "hero_alt": "Illustration of map pins for Google Business Profile posts for Houston and The Woodlands businesses",
        "related": ["google-business-profile-number-one-asset", "rank-in-google-map-pack-houston", "complete-guide-google-reviews"],
        "sections": [
            (None, f"""<p>Our verdict, up front: Google Business Profile posts are worth about 15 minutes a week, and not much more.</p>
<p><b>Do Google Business Profile posts help?</b> They help customers more than they help rankings. Independent tests have found no measurable ranking lift from posting, and Google doesn’t list posts among its local ranking factors. But a good Offer or Event post can tip a Houston or The Woodlands searcher who is already looking at your profile into calling you instead of the next business.</p>
<p>So treat posts as a sales tool sitting on your listing, not an SEO lever. That changes what you post, how often, and what you skip. The rest of this page covers the three post types, what the evidence says, what to post by season in Greater Houston, and a weekly routine short enough that you’ll actually keep doing it.</p>
<!--fig:verdict-->
<p>If your profile itself still needs work (categories, services, hours, reviews), fix that first. Our guide to why the {L('/blog/google-business-profile-number-one-asset/', 'Google Business Profile is your number one local asset')} covers the setup, and the {L('/blog/rank-in-google-map-pack-houston/', 'map pack ranking guide')} covers what actually moves rankings. This post sticks to posts.</p>"""),

            ("What are Google Business Profile posts, exactly?", f"""<p>Posts are short updates that appear on your Business Profile in Google Search and Maps, usually in an updates section of the listing. Per {SRC['gposts']}, there are three types:</p>
<ul>
<li><b>Update.</b> A description, a photo or video, and an optional button (Book, Order online, Learn more, Call now and so on). The general-purpose post.</li>
<li><b>Offer.</b> Needs a title plus start and end dates and times. Google adds a “View offer” button automatically. Optional coupon code, link and terms.</li>
<li><b>Event.</b> Needs a title and start and end dates. If you skip the times, Google shows the event as lasting 24 hours on those dates.</li>
</ul>
<p>To make one: open your Business Profile (search your business name on Google while signed in, or use the Google Maps app), select <b>Posts</b>, then <b>Add post</b>, and pick Update, Offer or Event. You can schedule a post for later or set it to repeat with the <b>Repeats</b> dropdown, which is the most useful feature most owners never touch.</p>
<p>Two rules trip people up. First, Google may remove posts that include unverified contact details, meaning phone numbers, email addresses or social handles typed into the text, per {SRC['gpolicy']}. Google tightened that wording in September 2026, per {SRC['serphone']}. Use the <b>Call now</b> button instead; it uses the verified number on your profile. Second, hotels can’t create Offer posts at all, or any post that mentions a deal or discount. A Woodlands hotel near the Waterway can post about events and amenities, but promotions belong somewhere else.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Post type</th><th>Best for</th><th>Required fields</th><th>How long it shows</th></tr></thead>
<tbody>
<tr><td>Update</td><td>News, new service, seasonal reminder, project photo</td><td>Description or photo</td><td>Archived after 6 months unless you set dates</td></tr>
<tr><td>Offer</td><td>A real discount or limited-time deal</td><td>Title, start and end date and time</td><td>Until the end date you set</td></tr>
<tr><td>Event</td><td>Workshops, open houses, tastings, race-weekend hours</td><td>Title, start and end date</td><td>Until the event ends</td></tr>
</tbody></table></div>"""),

            ("How long do Google posts stay up?", f"""<p>Longer than most people think. Google’s help page says posts older than six months are archived unless a date range is set. That’s a big change from the early days, when update posts dropped off after seven days; Google moved updates to roughly six months in January 2021, per {SRC['ssstudy']}, and began emailing owners about the six-month window in 2022, per {SRC['ser6mo']}.</p>
<p>What this means in practice: you don’t need to post every few days to “keep a post live.” One good Offer post that runs for a month does more than four forgettable updates. Offers and Events run until the end date you choose, so set the dates honestly. An offer that ended in October but still shows in December (because someone typed the wrong year) is the kind of thing customers screenshot.</p>"""),

            ("Do Google Business Profile posts help you rank?", f"""<p>Short answer: there’s no good evidence that they do.</p>
<p>Start with Google. {SRC['grank']} says local results are based mainly on relevance, distance and prominence, and it names complete profile information, links and reviews as signals. It doesn’t mention posts.</p>
<p>Then the industry tests. In {SRC['sstest']}, Joy Hawkins published one keyword-focused post a week for nine weeks on three listings in small towns, tracking 441 keywords per location, with no other SEO work going on. Her conclusion: posts “had no measurable impact on rankings in the local pack.” The ranking moves that did happen traced back to other causes, like Google filtering a listing that shared an address.</p>
<p>And the survey data. {SRC['wsp']}, which surveys local SEO practitioners, ranks frequency of posts 148th for map pack ranking, keywords in posts 160th and quantity of posts 168th. The top of that list is what you’d expect: primary category, proximity to the searcher, keywords in the business name, a real address in the city being searched, and being open at the time of the search.</p>
<!--fig:rankfactors-->
<p>We’re not saying posts can never correlate with better rankings. Businesses that post every week also tend to collect reviews, answer messages and keep their hours right, and those things do matter. But if someone sells you a $300-a-month “posting package” as a ranking strategy, you’re paying for the wrong thing. That money is better spent on {L('/blog/complete-guide-google-reviews/', 'getting more Google reviews')} or on {L('/blog/power-of-local-landing-pages/', 'local landing pages')} for each service and town you cover.</p>"""),

            ("So why bother posting at all?", f"""<p>Because the person looking at your profile is usually close to buying. Someone in Spring who taps your listing after searching “AC repair near me” on a 98-degree afternoon has already narrowed it down to three companies. A current post with a clear offer and a real photo is one more reason to pick you.</p>
<p>The same Sterling Sky team studied which posts actually got clicked, in {SRC['ssstudy']}. The data is from around 2021 and the samples were small, so read it as direction, not law. Still, the pattern is sensible:</p>
<!--fig:posttypes-->
<ul>
<li>Offer posts averaged 3.06 clicks, compared with 0.76 for plain updates.</li>
<li>Posts with a title got nearly twice the clicks of posts without (1.90 vs. 0.99).</li>
<li>Posts about specials or discounts drew the most clicks (6.04 on average); posts that just repeated a review drew the fewest (0.71).</li>
<li>Photos with some text on them got about four times the clicks of photos without, and posts without stock photos did far better than posts with them.</li>
</ul>
<p>Hawkins also noted an average post click-through rate of about 0.5% in a comment on her ranking test. That’s low, which is the honest point: posts are a nudge at the bottom of the funnel, not a traffic source. For restaurants there’s one more wrinkle. Google can show featured posts on mobile in place of reviews for single-location food and drink businesses in the US, per {SRC['gposts']}. For a café at Hughes Landing, that makes the post photo the first thing a lot of people see.</p>
"""),

            ("What Houston businesses should post (and what to skip)", f"""<p>Post things that would make a ready-to-buy customer act this week. Skip things that only make you feel busy.</p>
<!--fig:postskip-->
<p><b>Post:</b></p>
<ul>
<li><b>Real offers with an end date.</b> “$89 AC tune-up, booked by May 31” beats “Ask about our specials!” every time. Use the Offer type so it gets the button and the dates.</li>
<li><b>Seasonal readiness.</b> Houston’s seasons are weather. Freeze prep in December and January, AC checks in April, hurricane-season reminders before June 1 (the season runs to Nov. 30, per {SRC['noaa']}), and storm-damage inspections after a big blow.</li>
<li><b>Local events you’re part of.</b> IRONMAN Texas is Saturday, April 24, 2027, in The Woodlands, per {SRC['ironman']}. A massage studio or a breakfast spot near Market Street should have an Event post with race-weekend hours up by the Monday before.</li>
<li><b>Recent work, with a real photo.</b> A finished bathroom in Kingwood, a new roof in Magnolia, a before-and-after patio in Tomball. Name the area, not the customer’s street.</li>
<li><b>Changes customers need to know.</b> New hours, a second location, a service you just added, a holiday closure.</li>
</ul>
<p><b>Skip:</b></p>
<ul>
<li>Inspirational quotes, “Happy Monday” graphics and national-day posts with no offer attached.</li>
<li>Keyword-stuffed text written for Google’s algorithm (“best plumber The Woodlands plumber Spring plumber Conroe”). It doesn’t help rankings and it reads badly.</li>
<li>Your phone number or Instagram handle typed into the text. Use the buttons.</li>
<li>Stock photos. Customers can tell, and the data above says they scroll past.</li>
<li>Copying the same post to every location of a multi-location business without changing the town or the photo.</li>
</ul>"""),

            ("Photos and video for posts", f"""<p>The photo does most of the work. {SRC['gphoto']} for Business Profiles asks for JPG or PNG files between 10 KB and 5 MB, recommends 720 by 720 pixels, and wants images that are sharp, well lit and realistic, without heavy filters or AI alteration. Posts crop images in different ways on phones and desktops, so keep the important part in the center and don’t put text near the edges.</p>
<!--fig:photos-->
<p>Short phone videos work too, and they’re easier than people think: a 15-second clip of a technician explaining what a dirty coil looks like, filmed in a Cypress attic, is more convincing than any graphic. If you shoot a lot of video for social already, our post on {L('/blog/ugc-vs-influencers-creator-content/', 'creator and customer content')} covers how to repurpose it.</p>"""),

            ("A 15-minute weekly Google posts routine", f"""<p>This is the routine we’d hand an office manager. It’s shorter than the general profile routine in our {L('/blog/google-business-profile-number-one-asset/', 'Business Profile guide')} because it only covers posts.</p>
<!--fig:routine-->
<p>Two shortcuts make it stick. Use the <b>Repeats</b> option for anything recurring, like a monthly maintenance-plan reminder. And batch a month of seasonal posts in one sitting at the start of each month, then spend the weekly 15 minutes on one fresh photo post and checking what’s live.</p>
<p>To see whether posts drive anything, add UTM tags to every button link, for example <code>?utm_source=google&amp;utm_medium=organic&amp;utm_campaign=gbp-post-may</code>, so visits show up separately in GA4. Our guide to {L('/blog/track-form-submissions-phone-calls-ga4-google-ads/', 'tracking calls and form fills in GA4')} covers the rest. Then judge posts the way you’d judge any ad: by calls and bookings, not by how many you published.</p>"""),

            ("Example posts for a Woodlands-area business", f"""<p>Here’s what a month could look like for a few kinds of businesses north of Houston. These are illustrations we wrote for this page, not real client posts. Replace the brackets with your details.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Business</th><th>Type</th><th>Title</th><th>Text (first lines matter most)</th><th>Button</th></tr></thead>
<tbody>
<tr><td>HVAC company, Spring and The Woodlands</td><td>Offer</td><td>Spring AC tune-up, [your price]</td><td>Book before the first 95-degree week. 21-point check, coil rinse and refrigerant check. Ends May 31.</td><td>View offer</td></tr>
<tr><td>Restaurant at Hughes Landing</td><td>Event</td><td>IRONMAN weekend hours</td><td>Open at 6 a.m. Saturday, April 24, for athletes and families. Big breakfast plates, coffee to go.</td><td>Order online</td></tr>
<tr><td>Dental practice, Sterling Ridge</td><td>Update</td><td>Now seeing new patients Saturdays</td><td>Saturday appointments start in February. Most PPO plans accepted; we’ll check yours before your visit.</td><td>Book</td></tr>
<tr><td>Roofer serving Conroe and Magnolia</td><td>Update</td><td>Storm damage? Check before you call insurance</td><td>After hail or high wind, we’ll photograph your roof and tell you honestly if it’s worth a claim.</td><td>Call now</td></tr>
<tr><td>Med spa on Lake Robbins Drive</td><td>Offer</td><td>New client facial, [your price]</td><td>First-visit price for new clients, booked online through Jan. 31. One per person.</td><td>View offer</td></tr>
</tbody></table></div>
<p>Notice what’s missing: no phone numbers in the text, no hashtags, no “best in town.” Each one gives a reason to act and a date to act by. If you’re in a regulated field (dental, medical, legal), keep offers within your board’s advertising rules; a post is still an advertisement.</p>
<!--fig:map-->
<p>For multi-location businesses, write each post for its own town. A Kingwood post can mention the Kingwood Town Center area and a Tomball post can mention Old Town Tomball. That small change reads as local because it is local.</p>"""),

            ("Mistakes we see on Houston profiles", f"""<ul>
<li><b>Posting to fix a ranking problem.</b> If you dropped out of the map pack, look at categories, reviews, your address and suspensions first. Posts won’t pull you back.</li>
<li><b>Letting a hurricane or freeze pass without a post.</b> When half of Montgomery County is wondering who’s open, a same-day “We’re open, generators running, here’s how to reach us” update is the most useful post you’ll write all year. Our {L('/blog/hurricane-season-marketing-playbook-houston-the-woodlands/', 'hurricane season playbook')} has the full checklist.</li>
<li><b>Expired offers left running.</b> Set end dates, and check what’s live once a week.</li>
<li><b>Posts rejected without anyone noticing.</b> Google shows a status for each post: Live, Pending or Not approved. A rejected post just sits there.</li>
<li><b>Outsourcing to a tool that auto-posts generic content.</b> A dozen AI-written “5 tips for summer” posts on a Pearland plumber’s profile helps no one, and Google’s own guidance asks for realistic, unaltered imagery.</li>
</ul>
<p>Posts also feed what people see in AI answers less than you might hope; reviews, your website and third-party mentions carry more weight there. Our post on {L('/blog/ai-overviews-local-search-houston/', 'AI Overviews and local search in Houston')} goes into that.</p>
<p>We manage Business Profiles alongside the websites and local SEO work our {L('/services/web-design-seo-pr/', 'web design and SEO team')} does for businesses across Houston and The Woodlands. If you want a senior strategist to look at your profile and your goals and build a plan that spends your time where it counts, <a href="/contact/">get in touch</a>.</p>"""),
        ],
        "faq": [
            ("How often should I post on my Google Business Profile?",
             "Once a week is plenty for most Houston-area businesses, and once a month can work if each post is a strong offer or event with a date range. Posts stay visible for about six months unless you set dates, so frequency matters less than it used to. Spend the time on posts that give a reason to call this week, and use the scheduling and Repeats options so the routine doesn’t depend on someone remembering."),
            ("Why was my Google Business Profile post rejected?",
             "The most common reason now is contact information typed into the text. Google may remove posts with unverified phone numbers, email addresses or social media handles, so use the Call now or Learn more button instead. Other causes include content that breaks Google’s prohibited and restricted content rules, offers posted by hotels, and posts on profiles that aren’t verified yet. Check the post status in the Posts section, edit and resubmit."),
            ("Can I schedule Google Business Profile posts in advance?",
             "Yes. When you create a post from the Posts section of your profile, you can schedule it for a later date or set a recurring schedule with the Repeats dropdown. That makes it easy to load a month of seasonal posts at once, such as freeze reminders in December or AC tune-up offers in April, and spend your weekly time on one fresh photo post instead of starting from zero."),
            ("Do Google posts show up in the Google Maps app?",
             "Yes. Live posts appear on your Business Profile in both Google Search and Google Maps, usually in an updates section of the listing. For some single-location food and drink businesses in the US, Google may also feature a post on mobile in the spot where reviews normally show. Pending or rejected posts don’t appear anywhere, so check the status after you publish."),
            ("Should I hire someone just to post on my Google Business Profile?",
             "Usually not. Posting takes about 15 minutes a week and tests show it doesn’t move rankings, so paying a monthly fee for posts alone is rarely good value. It makes more sense to have someone manage the whole profile, including reviews, categories, photos, hours and tracking, along with your website and local landing pages. That combination is what actually affects how often your business shows up and gets chosen."),
        ],
        "figures": {
            "verdict": {
                "type": "stats",
                "title": "Google posts: the short verdict",
                "stats": [["None", "measurable ranking lift in a nine-week posting test"], ["148th", "post frequency’s rank among map pack factors"], ["6 mo", "how long posts stay up unless dates are set"], ["4x", "clicks for photos with text vs. without"]],
                "note": "Sources: Sterling Sky, Whitespark 2026 Local Search Ranking Factors, Google Business Profile Help",
                "alt": "Stats on whether Google Business Profile posts help rankings and clicks for Houston and The Woodlands businesses",
                "caption": f"Posts help the person already looking at your profile. Data from {SRC['sstest']}, {SRC['wsp']} and {SRC['gposts']}.",
            },
            "rankfactors": {
                "type": "bars",
                "title": "Where posts rank as a map pack factor",
                "sub": "Importance score in Whitespark’s 2026 survey, map pack and Maps",
                "items": [["Primary GBP category (1st)", 227, "227"], ["Proximity to searcher (2nd)", 225, "225"], ["Keywords in business name (3rd)", 223, "223"], ["Frequency of posts (148th)", 55, "55"], ["Keywords in posts (160th)", 49, "49"], ["Quantity of posts (168th)", 43, "43"]],
                "highlight": [3, 4, 5],
                "note": "Source: Whitespark 2026 Local Search Ranking Factors. Rank in parentheses.",
                "alt": "Bar chart of Google Business Profile ranking factors showing posts far below categories and proximity, relevant to Houston and The Woodlands",
                "caption": "Category, proximity and name sit at the top. Posts sit near the bottom of the list.",
            },
            "posttypes": {
                "type": "columns",
                "title": "Average clicks per post, by type",
                "sub": "Sterling Sky study of small-business posts (circa 2021 data)",
                "labels": ["Offer", "Update", "Specials topic", "Review topic"],
                "values": [45.9, 11.4, 90.6, 10.7],
                "highlight": [0, 2],
                "y_label": "Relative clicks",
                "note": "Source: Sterling Sky. Values: offer 3.06, update 0.76, specials 6.04, reviews 0.71 clicks. Small samples; correlation only.",
                "alt": "Column chart of Google Business Profile post clicks by type, showing offers beat updates, for Houston and The Woodlands businesses",
                "caption": f"Offers and specials earn the clicks. From {SRC['ssstudy']}.",
            },
            "postskip": {
                "type": "compare",
                "title": "What to post vs. what to skip",
                "left": {"title": "Skip these", "items": ["Motivational quotes and “Happy Monday”", "Keyword-stuffed text for Google", "Phone numbers typed into the post", "Stock photos", "Offers with no end date"]},
                "right": {"title": "Post these", "items": ["Real offers with a deadline", "Freeze, heat and storm readiness", "Local events and special hours", "Recent jobs with real photos", "New services, hours, locations"]},
                "alt": "Comparison of Google Business Profile posts to skip and posts that work for Houston and The Woodlands businesses",
                "caption": "If it wouldn’t make a ready buyer act this week, skip it.",
            },
            "photos": {
                "type": "checklist",
                "title": "Photo checklist for Google posts",
                "sub": "Based on Google’s Business Profile photo guidance",
                "items": ["JPG or PNG, 10 KB to 5 MB", "Around 720 x 720 pixels or larger", "Shot by you, not stock", "Sharp and well lit, no heavy filters", "No AI alteration", "Key subject centered for cropping", "A few words of text on the image, if useful", "Area named in the caption, not the street"],
                "alt": "Checklist of photo requirements for Google Business Profile posts for Houston and The Woodlands businesses",
                "caption": f"Specs from {SRC['gphoto']}. The rest is what we’ve seen work.",
            },
            "routine": {
                "type": "steps",
                "title": "The 15-minute weekly posts routine",
                "sub": "Every Monday, or whatever day is quietest",
                "steps": [["Check what’s live (2 min)", "Open Posts. Delete or end anything expired, fix anything Not approved."], ["Pick this week’s reason (3 min)", "Weather, an event, a deadline offer or a new service."], ["Grab one real photo (3 min)", "From last week’s jobs or the shop. Center the subject."], ["Write and post (5 min)", "Title, two short sentences, an end date, the right button with a UTM tag."], ["Glance at results (2 min)", "Calls and bookings from GA4 and your call tracking, not post counts."]],
                "alt": "Five-step weekly Google Business Profile posting routine for Houston and The Woodlands small businesses",
                "caption": "Fifteen minutes, once a week. Batch seasonal posts monthly with the Repeats option.",
            },
            "map": {
                "type": "map",
                "title": "One post per town, written for that town",
                "sub": "A business covering the north Houston suburbs",
                "highlight": ["The Woodlands", "Spring", "Conroe", "Magnolia", "Tomball", "Kingwood"],
                "alt": "Map of The Woodlands, Spring, Conroe, Magnolia, Tomball and Kingwood for local Google Business Profile posts north of Houston",
                "caption": "Each location’s profile gets its own photo and its own local detail.",
            },
        },
    },

    # ------------------------------------------------------------------ post 2: negative keyword list
    {
        "slug": "negative-keywords-list-houston-service-businesses",
        "title": "Negative Keyword List for Houston Service Businesses (Copy, Paste, Then Edit)",
        "seo_title": "Negative Keyword List for Houston Service Businesses",
        "desc": "A copy-and-edit negative keyword list for Houston service businesses: universal terms, place-name traps, HVAC, plumbing, roofing, legal and dental lists.",
        "category": "Paid ads",
        "icons": ["Google Ads", "Google", "Microsoft Ads"],
        "art": "b2",
        "hero": "filter",
        "hero_alt": "Illustration of a filter for negative keyword lists for Houston and The Woodlands service businesses",
        "related": ["google-ads-not-converting-clicks-no-calls", "small-business-guide-google-ads-2026", "google-ads-cost-per-click-houston-benchmarks"],
        "sections": [
            (None, f"""<p>Picture a plumbing company in Spring, Texas, bidding on “plumber spring tx.” The first search terms report comes back with “spring branch tx plumber,” “plumber salary texas,” “box spring frame repair” and “how to fix a running toilet.” Spring Branch is a Houston neighborhood, and also a small town near San Antonio. At best, one or two of those clicks were ever going to call.</p>
<p><b>What is a negative keyword list?</b> It’s a saved list of words and phrases that tells Google Ads never to show your ads for searches containing them. For a Houston service business, a good list blocks job seekers, DIYers, free-seekers, wrong-city searches and unrelated meanings of your town or trade name. Build one shared list, apply it to every campaign, then add to it weekly.</p>
<p>Below is the list we’d start from, organized so you can copy each block straight into Google Ads. Then edit it. Every list here has a few terms that would hurt some businesses, and we flag those. If your clicks aren’t turning into calls for other reasons, start with {L('/blog/google-ads-not-converting-clicks-no-calls/', 'why Google Ads clicks don’t become calls')}; negatives fix one cause, not all of them.</p>
<!--fig:limits-->"""),

            ("How negative keyword match types work (they’re stricter than you think)", f"""<p>Negatives don’t behave like regular keywords. The single most important line on {SRC['negs']} is that negative keywords won’t match close variants or other expansions. Exclude “job” and you haven’t excluded “jobs.” Exclude “flowers” and you haven’t blocked “red flower.” You have to add plurals and synonyms yourself. Misspellings and capitalization are handled for you.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Negative type</th><th>How you type it</th><th>Blocks</th><th>Doesn’t block</th></tr></thead>
<tbody>
<tr><td>Negative broad</td><td>repair manual</td><td>Any search with both words, any order: “manual for ac repair”</td><td>“repair manuals” (plural is a different word)</td></tr>
<tr><td>Negative phrase</td><td>"water heater parts"</td><td>Those words in that order, extra words allowed: “rheem water heater parts houston”</td><td>“parts for water heater”</td></tr>
<tr><td>Negative exact</td><td>[plumbing]</td><td>Only the search “plumbing,” nothing more</td><td>“plumbing near me,” “emergency plumbing”</td></tr>
</tbody></table></div>
<p>Our rule of thumb: use one-word negative broad for words that are never good for you (“salary,” “internship”), phrase for multi-word ideas (“how to,” “katy perry”), and exact for the rare search that’s too vague on its own but fine with modifiers. A few more details from Google: negatives can include ampersands, accents and asterisks, but symbols like ! and @ throw an error; and if a search is longer than 16 words, a negative that appears after the 16th word won’t block it.</p>
<!--fig:matchtypes-->"""),

            ("The universal starter list (every Houston service business)", f"""<p>These are safe for nearly every local service company. Add them as negative broad unless they’re in quotes. Read the job-seeker block twice if you’re actively hiring, because you may want your careers page to show for some of them; run recruiting as its own campaign with its own list.</p>
<p><b>Job seekers and training:</b></p>
{PRE}job
jobs
hiring
career
careers
salary
salaries
wage
wages
hourly
resume
internship
apprentice
apprenticeship
indeed
glassdoor
ziprecruiter
"job description"
"how to become"
school
schools
course
courses
certification
classes{ENDPRE}
<p><b>DIY, research-only and parts buyers:</b></p>
{PRE}"how to"
"how do i"
diy
"do it yourself"
youtube
video
videos
tutorial
manual
manuals
diagram
pdf
reddit
wholesale
supplier
"home depot"
lowes
amazon{ENDPRE}
<p><b>Free and bargain-hunters (edit carefully):</b></p>
{PRE}"free legal advice"
"free clinic"
donate
donation
grant
grants
"government assistance"
"for sale"
used
craigslist{ENDPRE}
<p>Notice that “free” on its own isn’t there. That’s deliberate, and it’s the most common mistake we see, covered below.</p>
<!--fig:universal-->"""),

            ("Houston place-name traps", f"""<p>Greater Houston has a lot of town names that are also ordinary words, celebrity names or places in other states. Google’s default location setting, <b>Presence or interest</b>, can show your ads to people outside your area who search with a location in it, per {SRC['geo']}. Switching to <b>Presence</b> in campaign settings (Locations, then Location options) fixes part of that. The negatives below fix the rest.</p>
<!--fig:map-->
<div class="tbl bp-tbl"><table>
<thead><tr><th>If you target</th><th>Watch for</th><th>Suggested negatives</th></tr></thead>
<tbody>
<tr><td>Spring</td><td>Spring break, box springs, spring cleaning, Spring Branch (also a town near San Antonio)</td><td>"spring break", "box spring", mattress, "spring branch tx" (only if you don’t serve Spring Branch in Houston)</td></tr>
<tr><td>Katy</td><td>Katy Perry, the Katy Trail in Dallas</td><td>"katy perry", "katy trail", dallas</td></tr>
<tr><td>Humble</td><td>Humble Bundle, humble pie, the word itself</td><td>"humble bundle", "humble pie"</td></tr>
<tr><td>Pearland</td><td>Mostly clean, but broad match on “pear” style keywords drifts to fruit and pear trees</td><td>"pear tree", fruit, orchard</td></tr>
<tr><td>Cypress</td><td>Cypress trees, Cypress Hill, Cypress College in California</td><td>"cypress tree", "cypress hill", "cypress college", california</td></tr>
<tr><td>Pasadena</td><td>Pasadena, California, and the Rose Bowl</td><td>california, "rose bowl", caltech</td></tr>
<tr><td>Magnolia</td><td>Magnolia trees, Magnolia Market in Waco and the Magnolia Network</td><td>"magnolia tree", "magnolia market", "magnolia network", waco</td></tr>
<tr><td>Kingwood, Bellaire, Clear Lake</td><td>Kingwood, West Virginia; Bellaire, Ohio; Clear Lake, Iowa</td><td>"west virginia", ohio, iowa</td></tr>
<tr><td>Houston</td><td>Whitney Houston, Sam Houston State, Houston Street in New York, Houston County elsewhere</td><td>"whitney houston", "sam houston state", "houston street", "houston county"</td></tr>
<tr><td>Memorial</td><td>Memorial Day, memorial services, memorial gifts</td><td>"memorial day", funeral, "memorial service"</td></tr>
</tbody></table></div>
<p>Out-of-area city names are worth a block too. If you serve The Woodlands, Conroe and north Houston, you probably don’t want “dallas,” “austin,” “san antonio” or “galveston” searches. Add them as negative broad, and remove any that you actually drive to.</p>"""),

            ("Trade-by-trade negative keyword lists", f"""<p>These sit on top of the universal list. Each block ends with terms we’d think twice about, because they block real customers for some businesses.</p>
<h3>HVAC</h3>
<p>The big one is car AC. “AC repair” matches “car ac repair” all day in Houston in July.</p>
{PRE}car
auto
automotive
vehicle
truck
"window unit"
refrigerator
fridge
"epa 608"
tdlr
"hvac technician"
"hvac school"
"freon price"
"ac unit price"{ENDPRE}
<p>Think twice about “window unit” if you service them, and about “ac unit price,” because some of those shoppers book.</p>
<p>The technician license comes from {SRC['tdlr']}, so “tdlr” searches are mostly people getting licensed, not customers. Our {L('/blog/hvac-marketing-houston-the-woodlands/', 'HVAC marketing guide for Houston and The Woodlands')} covers the rest of the account.</p>
<h3>Plumbing</h3>
{PRE}"plumbing supply"
ferguson
pex
"plumbing code"
"plumbers putty"
tsbpe
"plumbing license"
"journeyman plumber"
"plumbing apprentice"
"toilet seat"
faucet
"water softener salt"{ENDPRE}
<p>Drop “faucet” if you install fixtures.</p>
<p>Plumbing licenses are handled by {SRC['tsbpe']}, which makes “tsbpe” and “journeyman” mostly job-seeker searches. More on the plumbing side in {L('/blog/how-to-get-more-plumbing-service-calls-houston/', 'how to get more plumbing service calls in Houston')}.</p>
<h3>Roofing</h3>
{PRE}"roof rack"
"roof top tent"
"rooftop bar"
"rooftop restaurant"
"roofing nails"
"shingles price per bundle"
"roofing calculator"
"metal roofing supply"
"adjuster jobs"
vaccine
"shingles virus"
"roof coating diy"{ENDPRE}
<p>Yes, “shingles” is also a medical condition, and broad match finds it. After a hailstorm, roofing ad costs in Houston jump; our {L('/blog/roofing-marketing-houston-storm-season/', 'roofing storm-season guide')} covers how to handle that week.</p>
<h3>Legal (personal injury and family law)</h3>
{PRE}"pro bono"
"legal aid"
texaslawhelp
paralegal
"law school"
"bar exam"
"lawyer salary"
"public defender"
"court records"
"case lookup"
"attorney general"
"how to file"
"settlement calculator"{ENDPRE}
<p>Think twice about the last two. “How to file” can be a family law client in the making, and some injured people search for a settlement calculator before they call anyone.</p>
<p>Legal clicks in Houston are some of the most expensive in any account, so every wasted one hurts. See our {L('/blog/law-firm-marketing-houston/', 'law firm marketing guide')} for the bigger picture.</p>
<h3>Dental</h3>
{PRE}"dental assistant"
hygienist
"dental school"
"dental lab"
"dental supply"
"dog teeth"
"cat teeth"
"pet dental"
veterinary
"denture adhesive"
"free dental"
medicaid
"texas health steps"{ENDPRE}
<p>Leave out “free dental” if you run free screenings, and leave out the last two if you accept Medicaid or Texas Health Steps.</p>
<p>The insurance terms are a business decision, not a default. A practice in Humble that takes Medicaid would be throwing away good patients by blocking it. The {L('/blog/dental-marketing-the-woodlands-houston/', 'dental marketing guide')} goes deeper.</p>"""),

            ("Where do negative keyword lists live in Google Ads?", f"""<p>Build shared lists in the shared library so one edit updates every campaign. Per {SRC['applylists']}, the path in the current Google Ads interface is: <b>Tools</b> icon, then <b>Exclusion lists</b> (in the shared library section), then the <b>Negative keywords lists</b> tab. Create a list, paste one keyword per line, save, then check the list and click <b>Apply to campaigns</b>.</p>
<p>The limits, per {SRC['neglists']}: up to 5,000 negative keywords per list and 20 lists per account. There’s also a separate account-level negative list, under Account settings, which holds up to 1,000 terms and applies automatically to eligible Search and Shopping inventory. We put brand-safety and never-ever terms there, and trade-specific terms in shared lists.</p>
<!--fig:structure-->
<p>How we usually organize it for a Houston home services account:</p>
<ul>
<li><b>Account level:</b> job seekers, adult and offensive terms, competitors’ careers pages, obvious out-of-state cities.</li>
<li><b>Shared list “Universal”:</b> the DIY, research and parts blocks above.</li>
<li><b>Shared list per trade:</b> HVAC, plumbing or roofing, applied only to that trade’s campaigns.</li>
<li><b>Shared list “Place traps”:</b> the Houston place-name table, edited for your service area.</li>
<li><b>Campaign or ad group level:</b> cross-negatives that keep campaigns from competing, like “water heater” in the drain-cleaning campaign.</li>
</ul>"""),

            ("How to mine your search terms report (weekly)", f"""<p>A starter list catches the obvious waste. The search terms report catches the waste specific to you. Per {SRC['str']}, go to <b>Campaigns</b>, then <b>Insights and reports</b>, then <b>Search terms</b>. Check the terms you don’t want, click <b>Add as negative keyword</b>, and choose the ad group, the campaign or a negative keyword list.</p>
<p>One trap: negatives added from that report default to exact match. That blocks only that exact search. If the term is “ac repair technician jobs katy,” you almost certainly want “jobs” as a one-word broad negative instead, so edit the term before you save.</p>
<!--fig:mining-->
<p>Google only shows terms that enough people searched, so some of your spend will always sit in rows you can’t see. That’s not a reason to skip the report; it’s a reason to sort by cost, start at the top and work down. In accounts we’ve run, 20 minutes a week for the first two months, then 20 minutes every other week, keeps most service accounts clean.</p>
<!--fig:waste-->"""),

            ("Mistakes that block good traffic", f"""<p>Negative keywords are a blunt tool. These are the ones we undo most often when we take over an account:</p>
<ul>
<li><b>Blocking “free.”</b> “Free estimate,” “free roof inspection” and “free consultation” are some of the highest-intent searches a roofer, remodeler or law firm gets. Block specific free-seeker phrases instead.</li>
<li><b>Blocking “cheap” or “cost.”</b> Someone searching “ac replacement cost houston” is shopping, and often books. “Cheap” searchers can be fine customers for a repair business. Look at conversions before you exclude.</li>
<li><b>Blocking your own service areas.</b> A negative for “spring” to kill box-spring searches also kills “plumber spring tx.” Use phrases (“box spring”) not single words when the word is also a town.</li>
<li><b>Blocking “near me” or “emergency.”</b> We’ve seen it happen during a cleanup. Those are often your best terms.</li>
<li><b>Using negative exact when you meant broad.</b> Excluding [plumber jobs] still lets “plumber jobs houston” through.</li>
<li><b>Forgetting plurals.</b> “Job” and “jobs” both need to be on the list. So do “course” and “courses.”</li>
<li><b>Negatives that conflict with your keywords.</b> Google flags these. If a negative blocks one of your own keywords, that keyword can’t serve.</li>
</ul>
<p>Before adding any one-word negative, ask: could a real customer use this word in a search? If yes, use a phrase.</p>"""),

            ("Negative keywords, broad match and AI Max in 2026", f"""<p>This list matters more in 2026 than it did two years ago, because Google is matching your ads to more searches you never typed.</p>
<p>AI Max for Search campaigns is a setting inside Search campaigns, not a separate campaign type. When it’s on, its search term matching uses broad match and keywordless technology to expand where your ads show, per {SRC['aimax']}. Google’s answer to “how do I control that” is the same tools you already have: negative keywords at the account, campaign or ad group level, campaign-level brand exclusions, and turning off search term matching for specific ad groups. Brand settings for new Search campaigns moved under AI Max in May 2025, per {SRC['brandmove']}.</p>
<p>The bigger change is that many advertisers didn’t choose it. Starting Sept. 1, 2026, campaigns using automatically created assets or the campaign-level broad match setting began upgrading to AI Max with search term matching on, per {SRC['aimig']}, and Dynamic Search Ads are scheduled to migrate in February 2027, per {SRC['sej']}. The same article cites Mike Ryan’s analysis of 383 million impressions, which found that more than 25% of impressions attributed to exact match keywords in AI Max campaigns actually came through AI Max search term matching. Your “exact match” campaign may not be as exact as it looks.</p>
<p>Performance Max is in the same boat. Google raised the negative keyword cap for PMax from 100 to 10,000 per campaign in March 2025, per {SRC['pmax10k']}, so there’s no longer an excuse to run PMax for a local service business without exclusions. Our comparison of {L('/blog/performance-max-vs-search-campaigns-local/', 'Performance Max vs. Search for local businesses')} explains when PMax is worth it at all.</p>
<p>What we’d do now:</p>
<ul>
<li>In the search terms report, filter by match type and look for “AI Max” rows. The source column tells you whether a term came from broad match expansion or keywordless matching.</li>
<li>Apply your shared lists to every campaign that has AI Max on, including ones Google migrated for you.</li>
<li>If a single ad group keeps pulling junk, turn off search term matching for that ad group rather than the whole campaign.</li>
<li>Check landing pages too. AI Max can pick a different page on your site; URL exclusions at the campaign level keep it off your careers page and blog.</li>
</ul>
<p>Broad match isn’t the enemy. With good conversion tracking and a strong negative list, it can find searches you’d never think of. Without them, it finds Katy Perry fans. If you’re new to the platform, our {L('/blog/small-business-guide-google-ads-2026/', 'small business guide to Google Ads in 2026')} covers the setup, and our {L('/blog/google-ads-cost-per-click-houston-benchmarks/', 'Houston cost-per-click benchmarks')} show what each wasted click is costing you.</p>"""),

            ("A first-month plan for your negative keyword list", f"""<p>If you’re starting from nothing:</p>
<ul>
<li><b>Day 1:</b> Create the account-level list and three shared lists (Universal, your trade, Place traps). Paste the blocks above, delete anything that blocks a service you sell, and apply the lists to every Search and PMax campaign.</li>
<li><b>Days 2-7:</b> Check location options. For most Houston and The Woodlands service businesses, Presence is the safer choice.</li>
<li><b>Weeks 2-4:</b> Review search terms twice a week, sorted by cost. Add new negatives, and write down every term you almost blocked but didn’t.</li>
<li><b>End of month 1:</b> Check for negative conflicts, look at AI Max rows, and compare cost per lead with the month before.</li>
</ul>
<p>Our {L('/services/search-marketing/', 'search marketing team')} runs Google Ads for service businesses across Houston and The Woodlands, and negative keyword work is part of every week. If you’d like a senior strategist to look at your business and goals and build a custom plan for your ads, <a href="/contact/">get in touch</a>.</p>"""),
        ],
        "faq": [
            ("How many negative keywords should a small business have in Google Ads?",
             "There’s no magic number. A new local service account usually starts with 100 to 300 negatives across a few shared lists, then grows as you review search terms. Google allows up to 5,000 terms per shared list, 20 lists per account and 1,000 terms at the account level, so space is rarely the limit. Quality matters more than count, because one wrong one-word negative can block your best searches."),
            ("Should I add competitor names as negative keywords?",
             "It depends on whether you bid on competitors on purpose. If you don’t, competitor names that show up in your search terms report are often worth excluding, because those searchers wanted a specific company. If you do want to compete for them, keep competitor terms in their own campaign with their own budget, and exclude them from your main campaigns so they don’t blend into your normal cost per lead."),
            ("Do negative keywords work with Performance Max campaigns?",
             "Yes. Google raised the limit to 10,000 negative keywords per Performance Max campaign in March 2025, and account-level negatives apply to eligible Search and Shopping inventory. For a local service business running Performance Max, apply your shared negative lists and check the search terms insights regularly. PMax is broader than a standard Search campaign, so it needs at least as many exclusions, often more."),
            ("Why are my ads still showing for searches I added as negatives?",
             "Usually it’s match type. A negative exact term only blocks that precise search, and negatives don’t cover plurals or close variants, so excluding job does not block jobs. Also check that the list is actually applied to the campaign, that the term isn’t past the 16th word of a long search, and that the click didn’t come from a different campaign without the list."),
            ("Do I need separate negative keyword lists for Microsoft Ads?",
             "Yes. Negative keywords don’t sync automatically just because both platforms are running. If you import Google Ads campaigns into Microsoft Advertising, check that your negatives and shared lists came across, and review Microsoft’s own search terms report, because its audience and matching behave a little differently. The same Houston place-name traps and job-seeker terms apply on both platforms."),
        ],
        "figures": {
            "limits": {
                "type": "stats",
                "title": "Google Ads negative keyword limits",
                "stats": [["5,000", "negative keywords per shared list"], ["20", "shared negative lists per account"], ["1,000", "account-level negative keywords"], ["10,000", "negatives per Performance Max campaign"]],
                "note": "Sources: Google Ads Help, Search Engine Roundtable",
                "alt": "Google Ads negative keyword list limits for Houston and The Woodlands service businesses",
                "caption": f"Limits from {SRC['neglists']} and {SRC['pmax10k']}. Room is rarely the problem.",
            },
            "matchtypes": {
                "type": "compare",
                "title": "Regular keywords vs. negative keywords",
                "left": {"title": "Regular keywords", "items": ["Match close variants and plurals", "Broad match expands to related ideas", "AI Max can widen reach further", "One keyword covers many searches"]},
                "right": {"title": "Negative keywords", "items": ["No close variants or plurals", "Broad means all words, any order", "Phrase means words in that order", "Add every version yourself"]},
                "alt": "Comparison of how regular and negative keywords match searches in Google Ads for Houston and The Woodlands advertisers",
                "caption": f"Negatives are literal. Behavior from {SRC['negs']}.",
            },
            "universal": {
                "type": "checklist",
                "title": "The universal blocks, in order of value",
                "sub": "Start here for any Houston service business",
                "items": ["Job seekers: job, jobs, salary, hiring, careers", "Training: school, course, certification, apprenticeship", "DIY: how to, diy, tutorial, manual, diagram", "Parts buyers: wholesale, supplier, home depot", "Bargain-hunters: specific free phrases, not free", "Out-of-area cities you don’t serve", "Place-name traps for your towns", "Trade-specific list on top"],
                "alt": "Checklist of universal negative keyword categories for Houston and The Woodlands service businesses in Google Ads",
                "caption": "Paste the blocks, then remove anything that blocks a service you sell.",
            },
            "map": {
                "type": "map",
                "title": "Houston towns that are also other things",
                "sub": "Each name below pulls in searches that have nothing to do with your service area",
                "highlight": ["Spring", "Katy", "Humble", "Pearland", "Cypress", "Magnolia", "Kingwood", "Clear Lake"],
                "alt": "Map of Houston-area place names like Spring, Katy, Humble and Magnolia that cause negative keyword traps in Google Ads",
                "caption": "Katy Perry, box springs and Magnolia Market all spend Houston ad budgets.",
            },
            "structure": {
                "type": "funnel",
                "title": "How we layer negative lists",
                "stages": [["Account-level list", "All campaigns"], ["Shared: Universal", "Every campaign"], ["Shared: trade and places", "Matching campaigns"], ["Campaign cross-negatives", "One campaign"]],
                "alt": "Funnel showing account, shared and campaign negative keyword list layers for a Houston service business Google Ads account",
                "caption": "Broad rules at the top, specific ones at the bottom. One edit updates every campaign that shares a list.",
            },
            "mining": {
                "type": "steps",
                "title": "Weekly search terms review",
                "sub": "About 20 minutes for a typical local account",
                "steps": [["Open the report", "Campaigns, Insights and reports, Search terms. Last 7 or 14 days."], ["Sort by cost", "Start with the terms that spent the most and didn’t convert."], ["Find the bad word", "Pull out the word that makes it wrong, like jobs, diy or dallas."], ["Pick the match type", "One-word broad for always-bad words, phrase for ideas."], ["Add to the right list", "Shared list if it applies everywhere, campaign if it doesn’t."]],
                "alt": "Five steps to review the Google Ads search terms report and add negative keywords for Houston and The Woodlands businesses",
                "caption": f"Menu path from {SRC['str']}. Edit the default exact match before saving.",
            },
            "waste": {
                "type": "bars",
                "title": "Where wasted clicks come from",
                "sub": "Share of irrelevant search term spend in a new home services account",
                "items": [["Job seekers and training", 31, "31%"], ["DIY and how-to", 24, "24%"], ["Wrong city or state", 18, "18%"], ["Parts and supplies", 12, "12%"], ["Other meanings of a word", 9, "9%"], ["Competitor names", 6, "6%"]],
                "highlight": [0],
                "note": "Illustrative example",
                "alt": "Bar chart of wasted Google Ads click sources for a Houston and The Woodlands home services account before negative keywords",
                "caption": "An illustrative mix. In accounts we’ve run, job seekers and DIY searches are usually near the top.",
            },
        },
    },
]
