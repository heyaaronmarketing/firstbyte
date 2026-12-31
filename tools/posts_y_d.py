"""Batch 25 (module y_d): three copywriting posts in three formats. A swipe file of 75 email subject lines for small
businesses, an anatomy-plus-rewrites guide to writing Google Ads that get clicks, and 12 invented Facebook ad examples
for local businesses with teardowns.

Research, subject-line post: Apple's Mail Privacy Protection privacy page (Mail downloads remote content in the
background by default, regardless of whether the reader engages; IP hidden behind two relays); Litmus on MPP's launch
(live in Mail on iOS 15 and iPadOS 15 as of Sept. 20, 2021; proxies pre-load content including tracking pixels);
Mailchimp's Apple privacy FAQ (Apple Mail emails reported as opened regardless of activity; open-based A/B tests may
be inaccurate; focus on clicks; option to exclude inflated metrics for sends on or after June 22, 2024); Google's
email sender guidelines (SPF or DKIM for all senders; spam rate below 0.3%, ideally below 0.1%; DMARC, SPF and DKIM,
one-click unsubscribe for 5,000+ a day; subject lines must not mislead; no fake Re:/Fwd:); FTC CAN-SPAM compliance
guide (subject line must reflect content; opt-outs honored within 10 business days; physical address; penalties up to
$53,088 per email); Litmus on spam trigger words being "mostly an email deliverability myth"; Al Iverson, Spam
Resource (Nov. 30, 2022: content "a distant third place" behind IP and domain reputation); Texas Tribune on Hurricane
Beryl (about 2.26 million CenterPoint outages at peak). Subject-line length advice is labeled as our experience.

Research, Google Ads post: Google Ads Help, About responsive search ads (up to 15 headlines and 4 descriptions;
minimum 3 and 2; 30/90 characters; path fields 15 each; pinning rules; pinning one asset makes it the only one shown
in that slot; 2-3 assets per pinned slot; if every position is pinned, unpinned assets won't show; pinning not
recommended for most advertisers and can affect ad strength; at least 2 RSAs per ad group rated Good or Excellent;
internal Aug. 2025 data: Poor to Excellent ad strength gave 15% more clicks and conversions on average); Google Ads
Help on sitelinks (25 characters; at least 2 to show; up to 6 desktop, 8 mobile), callouts (25 characters; at least 2;
up to 10 depending on space), callout requirements (no attention-grabbing punctuation, no repetition across callouts,
ad text or sitelinks), call assets (QR code on desktop, scheduling, call reporting with Google forwarding numbers,
E.164 format, number must appear on your site or domain verified in Search Console, call-only ads fully deprecated
February 2027), "Create effective Search ads" (at least four sitelinks with descriptions; two callout minimum), and
the Editorial policy (no misused capitalization or punctuation, no gimmicky repetition, no phone numbers in ad text);
16 Tex. Admin. Code 75.71(h) via Cornell LII (A/C contractor advertising must include the affiliated licensee's
license number). Click-through changes in the rewrite chart are labeled illustrative.

Research, Facebook post: Meta Ads Guide, Facebook Feed image (JPG or PNG, 4:5, 1440 x 1800 recommended, 600 px
minimum width, 30MB max, primary text 50-150 characters, headline 27 characters) and Instagram Stories image (9:16,
1440 x 2560, primary text 125 characters, keep roughly 14% top, 35% bottom and 6% each side free of text and logos);
Search Engine Journal on Facebook dropping the 20% image-text rule (week of Sept. 23, 2020; 20% now framed as best
practice); Jon Loomer on Special Ad Categories (Financial Products and Services, Employment, Housing, Social Issues;
18-65+ age, all genders, 15-mile minimum radius, no ZIP targeting); Meta's Advertising Standards (ads must not assert
or imply personal attributes, including health conditions and financial status); Meta Ad Library; U.S. Census
QuickFacts for Houston city (47.1% speak a language other than English at home, 2020-2024). All 12 ads are invented
and labeled as such; no performance numbers are claimed for them.
"""

A = lambda url, name: f'<a href="{url}" target="_blank" rel="noopener">{name}</a>'  # noqa: E731

SRC = {
    # subject lines
    "apple": A("https://www.apple.com/legal/privacy/data/en/mail-privacy-protection/", "Apple’s Mail Privacy Protection page"),
    "litmpp": A("https://www.litmus.com/blog/apple-mail-privacy-protection-for-marketers/", "Litmus"),
    "mcmpp": A("https://mailchimp.com/help/apple-privacy-faq/", "Mailchimp’s Apple privacy FAQ"),
    "gmail": A("https://support.google.com/a/answer/81126?hl=en", "Google’s email sender guidelines"),
    "canspam": A("https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business", "the FTC’s CAN-SPAM guide"),
    "litspam": A("https://www.litmus.com/blog/why-spam-trigger-words-are-a-thing-of-the-past", "Litmus"),
    "iverson": A("https://www.spamresource.com/2022/11/take-your-spam-trigger-words-and-go-away.html", "Al Iverson at Spam Resource"),
    "beryl": A("https://www.texastribune.org/2024/07/08/hurricane-beryl-texas-damage-updates-rain/", "the Texas Tribune"),
    # google ads
    "rsa": A("https://support.google.com/google-ads/answer/7684791?hl=en", "Google’s responsive search ads help page"),
    "sitelinks": A("https://support.google.com/google-ads/answer/2375416?hl=en", "Google’s sitelink help page"),
    "callouts": A("https://support.google.com/google-ads/answer/6079510?hl=en", "Google’s callout help page"),
    "calloutpol": A("https://support.google.com/adspolicy/answer/6084196", "Google’s callout requirements"),
    "call": A("https://support.google.com/google-ads/answer/2453991?hl=en", "Google’s call asset help page"),
    "effective": A("https://support.google.com/google-ads/answer/12073962", "Google’s guide to effective Search ads"),
    "editorial": A("https://support.google.com/adspolicy/answer/6021546?hl=en", "Google’s Editorial policy"),
    "tdlr": A("https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-75-71", "16 Tex. Admin. Code 75.71"),
    # facebook
    "feed": A("https://www.facebook.com/business/ads-guide/update/image/facebook-feed", "Meta’s Facebook Feed ad specs"),
    "story": A("https://www.facebook.com/business/ads-guide/update/image/instagram-story", "Meta’s Stories ad specs"),
    "twenty": A("https://www.searchenginejournal.com/facebook-removes-the-20-text-limit-on-ad-images/381844/", "Search Engine Journal"),
    "sac": A("https://www.jonloomer.com/special-ad-categories-meta-ads/", "Jon Loomer’s Special Ad Categories guide"),
    "standards": A("https://transparency.meta.com/policies/ad-standards/", "Meta’s Advertising Standards"),
    "adlib": A("https://www.facebook.com/ads/library/", "Meta Ad Library"),
    "census": A("https://www.census.gov/quickfacts/houstoncitytexas", "U.S. Census QuickFacts"),
}

L = lambda href, text: f'<a href="{href}">{text}</a>'  # noqa: E731

POSTS = [
    # ------------------------------------------------------------------ post 1: subject line swipe file
    {
        "slug": "email-subject-lines-that-get-opened",
        "title": "Email Subject Lines That Get Opened: 75 Examples for Small Businesses",
        "seo_title": "75 Email Subject Lines That Get Opened (Small Business)",
        "desc": "75 email subject lines for small businesses, grouped by purpose, with why each works, what Apple Mail does to open rates, and which spam-word fears are myths.",
        "category": "Email",
        "icons": ["HubSpot", "Google Analytics", "Google"],
        "art": "b4",
        "hero": "sms",
        "hero_alt": "Illustration of a message inbox for email subject lines that get opened, for Houston and The Woodlands small businesses",
        "related": ["email-marketing-basics", "sms-marketing-small-business-texas-rules", "brand-voice-sound-like-you"],
        "sections": [
            (None, f"""<p>Plain beats clever. That’s our verdict after years of writing email for local businesses, and it’s the short answer to this whole page.</p>
<p><b>Subject lines that get opened tell the reader exactly what’s inside, who it’s from and why it matters today, in words a person would actually type.</b> Name the thing (the appointment, the price, the storm), keep it short enough to read on a phone, and make sure the email delivers what the subject promised. Puns and mystery come a distant second.</p>
<p>Below are 75 subject lines you can steal, grouped by what the email is for, with a line on why each one works. Swap in your own details. A dental office in Katy and a pool company in The Woodlands shouldn’t send the same email, but they can use the same shapes.</p>
<!--fig:numbers-->
<p>Two warnings before the list. Your open rate is partly fiction now, and most of what you’ve read about “spam trigger words” is out of date. Both are covered after the swipe file, because both change how you should judge the examples.</p>"""),

            ("How to use this swipe file", f"""<p>Every subject line below follows one of five patterns. Once you see them, you can write your own in a minute.</p>
<ul>
<li><b>Name the thing.</b> “Your cleaning is Thursday at 2:00.” No guessing.</li>
<li><b>Give a number.</b> “3 signs your water heater is on its last year.” Numbers promise a short read.</li>
<li><b>Name a deadline that’s real.</b> “Last day for the $89 tune-up.” Fake urgency works once, then your list learns to ignore you.</li>
<li><b>Sound like one person.</b> “Quick question about your yard.” Emails from a human get opened more than emails from a brand, in the lists we’ve worked with.</li>
<li><b>Be local.</b> “Freeze warning for Montgomery County tonight.” A national chain can’t send that one.</li>
</ul>
<p>Pair each subject line with preview text, the gray line that shows after it in most inboxes. If you leave it blank, the inbox grabs the first words of your email, which is often “View this email in your browser.” That’s a wasted second line.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Subject line</th><th>Weak preview text</th><th>Better preview text</th></tr></thead>
<tbody>
<tr><td>Your AC tune-up is due</td><td>View in browser</td><td>Book before the June rush. Takes 2 minutes.</td></tr>
<tr><td>We moved our Saturday hours</td><td>Dear valued customer,</td><td>Now open 8 to 1 at the Kingwood office.</td></tr>
<tr><td>3 things to do before a freeze</td><td>Hi there!</td><td>Number 2 saves most people a plumber visit.</td></tr>
<tr><td>Your review means a lot to us</td><td>Logo image</td><td>One tap, 30 seconds, and it helps a local shop.</td></tr>
</tbody></table></div>
<p>The basics of building a list worth sending to are in our {L('/blog/email-marketing-basics/', 'email marketing basics')} guide. This page assumes you have one.</p>"""),

            ("Welcome emails (1-7)", """<p>The welcome email gets more attention than anything you’ll send later, because the person just raised their hand. Don’t waste it on “Welcome to our newsletter.”</p>
<ol start="1">
<li><b>“Here’s the coupon you asked for”</b> It delivers the exact thing they signed up for, so they open it to get it.</li>
<li><b>“Welcome. Here’s what happens next”</b> Sets expectations. People like knowing what they signed up for.</li>
<li><b>“You’re in (plus our 3 most-booked services)”</b> The parentheses add a reason to open beyond the confirmation.</li>
<li><b>“Thanks for joining, [first name]. I’m [owner name].”</b> A real person introducing themselves feels like a small local business, because it is one.</li>
<li><b>“What to expect at your first visit”</b> Calms the nerves of a new patient or client before they walk in.</li>
<li><b>“Save this: our hours, address and parking tip”</b> Useful enough to keep. “Parking tip” works especially well for anywhere near Market Street or a busy Katy shopping center.</li>
<li><b>“The one question we get most”</b> Curiosity, but honest curiosity: the email answers it in the first line.</li>
</ol>"""),

            ("Appointment, booking and reminder emails (8-15)", """<p>These are the most-opened emails most local businesses send, because they’re about the reader’s own calendar. Keep them boring on purpose.</p>
<ol start="8">
<li><b>“Your appointment: Tues., 10:30 a.m.”</b> The date and time are the whole message. Nobody has to open it to get the point, and that’s fine.</li>
<li><b>“Reminder: we’ll see you tomorrow at 9”</b> Short, friendly, and it reduces no-shows.</li>
<li><b>“Need to reschedule? It takes one tap”</b> Making it easy to move an appointment beats an empty chair.</li>
<li><b>“Your 6-month cleaning is due”</b> Dental and vet offices live on this one. It names the service and the timing.</li>
<li><b>“Time for your AC check before summer”</b> Seasonal and specific to Houston, where the system runs hard from May to October.</li>
<li><b>“2 openings left this week”</b> True scarcity. Only send it when it’s true.</li>
<li><b>“Your technician is Marcus, and he’s on the way”</b> A name builds trust before a stranger knocks on the door.</li>
<li><b>“Your estimate is ready”</b> The reader asked for this. Don’t make them hunt for it.</li>
</ol>"""),

            ("Offers and promotions that don’t shout (16-25)", """<p>Promotional emails get ignored when every one says SALE. These lean on specifics instead of volume.</p>
<ol start="16">
<li><b>“$89 tune-up, through Friday”</b> Price plus deadline in five words.</li>
<li><b>“The price goes up March 1”</b> Loss is more motivating than gain. Only true deadlines.</li>
<li><b>“For subscribers only: 15% off this week”</b> Rewards the people who signed up and tells them why they’re seeing it.</li>
<li><b>“We overbooked our Saturday crew”</b> A believable reason for a discount reads as honest instead of desperate.</li>
<li><b>“Our slow week is your good deal”</b> Same idea. Owners admitting a slow week is oddly persuasive.</li>
<li><b>“Gift cards: buy tonight, print at home”</b> Solves the last-minute gift problem in the subject line.</li>
<li><b>“New: Sunday brunch starts this weekend”</b> “New” still works when it’s actually new.</li>
<li><b>“You left this in your cart”</b> Specific to e-commerce, still the most reliable recovery email there is.</li>
<li><b>“Bring a friend, you both get $25”</b> Says the deal and who it’s for.</li>
<li><b>“What [your price] gets you at our shop”</b> Price transparency stands out in industries where everyone hides prices.</li>
</ol>"""),

            ("Houston seasons and weather (26-35)", f"""<p>This is the group national templates can’t give you. Houston weather drives demand for half the businesses in the region, and an email that shows up when the forecast turns feels useful instead of salesy.</p>
<ol start="26">
<li><b>“Hard freeze tonight: 4 things to do with your pipes”</b> Plumbers and insurance agents. Timely, practical, and it gets forwarded to family.</li>
<li><b>“Pool owners: run your pump tonight”</b> One instruction, one audience, one night.</li>
<li><b>“Hurricane season starts June 1. Our checklist”</b> Early-season prep emails get saved and reopened later.</li>
<li><b>“We’re open after the storm. Here’s what we can do today”</b> After a storm people need facts: who’s open, what’s possible, how to reach you. During Beryl in 2024 about 2.26 million CenterPoint customers lost power at the peak, per {SRC['beryl']}, so keep this one short enough to read on a phone at 5% battery.</li>
<li><b>“Is your AC working harder than it should?”</b> A single honest question in August. Not a chain of them.</li>
<li><b>“Rodeo week hours (and the brisket special)”</b> Local event plus a reason to come in.</li>
<li><b>“Allergy season is here. Our filter swap is $[your price]”</b> Houston’s oak pollen in spring is a real seasonal trigger.</li>
<li><b>“Mosquito season started early this year”</b> Pest control and lawn care. Timely only when it’s true.</li>
<li><b>“Back-to-school checkups: 14 spots left”</b> Pediatric, dental and eye care in Katy, Cypress and Spring. Specific number, true scarcity.</li>
<li><b>“First cool front this weekend. Patio’s open”</b> Restaurants in The Woodlands and the Heights know how fast patio season fills up.</li>
</ol>
<p>Build these templates before the season starts. Our {L('/blog/hurricane-season-marketing-playbook-houston-the-woodlands/', 'hurricane season marketing playbook')} covers what to pause and what to send during a storm.</p>"""),

            ("Review and referral requests (36-41)", f"""<ol start="36">
<li><b>“How did we do, [first name]?”</b> Personal and short. Send within a day of the job.</li>
<li><b>“30 seconds that helps a local business”</b> Tells them the cost (tiny) and the benefit (real).</li>
<li><b>“Marcus asked me to say thanks”</b> Naming the technician or stylist gets opens and more specific reviews.</li>
<li><b>“Was anything not right?”</b> Asking for complaints first catches problems before they hit Google.</li>
<li><b>“Know someone in Spring who needs this?”</b> A local referral ask reads like a neighbor asking.</li>
<li><b>“Your referral just booked. Thank you”</b> Closing the loop makes people refer again.</li>
</ol>
<p>Review requests have rules of their own, including what you can’t offer in exchange. Our {L('/blog/complete-guide-google-reviews/', 'guide to Google reviews')} covers the safe way to ask.</p>"""),

            ("Newsletters and useful emails (42-50)", """<p>Most small-business newsletters fail because the subject line is the name of the newsletter. “The Smith Dental Monthly, Issue 14” tells the reader nothing. Put the best item from inside the email in the subject line.</p>
<ol start="42">
<li><b>“3 signs your water heater is on its last year”</b> A number and a problem the reader might have.</li>
<li><b>“What a roof inspection should cost in Pearland”</b> Price questions are the most searched questions in most trades.</li>
<li><b>“The mistake we see on every DIY sprinkler repair”</b> Useful, slightly humbling, makes the pro look like a pro.</li>
<li><b>“Is it worth fixing a 12-year-old AC?”</b> One question a homeowner is already asking.</li>
<li><b>“How to read your dental insurance letter”</b> Solves an annoying, specific problem.</li>
<li><b>“The 5-minute fix for a running toilet”</b> Giving away easy fixes earns the call for the hard ones.</li>
<li><b>“Our staff picks for Valentine’s weekend”</b> Retail and restaurants: people trust picks from people.</li>
<li><b>“What changed in Texas law this year for your pool”</b> Only send this when something actually changed, and link the source.</li>
<li><b>“A photo from Tuesday’s job in Magnolia”</b> Curiosity plus local. Before-and-after photos get clicks.</li>
</ol>"""),

            ("Win-back emails for customers who went quiet (51-58)", """<ol start="51">
<li><b>“It’s been a year since your last visit”</b> Plain fact. Often enough on its own.</li>
<li><b>“We saved your spot on Thursdays”</b> Personal and implies you remember them.</li>
<li><b>“Did we do something wrong?”</b> Honest and disarming. Read the replies yourself.</li>
<li><b>“Your filter is probably due”</b> Ties the return to a real maintenance cycle.</li>
<li><b>“Come back for $20 off, no catch”</b> Direct offer, no gimmick.</li>
<li><b>“A lot has changed since you were here”</b> Works if you remodeled, moved or added services. Say what changed in the preview text.</li>
<li><b>“Still in Kingwood?”</b> Short, local and gets replies from people who moved, which also cleans your list.</li>
<li><b>“Last note from us for a while”</b> A polite goodbye often wakes people up. Mean it, and stop sending if they don’t respond.</li>
</ol>"""),

            ("Events and invitations (59-64)", """<ol start="59">
<li><b>“You’re invited: Saturday open house, 10 to 2”</b> The invitation and the time are the message.</li>
<li><b>“Customer night: 20% off and live music”</b> Two reasons to come in one line.</li>
<li><b>“Seats left for Thursday’s workshop: 6”</b> Real count, real scarcity.</li>
<li><b>“Grand opening on Grand Parkway”</b> Location as the hook, and a little fun.</li>
<li><b>“Bring the kids Saturday. We’ll have snow cones”</b> In a Houston summer, this sells itself.</li>
<li><b>“See you tonight? Doors at 6”</b> Day-of reminder. Short is the point.</li>
</ol>"""),

            ("Plain-text notes from the owner (65-70)", """<p>These look like a personal email, and they should be one. Send them from the owner’s name and address, without the banner image.</p>
<ol start="65">
<li><b>“Quick question”</b> Two words. Use sparingly or it stops working.</li>
<li><b>“Can I ask a favor?”</b> People like being asked for help by someone they know.</li>
<li><b>“Why we raised prices (and what you get)”</b> Explaining a price increase keeps more customers than hiding it.</li>
<li><b>“We’re hiring, and I’d love your help”</b> Customers often know great people.</li>
<li><b>“10 years in The Woodlands. Thank you.”</b> Anniversaries feel personal when the owner writes them.</li>
<li><b>“Something I should have told you sooner”</b> Only if there’s a real story or update inside. Otherwise it’s clickbait.</li>
</ol>"""),

            ("Cleaning your list and asking permission again (71-75)", """<ol start="71">
<li><b>“Do you still want these emails?”</b> Honest, and removing dead addresses helps the emails that matter land in inboxes.</li>
<li><b>“Click here to stay on our list”</b> Gets a click from the people who care, which is the signal inbox providers want.</li>
<li><b>“Too many emails? Choose fewer”</b> Offering less beats losing them entirely.</li>
<li><b>“Should we stop writing?”</b> Short and a little sad. That’s why it works.</li>
<li><b>“We’re removing you on Friday (unless you click)”</b> The final notice. Then actually remove them.</li>
</ol>
<!--fig:cleanup-->"""),

            ("Why is my email open rate so high all of a sudden?", f"""<p>Because a large share of your “opens” aren’t people. Apple’s Mail app, with Mail Privacy Protection turned on, downloads remote content in the background by default, regardless of whether the reader engages with the email, per {SRC['apple']}. That remote content includes the invisible tracking pixel your email platform uses to count an open. It went live on iOS 15 in September 2021, per {SRC['litmpp']}.</p>
<p>So an email sitting unread on an iPhone can register as opened. {SRC['mcmpp']} says these emails are reported as opened regardless of the contact’s activity, and that A/B tests based on open rates may not be accurate. It recommends judging by clicks instead.</p>
<!--fig:abtest-->
<p>What this means for the swipe file above: test subject lines by what happens after the open. Clicks, replies, bookings and calls are real. An open is a hint at best. If your platform lets you exclude machine opens from reports (Mailchimp added this for sends on or after June 22, 2024), turn it on.</p>
<p>If you run Google Ads or Meta alongside email, track bookings the same way across all of them. Our guide to {L('/blog/track-form-submissions-phone-calls-ga4-google-ads/', 'tracking form submissions and phone calls')} shows how to tag email links so the bookings show up in GA4.</p>"""),

            ("Do spam trigger words actually send your email to spam?", f"""<p>Mostly no. You’ve probably seen lists of 400 words to avoid: “free,” “guarantee,” “act now.” {SRC['litspam']} calls trigger words “mostly an email deliverability myth,” and says specific words alone won’t trip modern filters. {SRC['iverson']}, a long-time deliverability specialist, ranks content “a distant third place, behind IP and domain sending reputation.”</p>
<!--fig:myths-->
<p>What actually gets you filtered is who you are and how people react. Google’s rules for anyone sending to Gmail require SPF or DKIM authentication and a spam complaint rate below 0.3%, per {SRC['gmail']}. Senders of 5,000 or more messages a day also need DMARC and one-click unsubscribe. Google also says subject lines shouldn’t be misleading, and that you shouldn’t add “Re:” or “Fwd:” to something that isn’t a reply or forward.</p>
<p>The law agrees. Under CAN-SPAM, the subject line must accurately reflect the content of the message, opt-outs have to be honored within 10 business days, and each violating email can cost up to $53,088, per {SRC['canspam']}. A fake “Re: your invoice” subject line is both a spam-folder ticket and a legal problem.</p>
<p>So don’t stress over the word “free” in “Free estimate this week.” Do stress over buying a list, mailing people who never asked, or sending the same promo five times in a month.</p>"""),

            ("How long should an email subject line be?", f"""<p>Short enough that the important part shows on a phone. There isn’t one official number, because every inbox app cuts off at a different width. In accounts we’ve run, we aim for roughly 30 to 50 characters and put the key word in the first three or four words, so it survives the cut.</p>
<!--fig:testing-->
<p>Two more things that matter more than length. Write the subject line last, after the email, so it promises what’s actually inside. And read it out loud. If it sounds like something a person would say across the counter in Tomball, it’s probably fine. If it sounds like a billboard, rewrite it.</p>
<!--fig:presend-->
<p>For texts instead of email, the rules are different and stricter in Texas. Our post on {L('/blog/sms-marketing-small-business-texas-rules/', 'SMS marketing rules in Texas')} covers consent and quiet hours. And if your emails sound like everyone else’s, the fix starts upstream with your {L('/blog/brand-voice-sound-like-you/', 'brand voice')}.</p>"""),

            ("When the subject lines are fine but the emails still don’t book anything", f"""<p>Sometimes the problem isn’t the subject line at all. The list is old, the emails go out from a generic no-reply address, the link lands on a homepage instead of a booking page, or nobody calls back when someone replies. Subject lines can’t fix those.</p>
<p>We write and run email alongside {L('/services/paid-social-advertising/', 'paid social')} and {L('/services/search-marketing/', 'search')} for businesses across Houston and The Woodlands. Tell us who’s on your list, what you want them to do and what you’ve sent lately, and a senior strategist will build a plan around it. If your emails get opened but the calendar stays empty, <a href="/contact/">get in touch</a> and we’ll show you where the leak is.</p>"""),
        ],
        "faq": [
            ("What is a good email open rate for a small business?",
             "It is harder to say than it used to be. Apple Mail Privacy Protection downloads email content in the background, so many unread emails count as opened and open rates look higher than reality. Compare your own emails against each other over time instead of chasing an industry number, and judge campaigns by click rate, replies and bookings. Those numbers are not affected by Apple's change and they tell you what actually made money."),
            ("Should I use emojis in email subject lines?",
             "One relevant emoji can help a subject line stand out in a crowded inbox, especially for restaurants, retail and events. Skip them for medical, legal or financial emails, where they can look unprofessional. Google's sender guidelines warn against using emojis or symbols to imitate graphic elements in a deceptive way, so never use one to fake a notification badge or a reply arrow. Test it against the same line without the emoji."),
            ("Is it OK to put the customer's first name in the subject line?",
             "Yes, if your data is clean. A first name can lift attention, but a blank field or a typo, like an email starting with a comma or reading Hi FIRSTNAME, does real damage. Set a fallback such as 'there' in your email platform, check how names were collected, and do not use the name in every email. Saving it for personal notes and reminders keeps it from feeling automated."),
            ("What day and time should a small business send marketing emails?",
             "There is no universal best time, and Apple's privacy feature makes open-time data unreliable for working it out. Start with when your customers make decisions: weekday mornings for appointment businesses, Thursday afternoon for weekend restaurant plans, the evening before a freeze for plumbers. Then test two send times over several emails and compare clicks and bookings, not opens. Your own results beat any national study."),
            ("Can I get in trouble for a misleading email subject line?",
             "Yes. The federal CAN-SPAM Act requires the subject line to accurately reflect the content of the message, and the FTC says each violating email can bring penalties of up to $53,088. Faking a reply with 'Re:' or promising something the email does not contain also breaks Google's sender guidelines and can push future emails toward the spam folder. Clear and honest subject lines avoid both problems."),
        ],
        "figures": {
            "numbers": {
                "type": "stats",
                "title": "Four numbers that shape every subject line",
                "stats": [["2021", "Apple Mail starts preloading emails, inflating opens"], ["0.3%", "Gmail’s spam complaint ceiling for senders"], ["10 days", "CAN-SPAM deadline to honor an opt-out"], ["$53,088", "Top FTC penalty per violating email"]],
                "note": "Sources: Apple, Litmus, Google, FTC",
                "alt": "Key email marketing numbers for Houston and The Woodlands small businesses: Apple privacy change, Gmail spam limit, CAN-SPAM rules",
                "caption": "Only one of these is about writing. The other three decide whether anyone sees what you wrote.",
            },
            "abtest": {
                "type": "bars",
                "title": "The open-rate winner can lose where it counts",
                "sub": "One subject-line test, two versions, same list",
                "items": [["Version A opens", 44, "44%"], ["Version B opens", 39, "39%"], ["Version A clicks", 2.1, "2.1%"], ["Version B clicks", 4.6, "4.6%"], ["Version A bookings", 5, "5"], ["Version B bookings", 11, "11"]],
                "highlight": [3, 5],
                "note": "Illustrative example. Mixed units; read each pair on its own.",
                "alt": "Illustrative email subject line A/B test for a Houston and The Woodlands business showing open rate versus clicks and bookings",
                "caption": "Inflated opens favor whichever version the iPhones happened to preload. Pick winners on clicks and bookings.",
            },
            "myths": {
                "type": "compare",
                "title": "Spam folder myths vs. what filters weigh",
                "left": {"title": "Myths", "items": ["One word like “free” sends you to spam", "A long list of banned words keeps you safe", "Open rate shows if you landed in the inbox", "More emails always mean more sales"]},
                "right": {"title": "What matters", "items": ["Sender reputation: your domain and IP", "SPF, DKIM and DMARC set up correctly", "Low complaints: under 0.3% at Gmail", "People who asked for your email, and click"]},
                "alt": "Comparison of email spam myths and real deliverability factors for Houston and The Woodlands small businesses",
                "caption": "Words matter when your reputation is already shaky. Fix the reputation first.",
            },
            "testing": {
                "type": "steps",
                "title": "How to test a subject line without fooling yourself",
                "steps": [["Change one thing", "Same email, same time, two subject lines that differ in one idea."], ["Split a real sample", "Test on a slice of the list big enough to produce dozens of clicks, not three."], ["Judge on clicks", "Pick the winner by click rate, then confirm with replies or bookings."], ["Send the winner", "Mail the rest of the list and note the result in a simple log."], ["Repeat the lesson", "After five or six tests, patterns show: numbers, names, local words."]],
                "alt": "Five steps to test email subject lines for Houston and The Woodlands small businesses using clicks instead of opens",
                "caption": "Most small lists are too small for a statistically clean test. Keep a log anyway; patterns still show.",
            },
            "presend": {
                "type": "checklist",
                "title": "Read this before you hit send",
                "items": ["Subject says what the email is actually about", "Key word is in the first four words", "Preview text adds something new", "From name is a person or the business people know", "No fake Re: or Fwd:", "Any deadline or price is true", "Link goes to a booking page, not the homepage", "Unsubscribe link and mailing address included"],
                "alt": "Pre-send email subject line checklist for small businesses in Houston and The Woodlands",
                "caption": "The last two items are also legal requirements under CAN-SPAM.",
            },
            "cleanup": {
                "type": "funnel",
                "title": "Where a 2,000-person list really stands",
                "stages": [["On the list", "2,000"], ["Reaches the inbox", "1,760"], ["Counted as opened", "880"], ["Clicked", "70"], ["Booked or bought", "18"]],
                "note": "Illustrative example",
                "alt": "Illustrative email marketing funnel for a Houston and The Woodlands small business from list size to bookings",
                "caption": "Cleaning out people who never click shrinks the top and usually helps the bottom.",
            },
        },
    },

    # ------------------------------------------------------------------ post 2: Google Ads copy
    {
        "slug": "how-to-write-google-ads-that-get-clicks",
        "title": "How to Write Google Ads That Get Clicks (With Examples)",
        "seo_title": "How to Write Google Ads That Get Clicks (With Examples)",
        "desc": "How to write Google Ads that get clicks: responsive search ad limits, pinning rules, before-and-after rewrites for 4 Houston businesses, and assets to add.",
        "category": "Google Ads",
        "icons": ["Google Ads", "Google", "Google Analytics"],
        "art": "b5",
        "hero": "search",
        "hero_alt": "Illustration of a search results page for writing Google Ads that get clicks in Houston and The Woodlands",
        "related": ["small-business-guide-google-ads-2026", "google-ads-quality-score-lower-cost-per-click", "google-ads-not-converting-clicks-no-calls"],
        "sections": [
            (None, f"""<p>Say you run an AC repair company in Spring. It’s the first 98-degree week of June, and someone in a hot house off Kuykendahl types “ac repair spring tx” into Google. Four ads show up. Three of them say some version of “Quality HVAC Service, Call Today.” One says “AC Out in Spring? Same-Day Repair” with a line about upfront pricing. Guess which one they tap.</p>
<p><b>To write Google Ads that get clicks, put the searcher’s problem and place in the first headline, a specific reason to pick you in the second, and the next step in a description.</b> Fill all 15 headline slots with genuinely different angles, pin only what has to stay put, and add sitelinks, callouts and a call asset so the ad takes up more of the page.</p>
<p>The rest of this page is the anatomy of a responsive search ad, with Google’s real limits, then before-and-after rewrites for four hypothetical Houston businesses, then the assets.</p>"""),

            ("The anatomy of a responsive search ad", f"""<p>Every Search campaign ad you write today is a responsive search ad. You give Google a pile of headlines and descriptions, and it assembles combinations for each search. Here are the limits from {SRC['rsa']}:</p>
<!--fig:limits-->
<div class="tbl bp-tbl"><table>
<thead><tr><th>Part</th><th>Limit</th><th>Minimum</th><th>What it’s for</th></tr></thead>
<tbody>
<tr><td>Headlines</td><td>Up to 15, 30 characters each</td><td>3</td><td>The blue text. Up to 3 can show at once.</td></tr>
<tr><td>Descriptions</td><td>Up to 4, 90 characters each</td><td>2</td><td>The gray text underneath. Proof and next step.</td></tr>
<tr><td>Display path</td><td>2 fields, 15 characters each</td><td>Optional</td><td>The fake folder after your domain, like /AC-Repair/Spring</td></tr>
<tr><td>Final URL</td><td>One per ad</td><td>Required</td><td>The page they land on. Make it the matching service page.</td></tr>
</tbody></table></div>
<p>Thirty characters is shorter than it sounds. “Emergency Plumbing Repair Service” is 33, so it won’t fit. Count spaces. The display path is free real estate most advertisers leave blank, and it’s a cheap way to repeat the city and the service.</p>
<p>Not everything shows. Google says headline 1 and description 1 usually appear, while headline 2, headline 3 and description 2 aren’t guaranteed. So every headline has to make sense on its own, next to any other headline. Write them as interchangeable cards, not as a sentence split across three lines.</p>"""),

            ("How many headlines should a Google ad have?", f"""<p>All 15, if you can make them genuinely different. Google’s own data (from August 2025, on the same help page) says moving an ad from “Poor” to “Excellent” ad strength brought 15% more clicks and conversions on average, and ad strength rewards more, and more varied, assets. Google also recommends at least two responsive search ads per ad group.</p>
<p>The trap is writing 15 headlines that say the same thing. “Best AC Repair,” “Top AC Repair” and “Great AC Repair” are one headline three times. We sort headlines into buckets and write two or three of each:</p>
<!--fig:buckets-->
<ul>
<li><b>Problem plus place:</b> “AC Repair in Spring, TX”</li>
<li><b>Speed:</b> “Same-Day Service Available”</li>
<li><b>Price or offer:</b> “$89 Diagnostic, $0 With Repair”</li>
<li><b>Proof:</b> “4.8 Stars From 900+ Reviews” (only if true, and keep it current)</li>
<li><b>Trust:</b> “Licensed and Insured in Texas”</li>
<li><b>Action:</b> “Book Online in 2 Minutes”</li>
</ul>
<p>Use the keyword in at least a couple of headlines. Searchers scan for the words they typed, and Google bolds them in some results. It also helps Quality Score, which our {L('/blog/google-ads-quality-score-lower-cost-per-click/', 'Quality Score guide')} explains along with what it does to your cost per click.</p>
<p>Keep the copy clean. Google’s {SRC['editorial']} rejects capitalization or punctuation that isn’t used for its intended purpose, gimmicky repetition, and phone numbers typed into ad text. “FREE!!! AC CHECK” gets disapproved. A phone number belongs in a call asset, covered below.</p>"""),

            ("Pinning: when to lock a headline in place", f"""<p>Pinning tells Google a headline or description can only show in one position. Pin one asset to a slot and it’s the only thing that can appear there. Pin two or three to the same slot and Google rotates among them. If every position has a pin, your unpinned assets won’t show at all. Google says pinning isn’t recommended for most advertisers and can lower ad strength, per {SRC['rsa']}.</p>
<p>We pin in three situations:</p>
<ul>
<li><b>Legal or license text that must appear.</b> In Texas, advertising by an air conditioning contracting company has to include the affiliated licensee’s license number, under {SRC['tdlr']}. We put it in a description and pin that description to position 1 or 2 so it can’t be dropped. Ask your attorney or the Texas Department of Licensing and Regulation if you’re unsure how it applies to you.</li>
<li><b>A brand name for a business people search by name.</b> Pin two or three versions to headline 1.</li>
<li><b>A headline that only makes sense first.</b> Rare. Usually the fix is rewriting it.</li>
</ul>
<!--fig:pinning-->
<p>The common mistake is pinning headline 1, 2 and 3 so the ad “reads right.” That turns a responsive ad back into a static one and throws away the testing you’re paying for.</p>"""),

            ("Before and after: four Houston ads, rewritten", f"""<p>These four businesses are hypothetical, and so are the ads. They’re built from the patterns we see when we open Houston-area accounts: generic claims, no place name, no reason to pick this company over the next one. Character counts are within Google’s limits.</p>
<!--fig:beforeafter-->
<h3>1. AC repair in Spring and The Woodlands</h3>
<div class="tbl bp-tbl"><table>
<thead><tr><th></th><th>Before</th><th>After</th></tr></thead>
<tbody>
<tr><td>Headline 1</td><td>Best HVAC Company</td><td>AC Repair in Spring, TX</td></tr>
<tr><td>Headline 2</td><td>Quality Service</td><td>Same-Day Service Available</td></tr>
<tr><td>Headline 3</td><td>Call Us Today</td><td>$89 Diagnostic, $0 With Repair</td></tr>
<tr><td>Description 1</td><td>We provide quality heating and cooling services for all your needs. Call now!</td><td>Upfront pricing before we start. Serving Spring and The Woodlands. TACLA [your number]</td></tr>
</tbody></table></div>
<p>Why it works: the place is in headline 1, so a Spring homeowner sees their town. “Same-day” answers the real worry on a 98-degree afternoon. The license number satisfies the Texas rule and quietly signals legitimacy. The “before” version could run in any city in America.</p>

<h3>2. Emergency dentist in Katy</h3>
<div class="tbl bp-tbl"><table>
<thead><tr><th></th><th>Before</th><th>After</th></tr></thead>
<tbody>
<tr><td>Headline 1</td><td>Katy Family Dentistry</td><td>Emergency Dentist in Katy</td></tr>
<tr><td>Headline 2</td><td>Your Smile Matters</td><td>Seen Today for Tooth Pain</td></tr>
<tr><td>Headline 3</td><td>New Patients Welcome</td><td>Most PPO Plans Accepted</td></tr>
<tr><td>Description 1</td><td>Providing gentle, caring dental care to families in the Katy area for years.</td><td>Broken tooth or swelling? Call by 3 p.m. for a same-day visit. Off I-10 near Mason Rd.</td></tr>
</tbody></table></div>
<p>Why it works: someone searching “emergency dentist katy” is in pain and wants to know one thing, which is whether you can see them today. “Your Smile Matters” answers a question nobody asked. The landmark helps people picture the drive. Only claim same-day if the front desk can really deliver it, and send this ad to an emergency page, not the homepage. Our {L('/blog/landing-pages-101/', 'landing pages guide')} covers what that page needs.</p>

<h3>3. Roof repair in Pearland after a storm</h3>
<div class="tbl bp-tbl"><table>
<thead><tr><th></th><th>Before</th><th>After</th></tr></thead>
<tbody>
<tr><td>Headline 1</td><td>Top Rated Roofing Experts</td><td>Roof Leak Repair in Pearland</td></tr>
<tr><td>Headline 2</td><td>Roofing Services</td><td>Tarp Today, Repair This Week</td></tr>
<tr><td>Headline 3</td><td>Get A Quote</td><td>Photos of Damage Before We Bid</td></tr>
<tr><td>Description 1</td><td>We are the leading roofing company with years of experience. Contact us now.</td><td>Local crew in Pearland. We document the damage with photos you can send your insurer.</td></tr>
</tbody></table></div>
<p>Why it works: after a storm, homeowners are wary of out-of-town crews knocking on doors. “Local crew” and “photos before we bid” speak to that fear directly. “Tarp today” handles the urgent part of the job and opens the door to the bigger one. Avoid promising that insurance will pay; you don’t control that.</p>

<h3>4. Sprinkler repair in Cypress</h3>
<div class="tbl bp-tbl"><table>
<thead><tr><th></th><th>Before</th><th>After</th></tr></thead>
<tbody>
<tr><td>Headline 1</td><td>Landscaping Services</td><td>Sprinkler Repair in Cypress</td></tr>
<tr><td>Headline 2</td><td>Beautiful Lawns</td><td>Leak Found or the Visit Is $0</td></tr>
<tr><td>Headline 3</td><td>Call For Details</td><td>Texas-Licensed Irrigator</td></tr>
<tr><td>Description 1</td><td>Full-service lawn and landscape company. Mowing, irrigation, beds and more.</td><td>Broken head or soggy yard? Book a 2-hour window online. Most repairs done same visit.</td></tr>
</tbody></table></div>
<p>Why it works: the “before” ad sells the whole company to someone with one broken sprinkler head. The “after” matches the search, takes the risk out of the visit, and offers a booking window, which is what busy homeowners in Bridgeland and Fairfield actually want. Run the guarantee past your own numbers first.</p>
<!--fig:rewrite-->
<!--fig:serviceareas-->"""),

            ("What should a Google ad description say?", f"""<p>Descriptions do two jobs the headlines can’t: prove the claim and tell people what to do next. Ninety characters is about one and a half sentences. A pattern that works in most local accounts:</p>
<ul>
<li><b>Description 1:</b> proof plus place. “Upfront pricing before we start. Serving Spring and The Woodlands.”</li>
<li><b>Description 2:</b> the next step. “Book online in 2 minutes or call. Evening and Saturday slots.”</li>
<li><b>Description 3:</b> an objection handled. “No surprise fees. You approve the price before any work begins.”</li>
<li><b>Description 4:</b> a seasonal or offer line you can swap out. “Freeze damage? We’re booking same-week repairs.”</li>
</ul>
<p>Every promise in the ad has to be true on the landing page. If the ad says $89 and the page says “call for pricing,” the click is wasted and the visitor leaves annoyed. If clicks are coming in and calls aren’t, read our guide to {L('/blog/google-ads-not-converting-clicks-no-calls/', 'Google Ads that get clicks but no calls')} before you rewrite anything else.</p>"""),

            ("Assets: sitelinks, callouts and call buttons", f"""<p>Assets (Google used to call them extensions) add extra lines and buttons under your ad. They make the ad physically bigger on a phone screen, and bigger ads get more taps. Google recommends using as many types as you can, per {SRC['effective']}.</p>
<!--fig:assets-->
<p><b>Sitelinks.</b> Extra links to specific pages. Link text is limited to 25 characters, you need at least 2 for them to show, and Search ads can show up to 6 on desktop and 8 on mobile, per {SRC['sitelinks']}. Google suggests at least four, with descriptions. For a Houston HVAC company: “AC Repair,” “Heating Repair,” “Maintenance Plans,” “Financing Options,” “Service Areas,” “Reviews.” Each should go to its own page, not the homepage with a different label.</p>
<p><b>Callouts.</b> Short, non-clickable phrases. Limit 25 characters, at least 2 needed, and up to 10 can show depending on space, per {SRC['callouts']}. Good ones are specific: “Licensed in Texas,” “Saturday Appointments,” “Bilingual Technicians,” “Financing Available.” Google’s {SRC['calloutpol']} disallow exclamation marks and other attention-grabbing punctuation, and callouts can’t repeat text from your headlines or sitelinks.</p>
<p><b>Call assets.</b> A call button under the ad on phones, and a number with a QR code on desktop, per {SRC['call']}. Three details trip people up. The number has to be entered in E.164 format (+17135550123, no spaces). The exact number must appear on your website, or your domain must be verified in Search Console, so dynamic call-tracking numbers can block verification. And you can schedule the asset to show only when someone will answer, which matters if your office closes at 5. Turn on call reporting so calls count as conversions. Google also says call-only ads are being fully retired in February 2027, so the call asset is how you’ll get a call button from here on.</p>
<p>Want to know whether calls from these ads turn into jobs? Set up tracking first with our guide to {L('/blog/track-form-submissions-phone-calls-ga4-google-ads/', 'tracking calls and forms in GA4 and Google Ads')}.</p>"""),

            ("Writing ads for the whole Houston map", f"""<p>Greater Houston is too big for one ad. Someone searching in Pearland doesn’t want “Serving The Woodlands,” and a Conroe homeowner on I-45 may never drive to Sugar Land for a dentist. If you serve several areas, split ad groups by area and put the town in the headlines. It costs an afternoon and usually lifts click-through.</p>
<p>Check one setting while you’re in there. Under Campaign settings, Locations, Location options, choose “Presence: People in or regularly in your targeted locations.” The other option also shows your ads to people elsewhere who are just interested in Houston, which is rarely what a plumber wants.</p>
<p>For the full setup, budgets and bidding, start with our {L('/blog/small-business-guide-google-ads-2026/', 'small business guide to Google Ads')}. If competitors are bidding on your name, our post on {L('/blog/competitors-bidding-on-your-brand-name/', 'competitors bidding on your brand')} covers what to do. And {L('/blog/google-ads-cost-per-click-houston-benchmarks/', 'Houston cost-per-click benchmarks')} will tell you what those clicks should cost.</p>"""),

            (None, f"""<p>Ad copy is the cheapest lever in a Google Ads account: rewriting it costs nothing in media spend. But if the account under it is badly built, better copy just buys more of the wrong clicks. Our {L('/services/search-marketing/', 'search marketing')} team writes and manages Google Ads for businesses across Houston and The Woodlands. If your ads read like everyone else’s and you’d like them rewritten by people who do this every day, <a href="/contact/">get in touch</a> and tell us what you sell and where.</p>"""),
        ],
        "faq": [
            ("Can I put my phone number in a Google ad headline?",
             "No. Google's Editorial policy does not allow phone numbers typed into ad text, and ads that include them can be disapproved. Use a call asset instead. It adds a call button on phones and a number with a QR code on desktop, can be scheduled for business hours, and with call reporting turned on it can count calls as conversions so you know which ads make the phone ring."),
            ("Why does Google show only some of my headlines?",
             "Responsive search ads mix and match your assets for each search, and only up to three headlines and two descriptions appear at once. Google says headline 1 and description 1 usually show, while headline 2, headline 3 and description 2 are not guaranteed. That is why every headline needs to make sense alone. Check the asset report in Google Ads to see which ones are being used most."),
            ("Should I use dynamic keyword insertion in my Google Ads?",
             "Sometimes, with care. Keyword insertion swaps the searcher's keyword into your headline, which can raise relevance, but it can also produce awkward or wrong headlines if your keyword list is loose, like an ad that repeats a misspelling or a competitor's name. We use it sparingly in tightly themed ad groups and never in a headline that has to read perfectly. Plain written headlines are safer for most local businesses."),
            ("How often should I change my Google Ads copy?",
             "Less often than people think. Give a new responsive search ad a few weeks and enough impressions before judging it. Then replace the weakest headlines rather than rewriting the whole ad, and keep the strong ones. Seasonal lines, like freeze or hurricane messages in Houston, can rotate in and out of a description. Changing everything at once makes it impossible to know what helped."),
            ("What is a good click-through rate for Google Ads in Houston?",
             "It depends heavily on the industry and how specific the search is. Branded searches often get very high click-through rates, while broad service searches get much lower ones. Rather than chasing a national benchmark, compare ad groups inside your own account and look for outliers. A low rate usually means the ad does not match the search, the location is missing, or the offer is weaker than the competitors' ads."),
        ],
        "figures": {
            "limits": {
                "type": "stats",
                "title": "Responsive search ad limits",
                "stats": [["15", "headlines allowed, 3 required"], ["30", "characters per headline"], ["4", "descriptions allowed, 2 required"], ["90", "characters per description"]],
                "note": "Source: Google Ads Help, About responsive search ads",
                "alt": "Google Ads responsive search ad character limits for Houston and The Woodlands advertisers writing ads that get clicks",
                "caption": "Up to 3 headlines and 2 descriptions show at once, so write each one to stand alone.",
            },
            "buckets": {
                "type": "checklist",
                "title": "Fill 15 headlines from six buckets",
                "sub": "Two or three headlines from each, all under 30 characters",
                "items": ["Problem plus place: AC Repair in Spring, TX", "Speed: Same-Day Service Available", "Price or offer: $89 Diagnostic, $0 With Repair", "Proof: a current, true review count", "Trust: Licensed and Insured in Texas", "Action: Book Online in 2 Minutes"],
                "alt": "Checklist of six Google Ads headline types for Houston and The Woodlands businesses writing responsive search ads",
                "caption": "Variety across buckets is what ad strength rewards. Synonyms in one bucket don’t count.",
            },
            "pinning": {
                "type": "steps",
                "title": "Should you pin this asset?",
                "steps": [["Is it legally required?", "A Texas license number in an HVAC ad, for example. Pin it to a slot that always shows."], ["Is it your brand name?", "Pin two or three versions to headline 1, not one."], ["Does it only make sense first?", "Rewrite it so it reads fine in any position."], ["None of the above?", "Leave it unpinned and let Google test it."], ["Check ad strength after", "If it drops to Poor, you pinned too much."]],
                "alt": "Decision steps for pinning Google Ads headlines and descriptions for Houston and The Woodlands businesses",
                "caption": "Pin for rules, not for taste. Every pin narrows what Google can test.",
            },
            "rewrite": {
                "type": "columns",
                "title": "What a rewrite can do to click-through rate",
                "sub": "Before vs. after, same keywords and budget",
                "labels": ["HVAC before", "HVAC after", "Dental before", "Dental after"],
                "values": [38, 72, 45, 80],
                "highlight": [1, 3],
                "y_label": "Relative CTR",
                "note": "Illustrative example. Not real client data; your results depend on competition and offer.",
                "alt": "Illustrative chart of Google Ads click-through rate before and after ad copy rewrites for Houston and The Woodlands businesses",
                "caption": "The biggest jumps usually come from adding the town and a specific promise, not from clever wording.",
            },
            "serviceareas": {
                "type": "map",
                "title": "Four example businesses, four service areas",
                "sub": "Each ad names the town the searcher is in",
                "highlight": ["Spring", "The Woodlands", "Katy", "Pearland", "Cypress"],
                "alt": "Map of Greater Houston showing service areas for four example Google Ads rewrites in Spring, The Woodlands, Katy, Pearland and Cypress",
                "caption": "Serving the whole metro? Split ad groups by area so the headline can name the town.",
            },
            "assets": {
                "type": "bars",
                "title": "Character limits by ad part",
                "items": [["Description", 90, "90"], ["Headline", 30, "30"], ["Sitelink text", 25, "25"], ["Callout", 25, "25"], ["Display path (each)", 15, "15"]],
                "highlight": [2, 3],
                "note": "Sources: Google Ads Help pages for responsive search ads, sitelinks and callouts",
                "alt": "Bar chart of Google Ads character limits for headlines, descriptions, sitelinks and callouts for Houston and The Woodlands advertisers",
                "caption": "Sitelinks and callouts are tiny. Write them as labels, not sentences.",
            },
            "beforeafter": {
                "type": "compare",
                "title": "Ad copy that gets skipped vs. clicked",
                "left": {"title": "Gets skipped", "items": ["Best, top, quality, leading", "No town or neighborhood", "Call today with no reason why", "Same ad for every service"]},
                "right": {"title": "Gets clicked", "items": ["The searcher’s exact problem", "Spring, Katy, Pearland in the headline", "A specific offer, speed or price", "One ad group per service and area"]},
                "alt": "Comparison of weak and strong Google Ads copy for Houston and The Woodlands local businesses",
                "caption": "Every word on the left could describe any company. Every line on the right describes one.",
            },
        },
    },

    # ------------------------------------------------------------------ post 3: Facebook ad examples
    {
        "slug": "facebook-ad-examples-local-business",
        "title": "Facebook Ad Examples for Local Businesses (and Why They Work)",
        "seo_title": "Facebook Ad Examples for Local Businesses & Why They Work",
        "desc": "12 Facebook ad examples for local businesses, with the copy, the creative and a teardown of why each works, plus Meta’s current text and image specs.",
        "category": "Paid Social",
        "icons": ["Meta", "Facebook", "Instagram"],
        "art": "b6",
        "hero": "play",
        "hero_alt": "Illustration of a social video post for Facebook ad examples for local businesses in Houston and The Woodlands",
        "related": ["why-facebook-ads-stopped-working", "facebook-instagram-ads-local-businesses", "facebook-lead-ads-bad-leads-fix-quality"],
        "sections": [
            (None, f"""<p>What does a Facebook ad that works for a local business actually look like? Not the polished brand videos in marketing case studies. The kind a plumber in Conroe or a bakery in Tomball can make this week.</p>
<p><b>Facebook ads that work for local businesses stop the scroll with something recognizably local or personal, say one specific thing in the first line, show a real person or a real result, and ask for one easy action.</b> They look like a post from a neighbor more than an ad from a brand.</p>
<p>Below are 12 example ads across different industries. <b>All of them are invented</b>: the businesses, the copy and the creative are ours, written to show patterns, not real campaigns or real results. Each has the copy, a description of the image or video, and a teardown. After the examples are Meta’s current specs, the policy traps, and how to build your own.</p>
<!--fig:anatomy-->"""),

            ("Example 1: AC tune-up, Spring (invented)", """<p><b>Primary text:</b> “It hit 97 in Spring yesterday. If your AC is making a new noise, it’s telling you something. $89 tune-up this week only, and Marcus will text you a photo of anything he finds.”<br>
<b>Headline:</b> “$89 AC Tune-Up in Spring”<br>
<b>Creative:</b> A phone video of a technician pulling a filthy filter out of a return vent, held up to the camera. No music, just the sound of the house.<br>
<b>Button:</b> Book Now</p>
<p><b>Teardown:</b> The temperature and the town make it impossible to scroll past as a generic ad. The dirty filter is gross enough to stop a thumb. Naming the tech and promising a photo answers the unspoken fear about being upsold.</p>"""),

            ("Example 2: Family dentist, Katy (invented)", """<p><b>Primary text:</b> “Dr. Patel here. Lots of Katy parents ask whether a 3-year-old is too young for a first visit. It isn’t. Here’s what that visit actually looks like (about 20 minutes, mostly counting teeth and a sticker).”<br>
<b>Headline:</b> “Kids’ First Visits in Katy”<br>
<b>Creative:</b> A 15-second video of the dentist talking to camera in the office, then a shot of the sticker wall.<br>
<b>Button:</b> Learn More</p>
<p><b>Teardown:</b> It answers a real question parents have instead of announcing “new patients welcome.” The face of the dentist does more for trust than any stock photo of a smiling family. It’s an education ad that quietly sells the appointment.</p>"""),

            ("Example 3: Restaurant, The Woodlands (invented)", """<p><b>Primary text:</b> “The patio’s open again. First cool front of the year, so the fire pits are on and the brisket tacos are back on the menu through November.”<br>
<b>Headline:</b> “Patio Season Is Back”<br>
<b>Creative:</b> A slow, overhead shot of a table of tacos at dusk, string lights in the background, a hand reaching in.<br>
<b>Button:</b> Get Directions</p>
<p><b>Teardown:</b> Everyone in The Woodlands knows the feeling of the first cool front, and the ad borrows it. It’s targeted to a tight radius around the restaurant, so the “Get Directions” button makes sense. Food shot from above, at the right time of day, still beats any graphic.</p>"""),

            ("Example 4: Roofer after a storm, Pearland (invented)", """<p><b>Primary text:</b> “If Tuesday’s hail hit your street in Pearland, here’s how to check your roof from the ground, without a ladder. If you see what’s in photo 3, call us before you call anyone knocking on doors.”<br>
<b>Headline:</b> “Check Your Roof, No Ladder”<br>
<b>Creative:</b> A carousel of four photos: a dented gutter, granules in a downspout, a cracked shingle seen from a driveway, and the owner standing next to the company truck.<br>
<b>Button:</b> Send Message</p>
<p><b>Teardown:</b> It gives away something useful first, which builds trust in a category famous for storm chasers. The last card puts a face and a truck with a local name on it. “Send Message” is lower pressure than “Call Now” for a homeowner who isn’t sure yet.</p>"""),

            ("Example 5: Plumber before a freeze, Conroe (invented)", """<p><b>Primary text:</b> “Freeze warning Thursday night for Montgomery County. 4 things to do before bed: drip the faucets, open the sink cabinets, cover outdoor spigots, and know where your main shutoff is. Save this post.”<br>
<b>Headline:</b> “Freeze Prep in 4 Steps”<br>
<b>Creative:</b> A plain square graphic with the four steps in big type on a blue background, company logo small in the corner.<br>
<b>Button:</b> Call Now</p>
<p><b>Teardown:</b> Text-heavy images work when the text is the value. This one gets shared to family group chats, which spreads it for free. Run it the day the warning goes out, then switch to a “burst pipe? we’re on call” version the morning after.</p>"""),

            ("Example 6: Gym, Cypress (invented)", """<p><b>Primary text:</b> “Our 6 a.m. class has 14 regulars, a guy named Pete who has never missed a Tuesday, and two open spots. First week is on us.”<br>
<b>Headline:</b> “Try the 6 a.m. Crew Free”<br>
<b>Creative:</b> A real phone video from the back of a class, people laughing between sets, ending on the coach waving at the camera.<br>
<b>Button:</b> Sign Up</p>
<p><b>Teardown:</b> It sells the people, not the equipment, because that’s why people stay at a small gym. Notice what it doesn’t say: nothing about anyone’s body or weight. Meta’s rules on personal attributes make “Tired of your belly fat?” a policy problem as well as a turnoff (more on that below).</p>"""),

            ("Example 7: Dog groomer, Kingwood (invented)", """<p><b>Primary text:</b> “Before and after: Biscuit came in looking like a mop and left looking like a dog. We have three Saturday openings in Kingwood this month.”<br>
<b>Headline:</b> “Saturday Grooming Openings”<br>
<b>Creative:</b> A split image, the shaggy dog on the left, the groomed one on the right, both on the same table so it’s obviously the same dog.<br>
<b>Button:</b> Book Now</p>
<p><b>Teardown:</b> Pet before-and-afters are the most shareable creative a local business can make. Naming the dog makes it a story. The scarce Saturday slots give a reason to book now, and they’re only worth saying if they’re real.</p>"""),

            ("Example 8: Real estate agent, Humble and Atascocita (invented)", """<p><b>Primary text:</b> “What did homes near Lake Houston actually sell for this fall? I put the numbers for 10 recent sales in one short guide. No sign-up wall.”<br>
<b>Headline:</b> “Lake Houston Sales Guide”<br>
<b>Creative:</b> The agent standing on a dock at golden hour, holding a printed copy of the guide.<br>
<b>Button:</b> Download</p>
<p><b>Teardown:</b> It offers the information sellers want most, which is what homes like theirs are worth. Because it’s a housing ad, it has to run under Meta’s Housing special ad category, which locks age and gender targeting and requires a radius of at least 15 miles with no ZIP code targeting. The creative and copy have to do the targeting work instead, which is why “Lake Houston” is in the headline.</p>"""),

            ("Example 9: Boutique, Tomball (invented)", """<p><b>Primary text:</b> “New fall arrivals came in this morning. Our owner Kim styled three looks for under $120 each. Shop them in the store on Main Street or online tonight.”<br>
<b>Headline:</b> “3 Fall Looks Under $120”<br>
<b>Creative:</b> A carousel, one card per outfit, shot on a real customer-sized model in front of the store’s brick wall, price on each card.<br>
<b>Button:</b> Shop Now</p>
<p><b>Teardown:</b> Prices on the card filter out people who’d bounce at the price, which keeps the cost of each sale down. The brick wall says “local shop” better than any copy could. Carousels suit any business with more than one product to show.</p>"""),

            ("Example 10: Med spa, Sugar Land (invented)", """<p><b>Primary text:</b> “Our nurse injector Ana answers the five questions she gets most about Botox, including how long it lasts and what the first appointment is like. Consultations in Sugar Land are by appointment.”<br>
<b>Headline:</b> “Botox Questions, Answered”<br>
<b>Creative:</b> A calm, well-lit talking-head video of the injector, with captions, filmed in the treatment room.<br>
<b>Button:</b> Learn More</p>
<p><b>Teardown:</b> Med spa ads go wrong when they point at a flaw. Meta’s Advertising Standards say ads can’t assert or imply personal attributes, including physical health, so “Hate your wrinkles?” is out. Answering questions from a qualified person is allowed, builds trust and pre-sells the consult. Texas has its own rules on who can perform and advertise these treatments, so check with your medical director.</p>"""),

            ("Example 11: Auto repair, east Houston, in Spanish (invented)", f"""<p><b>Primary text:</b> “¿Se prendió la luz de ‘check engine’? Revisamos el código gratis y le explicamos en español qué significa antes de hacer cualquier trabajo.”<br>
<b>Headline:</b> “Diagnóstico gratis”<br>
<b>Creative:</b> The mechanic holding a code reader next to a dashboard with the check engine light on, talking to camera in Spanish.<br>
<b>Button:</b> Send WhatsApp Message</p>
<p><b>Teardown:</b> In the city of Houston, 47.1% of residents 5 and older speak a language other than English at home, per {SRC['census']}. An ad in Spanish, from someone who speaks it natively, isn’t a translation of an English ad; it’s written for the customer. The WhatsApp button matches how many of those customers already message businesses.</p>"""),

            ("Example 12: Tutoring center, The Woodlands (invented)", """<p><b>Primary text:</b> “Report cards come out in three weeks. If math homework has turned into a nightly argument at your house, our STAAR-prep group for grades 5 to 8 starts Monday. Six seats.”<br>
<b>Headline:</b> “Math Help Starts Monday”<br>
<b>Creative:</b> A photo of a kitchen table with a worksheet, a pencil and a tired-looking juice box. No faces.<br>
<b>Button:</b> Sign Up</p>
<p><b>Teardown:</b> “Nightly argument” is the scene every parent of a 6th grader knows, and it does more work than a list of credentials. Naming the Texas test makes it local and specific. A start date and a seat count give a reason to sign up this week.</p>
<!--fig:examplemap-->"""),

            ("What do the Facebook ads that work have in common?", f"""<p>Lay the 12 next to each other and the patterns are plain.</p>
<!--fig:patterns-->
<!--fig:formats-->
<p>A real local detail in the first line: a temperature, a town, a road, a weather event. A real person, named. One specific offer or piece of help. And a button that matches how ready the viewer is: “Learn More” for a dentist’s first-visit video, “Book Now” for an $89 tune-up.</p>
<p>What none of them have: stock photos, “We’re the #1 choice,” a wall of hashtags, or a list of every service the business offers. If you want help shooting this kind of creative on a phone, our post on {L('/blog/ugc-vs-influencers-creator-content/', 'UGC versus influencers')} covers who should be on camera.</p>
<!--fig:scrollfunnel-->"""),

            ("What are the Facebook ad specs in 2026?", f"""<p>These are Meta’s current recommendations for the two placements most local ads run in, from {SRC['feed']} and {SRC['story']}.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Spec</th><th>Facebook Feed image</th><th>Stories image</th></tr></thead>
<tbody>
<tr><td>Ratio</td><td>4:5</td><td>9:16</td></tr>
<tr><td>Recommended size</td><td>1440 x 1800 px</td><td>1440 x 2560 px</td></tr>
<tr><td>Minimum</td><td>600 px wide</td><td>500 px wide</td></tr>
<tr><td>File type and size</td><td>JPG or PNG, up to 30MB</td><td>JPG or PNG, up to 30MB</td></tr>
<tr><td>Primary text</td><td>50 to 150 characters</td><td>125 characters recommended</td></tr>
<tr><td>Headline</td><td>27 characters</td><td>Not shown in most Stories layouts</td></tr>
<tr><td>Safe zone</td><td>Not specified</td><td>Keep about 14% top, 35% bottom, 6% each side clear</td></tr>
</tbody></table></div>
<!--fig:specs-->
<p>Longer primary text is allowed; it just gets cut off behind “See more,” so the first line has to carry the ad. And the old rule that ad images could be no more than 20% text was dropped in September 2020, per {SRC['twenty']}. Meta still treats less text as a best practice, which is why the freeze-prep graphic in example 5 is the exception, not the template.</p>
<p>If you’re putting one image in front of both Feed and Stories, build it at 9:16 with everything important inside the safe zone, then let Meta crop to 4:5. Logos and phone numbers at the very bottom of a Stories image will be hidden behind the button.</p>"""),

            ("Policy traps for local Facebook ads", f"""<p>Two policies catch more local advertisers than any others.</p>
<p><b>Personal attributes.</b> Meta’s {SRC['standards']} say ads must not assert or imply personal attributes, including physical or mental health, medical conditions and financial status. “Struggling with debt?” and “Are you overweight?” both break it. Rewrite them about the service: “Debt consolidation questions, answered” or “Our 6 a.m. class has two open spots.”</p>
<p><b>Special Ad Categories.</b> Ads for housing, employment, financial products and services, and social issues or politics must be declared as such. For the first three, targeting is restricted to ages 18 to 65+, all genders, and a radius of at least 15 miles with no ZIP code targeting, per {SRC['sac']}. That includes realtors, mortgage brokers, apartment complexes and anyone running hiring ads. If your Meta account has already been restricted for something like this, our guide to {L('/blog/meta-ad-account-disabled-restricted-fix/', 'fixing a disabled Meta ad account')} walks through the appeal.</p>"""),

            ("How to build your own from these examples", f"""<p>Start with research that costs nothing. The {SRC['adlib']} shows every active ad from any Facebook page. Search for competitors in Katy, The Woodlands or wherever you work and look at which ads have been running longest; advertisers rarely keep paying for ads that don’t work.</p>
<!--fig:buildsteps-->
<p>Then make three versions: one built around a person on camera, one around a before-and-after or a result, and one around a useful tip. Run them to the same audience and let the numbers pick. If your ads used to work and suddenly don’t, the issue may be bigger than creative; we cover the usual causes in {L('/blog/why-facebook-ads-stopped-working/', 'why Facebook ads stop working')}.</p>
<p>And watch where the leads go. A great ad that fills a lead form nobody answers for two days is wasted money. Our post on {L('/blog/facebook-lead-ads-bad-leads-fix-quality/', 'fixing bad Facebook lead ad quality')} covers the form side, and {L('/blog/speed-to-lead-response-time-follow-up-crm/', 'speed to lead')} covers the follow-up.</p>"""),

            (None, f"""<p>Our {L('/services/paid-social-advertising/', 'paid social')} team plans, shoots and runs Facebook and Instagram ads for businesses across Houston and The Woodlands, and our {L('/services/creative-branding/', 'creative team')} handles the photos and video. If your ads look like everyone else’s in the feed and you want a set built around your own customers, <a href="/contact/">get in touch</a> and tell us what you sell and who buys it.</p>"""),
        ],
        "faq": [
            ("How much text should a Facebook ad have?",
             "Meta's Feed specs recommend primary text of roughly 50 to 150 characters and a headline of about 27 characters. Longer text is allowed, but it gets cut off behind a See more link, so the first line has to work by itself. For text inside the image, the old 20 percent limit was dropped in 2020, though Meta still treats less text as a best practice. Use text in the image only when it carries the value."),
            ("What is the best image size for Facebook ads?",
             "For Facebook Feed, Meta recommends a 4:5 image at 1440 by 1800 pixels, JPG or PNG, up to 30MB. For Stories and Reels-style placements, use 9:16 at 1440 by 2560 pixels and keep the top 14 percent, bottom 35 percent and about 6 percent on each side free of text and logos. Building one 9:16 version with everything inside the safe zone lets you cover both."),
            ("Do Facebook ads still work for small local businesses?",
             "They can, especially for businesses whose customers make decisions based on trust, look or habit, like restaurants, salons, gyms, dentists and home services. They work best with real local creative, a clear offer, a tight geographic target and fast follow-up on leads. They work poorly when the ad looks like stock content, the offer is vague, or nobody answers the leads that come in."),
            ("Can a realtor target a specific ZIP code with Facebook ads?",
             "No. Real estate ads fall under Meta's Housing special ad category, which removes ZIP code targeting and requires any location to include a radius of at least 15 miles. Age and gender targeting are also locked to everyone 18 and up. Agents can still reach the right sellers by naming the neighborhood, school zone or lake area in the copy and creative so the right people self-select."),
            ("How many Facebook ads should a local business run at once?",
             "Start with three different creative ideas per audience, such as a person talking to camera, a before-and-after and a useful tip, rather than ten small variations of one image. That gives Meta real differences to test without spreading a small budget too thin. After a couple of weeks, turn off the weakest, keep the winner and add one new idea to challenge it."),
        ],
        "figures": {
            "anatomy": {
                "type": "steps",
                "title": "The four parts of a local Facebook ad",
                "steps": [["First line of primary text", "A local or personal detail that makes someone stop. It has to work before See more."], ["Creative", "A real person, a real result or a useful tip. Phone video is fine."], ["Headline", "The offer or the promise, around 27 characters."], ["Button", "Matched to how ready they are: Learn More, Send Message or Book Now."]],
                "alt": "Four parts of a Facebook ad for local businesses in Houston and The Woodlands: first line, creative, headline and button",
                "caption": "Most weak local ads fail at step 1. The first line reads like a brochure.",
            },
            "examplemap": {
                "type": "map",
                "title": "Where the 12 example ads are set",
                "sub": "Invented businesses across Greater Houston",
                "highlight": ["Spring", "Katy", "The Woodlands", "Pearland", "Conroe", "Cypress", "Kingwood", "Atascocita", "Tomball", "Sugar Land", "Houston"],
                "alt": "Map of Greater Houston showing locations of 12 invented Facebook ad examples for local businesses from The Woodlands to Pearland",
                "caption": "Each ad names its town. A radius target plus a town name in the copy is a strong pair.",
            },
            "patterns": {
                "type": "compare",
                "title": "Local Facebook ads: skipped vs. stopped on",
                "left": {"title": "Skipped", "items": ["Stock photo of a smiling family", "“We’re the #1 choice”", "Every service in one ad", "Points at a flaw: “Hate your…?”"]},
                "right": {"title": "Stopped on", "items": ["A named person on a phone video", "A local detail: town, weather, road", "One offer or one useful tip", "Answers a question customers ask"]},
                "alt": "Comparison of Facebook ad creative that gets skipped versus noticed for Houston and The Woodlands local businesses",
                "caption": "The right column is also cheaper to make. You need a phone and a real employee.",
            },
            "scrollfunnel": {
                "type": "funnel",
                "title": "From scroll to lead, one ad",
                "stages": [["Saw the ad", "20,000"], ["Stopped scrolling", "4,000"], ["Read the text", "1,200"], ["Tapped the button", "260"], ["Became a lead", "38"]],
                "note": "Illustrative example",
                "alt": "Illustrative funnel of a Facebook ad for a Houston and The Woodlands local business from impressions to leads",
                "caption": "The biggest drop is the first one. That’s why the first second of creative matters most.",
            },
            "specs": {
                "type": "stats",
                "title": "Meta specs to remember",
                "stats": [["4:5", "Feed image ratio, 1440 x 1800 px"], ["9:16", "Stories image ratio, 1440 x 2560 px"], ["27", "characters for a Feed headline"], ["35%", "of a Stories image bottom kept clear"]],
                "note": "Source: Meta Ads Guide",
                "alt": "Meta Facebook and Instagram ad specs for Houston and The Woodlands local businesses: ratios, headline length and safe zone",
                "caption": "Design once at 9:16 with a safe zone and you can cover most placements.",
            },
            "buildsteps": {
                "type": "checklist",
                "title": "Before you launch your first local ad",
                "items": ["Looked at competitors in Meta Ad Library", "First line works without See more", "A real person or result in the creative", "Town or neighborhood named", "One offer, one button", "Special Ad Category checked if needed", "No personal-attribute phrasing", "Someone answers leads within minutes"],
                "alt": "Pre-launch checklist for Facebook ads for local businesses in Houston and The Woodlands",
                "caption": "The last item decides more results than the other seven combined.",
            },
            "formats": {
                "type": "bars",
                "title": "Which creative type the 12 examples use",
                "items": [["Short phone video", 6, "6"], ["Photo or before-and-after", 3, "3"], ["Carousel", 2, "2"], ["Text graphic", 1, "1"]],
                "highlight": [0],
                "alt": "Bar chart of creative formats used in 12 Facebook ad examples for Houston and The Woodlands local businesses",
                "caption": "Counted from the invented examples above. Simple phone video leads because it shows real people, which is what local buyers want to see.",
            },
        },
    },
]
