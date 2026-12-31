"""Batch 26 (module z_e): a QR code placement and tracking guide, a workshop/class playbook for local businesses, and
a business name scorecard for marketing and SEO, all for Houston and The Woodlands owners.

Research, QR post: FTC consumer alert of Sept. 3, 2026 (scammers covering legit QR codes on parking meters; check the
previewed link); FBI/IC3 PSA I-011822-PSA, Jan. 18, 2022 (tampered QR codes, check URL, inspect for stickers, don't
download apps or pay from codes); ABC13, Jan. 5, 2022 (fraudulent codes found on Houston on-street pay stations on
McKinney, Polk and Bell; city doesn't use QR codes on its 900+ pay stations; San Antonio and Austin found them first);
ParkHouston's own notice of the same date; Denso Wave's qrcode.com (four-module quiet zone; error correction levels,
M is 15%, Q is 25%, Q or H suggested where codes get dirty); Google Business Profile help, "Create a Google link or QR
code to request reviews" (Read reviews > Get more reviews; QR only on a computer browser; incentives prohibited);
Google Analytics help on URL builders and campaign parameters. The 10:1 distance-to-size rule is labeled as a rule of
thumb, not a standard. No QR-usage survey numbers were used because we couldn't find a current one we trusted.

Research, workshop post: Harris County Public Library meeting room policy (no selling or soliciting, no admission or
registration fees, meetings open to the public, no implied library sponsorship, requests up to 12 weeks ahead, no
charge); Houston Public Library meeting room terms (no private business, no business cards or collecting contacts to
sell later, free and open, up to 90 days ahead, Central Library rooms $25/hour); The Woodlands Township parks
rentals page (pavilions bookable online, recreation center rentals under separate policy); Houston Permitting Center
temporary food dealer permit (per event, $83.22 for one day, late fee $59.45); TABC special events page (private event
criteria for licensed retailers, nonprofit NT permit); Google Business Profile posts help (Update, Offer, Event; event
needs title and start and end dates; phone numbers in posts may be rejected); Eventbrite US fees (no fees for free
events; 3.7% + $1.79 per ticket plus 2.9% processing on paid tickets). Attendance and conversion numbers are labeled
illustrative. We did not state occupancy or fire-code rules because they vary by building and jurisdiction.

Research, name post: Google's "Guidelines for representing your business on Google" (name must reflect the
real-world name; no taglines, store codes, service or location information; legal terms only with real-world proof;
unnecessary info can lead to suspension); Texas SOS Form 503 instructions (entities file with SOS, $25, up to 10
years, county filing removed for entities by HB 3609 effective Sept. 1, 2019); Texas SOS name-filing FAQs (sole
proprietors and general partnerships file with the county clerk in each county with an office; an assumed name gives
no exclusive rights; preliminary name checks at 512-463-5555); Harris County Clerk personal records page (assumed name
search; $24 notarized or $25 non-notarized for the first owner); Texas SOS trademark FAQs (must be in use in Texas, no
intent-to-use, 5-year term, no (R) symbol for state marks); USPTO summary of 2025 fee changes ($350 per class base,
$100 insufficient information, $200 free-form ID, effective Jan. 18, 2025); Webhosting.today on Verisign's .com
wholesale price ($10.97 from Nov. 1, 2026). Montgomery and Fort Bend county DBA fees weren't confirmed, so we say
"check your county clerk." Attorney fee ranges were left out.
"""

A = lambda url, name: f'<a href="{url}" target="_blank" rel="noopener">{name}</a>'  # noqa: E731

SRC = {
    # QR post
    "ftc": A("https://www.consumer.ftc.gov/consumer-alerts/2026/09/see-qr-code-parked-somewhere-dont-scan-ityet", "the FTC’s September 2026 consumer alert"),
    "fbi": A("https://www.ic3.gov/PSA/2022/PSA220118", "the FBI’s Internet Crime Complaint Center"),
    "abc13qr": A("https://abc13.com/parkhouston-houston-parking-fraud-qr-codes-scam/11429314/", "ABC13"),
    "parkhou": A("https://www.houstontx.gov/parking/20220105.html", "ParkHouston’s notice"),
    "qrquiet": A("https://www.qrcode.com/en/howto/code.html", "Denso Wave, the company that invented the QR code"),
    "qrec": A("https://www.qrcode.com/en/about/error_correction.html", "Denso Wave’s error correction page"),
    "gbpqr": A("https://support.google.com/business/answer/16816815?hl=en", "Google’s help page on review links and QR codes"),
    "ga4utm": A("https://support.google.com/analytics/answer/10917952", "Google Analytics’ URL builder help page"),
    # workshop post
    "hcpl": A("https://hcpl.net/meeting-study-room-policy/", "Harris County Public Library’s meeting room policy"),
    "hpl": A("https://askhpl.houstonlibrary.org/faq/364782", "Houston Public Library’s meeting room terms"),
    "twparks": A("https://www.thewoodlandsparks.com/Parks/Rentals-Reservations", "The Woodlands Township’s rentals page"),
    "hhdfood": A("https://www.houstonpermittingcenter.org/hhd1010", "the Houston Permitting Center"),
    "tabc": A("https://tabc.texas.gov/enforcement/special_events.asp", "TABC’s special events page"),
    "gbpposts": A("https://support.google.com/business/answer/7342169?hl=en", "Google’s help page on Business Profile posts"),
    "eventbrite": A("https://eventbrite.com/fees", "Eventbrite’s pricing page"),
    # name post
    "gbpname": A("https://support.google.com/business/answer/3038177?hl=en", "Google’s guidelines for representing your business"),
    "sos503": A("https://www.sos.texas.gov/corp/instructions/503.shtml", "the Texas Secretary of State’s Form 503 instructions"),
    "sosfaq": A("https://www.sos.texas.gov/corp/namefilingsfaqs.shtml", "the Secretary of State’s name filing FAQs"),
    "hcclerk": A("https://www.cclerk.hctx.net/PersonalRecords.aspx", "the Harris County Clerk"),
    "sostm": A("https://www.sos.texas.gov/corp/tradefaqs.shtml", "the Secretary of State’s trademark FAQs"),
    "uspto": A("https://www.uspto.gov/trademarks/fees-payment-information/summary-2025-trademark-fee-changes", "the USPTO’s 2025 fee summary"),
    "verisign": A("https://webhosting.today/2026/05/21/verisign-starts-a-four-year-com-price-cycle-the-first-7-hits-in-november/", "Webhosting.today"),
}

L = lambda href, text: f'<a href="{href}">{text}</a>'  # noqa: E731

POSTS = [
    # ------------------------------------------------------------------ post 1: QR codes
    {
        "slug": "qr-code-marketing",
        "title": "QR Code Marketing for Small Businesses: Where They Work and How to Track Them",
        "seo_title": "QR Code Marketing for Small Businesses: Where They Work",
        "desc": "Where QR codes earn scans for Houston and The Woodlands businesses (signs, mailers, receipts, menus), how big to print them, and how to track every scan.",
        "category": "Local marketing",
        "icons": ["Google Analytics", "Google Business Profile", "Google"],
        "art": "b5",
        "hero": "receipt",
        "hero_alt": "Illustration of a printed receipt with a QR code for QR code marketing by Houston and The Woodlands small businesses",
        "related": ["utm-parameters-explained", "eddm-direct-mail-cost-the-woodlands-houston", "call-tracking-which-ads-make-phone-ring"],
        "sections": [
            (None, f"""<p>Our verdict, up front: QR codes work for a small business when the person looking at them is standing still, holding a phone and already a little interested. They mostly fail on things that move past people at 45 miles an hour.</p>
<p><b>The short answer:</b> put QR codes on mailers, receipts and invoices, menus and table tents, yard signs, counter cards and parked vehicles. Print them big enough for the scanning distance, point each one at a specific page instead of your homepage, and tag every code with UTM parameters so Google Analytics shows which placement brings in leads.</p>
<p>That last part is where most Houston businesses lose the plot. They print one code, slap it on everything from the van to the business card, and six months later have no idea whether anyone scanned it. A code you can’t measure is just a decoration that some people happen to tap.</p>
<p>So this guide goes placement by placement, then covers sizing, static versus dynamic codes, tracking, and the scam problem that’s made some customers wary of scanning at all.</p>
<!--fig:placements-->"""),

            ("Where do QR codes actually work for a local business?", f"""<p>The test we use is simple: at the moment someone sees the code, can they scan it safely and comfortably, and is there a reason to? If the answer to either half is no, spend the ink on a phone number or a short web address instead.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Placement</th><th>Typical scan distance</th><th>Works?</th><th>Best destination</th></tr></thead>
<tbody>
<tr><td>Direct mail and door hangers</td><td>Arm’s length</td><td>Yes, one of the best</td><td>Offer page with a short form</td></tr>
<tr><td>Receipts, invoices, leave-behinds</td><td>Arm’s length</td><td>Yes</td><td>Google review link or maintenance plan signup</td></tr>
<tr><td>Menus, table tents, counter cards</td><td>Under 3 feet</td><td>Yes</td><td>Menu, loyalty signup, online ordering</td></tr>
<tr><td>Yard signs at job sites</td><td>5 to 15 feet</td><td>Sometimes, if big enough</td><td>Project gallery or quote form for that neighborhood</td></tr>
<tr><td>Storefront windows</td><td>3 to 10 feet</td><td>Yes after hours</td><td>Booking page or hours and phone</td></tr>
<tr><td>Parked trucks and vans</td><td>5 to 20 feet</td><td>Only when parked, on the rear doors</td><td>Quote form or service page</td></tr>
<tr><td>Trucks in traffic, billboards</td><td>50 feet and up</td><td>No</td><td>Use a short URL or phone number</td></tr>
</tbody></table></div>
<p>Notice what wins: things people hold. A mailer sits on a kitchen counter in Kingwood for three days. A receipt is in someone’s hand at the exact moment they’re happiest with you. A menu has a captive audience waiting on food. Those are the placements where a code earns its space.</p>
<p>A billboard on I-45 is the opposite. Nobody should be scanning anything while merging near the Woodlands Parkway exit, and the code would have to be enormous to work from the road anyway. If you’re buying outdoor, a short, memorable web address does the job a QR code can’t.</p>"""),

            ("Placement by placement: what to put on each one", f"""<p><b>Direct mail.</b> This is the strongest use we know of for a QR code. Someone holding a postcard can scan it in two seconds, and you can give every mail drop its own code, so you know which carrier routes in The Woodlands or Cypress responded. If you’re sending Every Door Direct Mail, the costs and route-picking are in our {L('/blog/eddm-direct-mail-cost-the-woodlands-houston/', 'EDDM cost guide for The Woodlands and Houston')}. Put the code next to the offer, not in a corner by the return address, and print the web address under it for people who would rather type.</p>
<p><b>Receipts and invoices.</b> The best thing a receipt QR code can do is ask for a review. Google Business Profile now generates a review link and QR code for you: from your profile, select Read reviews, then Get more reviews, per {SRC['gbpqr']}. The QR version only generates on a computer browser, not on a phone. The same page is blunt that offering discounts or freebies in exchange for reviews is prohibited, so the receipt should say “Tell us how we did,” not “Review us for 10% off.” Our post on the {L('/blog/fake-reviews-rule-local-businesses/', 'FTC fake reviews rule')} covers why that matters beyond Google. HVAC and plumbing companies can also print a second code on the invoice that goes to their maintenance plan signup.</p>
<p><b>Menus, table tents and counter cards.</b> Restaurants in Houston got used to QR menus during 2020, and customers are comfortable with them now. Our advice is to keep a printed menu available and use the code for something that earns you more: a loyalty signup, direct online ordering that skips the delivery app commission, or a catering inquiry form. The {L('/blog/restaurant-direct-online-ordering-vs-delivery-apps/', 'direct ordering vs. delivery apps')} post runs through that math.</p>
<p><b>Yard signs.</b> A roofer’s or pool builder’s sign in front of a finished project in Atascocita gets read by neighbors walking dogs. A code helps here, if it’s large enough (more on size below) and points to photos of that kind of project plus a quote form. Before you plant signs, check the rules; deed restrictions in The Woodlands and many Houston-area HOAs limit them, and our {L('/blog/business-sign-rules-the-woodlands-houston/', 'sign rules guide')} covers the common limits.</p>
<p><b>Trucks and vans.</b> Put the code on the rear doors at roughly eye level, where someone in a parking lot or a driveway can walk up to it. Skip it on the side panels at highway height; that space is better spent on your name, your phone number and what you do in five words.</p>
<p><b>Storefront windows.</b> A window code earns its keep after closing time. A med spa on Research Forest Drive or a boutique in Old Town Spring can point it to online booking, so the person reading your hours at 8 p.m. can still become a customer.</p>
<!--fig:scanfunnel-->"""),

            ("How big should a QR code be?", f"""<p>Bigger than most designers want to make it. The working rule of thumb in print is roughly 10 to 1: the scanning distance should be no more than about ten times the width of the code. It isn’t an official standard, and phone cameras keep improving, but it’s a safe floor.</p>
<!--fig:sizes-->
<p>Two technical details matter as much as the size. First, the blank margin. {SRC['qrquiet']}, says a QR code needs a quiet zone four modules wide on every side (a module is one of the little squares). Designers love to crop that margin or put the code right against a photo, and then wonder why phones struggle.</p>
<p>Second, error correction. QR codes carry backup data so a scratched or partly covered code still reads. Level M restores about 15% of the code and Level Q about 25%, per {SRC['qrec']}, which recommends the higher levels for codes that will get dirty. A yard sign baking in a Houston August, or a code on a truck door that collects road grime, should use Q or H. The tradeoff is a denser pattern, which is one more reason to print it big.</p>
<p>And the boring checks: dark code on a light background (inverted codes fail on some phones), a matte finish where glare is likely, and nothing busier than a small logo in the middle.</p>"""),

            ("Static vs. dynamic QR codes: which should you use?", f"""<p>A static code has your web address baked into the pattern. It never expires and costs nothing, but you can’t change where it points after printing. A dynamic code points to a short redirect address that a QR service controls, so you can change the destination later and see scan counts in their dashboard.</p>
<!--fig:staticdynamic-->
<p>Both are fine choices, with one warning about dynamic codes. If the service is a subscription and you stop paying, the redirect can stop working, and every sign and mailer you printed points at nothing. An expired card on file is all it takes.Before you print 5,000 postcards with a dynamic code, read the vendor’s terms on what happens when an account is canceled.</p>
<p>Our usual approach for small businesses gets most of the benefits of both: a static code that points to a redirect on your own domain, something like yourdomain.com/go/mailer-spring. Your web developer can change where that address sends people at any time, you own it forever, and you never depend on a QR vendor staying in business. If you want help with that kind of setup, it’s part of what we do on {L('/services/web-design-seo-pr/', 'websites and SEO')}.</p>"""),

            ("How do you track QR code scans in Google Analytics?", f"""<p>Scan counts tell you how many people pointed a camera at the code. They don’t tell you who filled out a form. For that you need UTM parameters, the tags added to the end of a web address that tell Google Analytics where a visit came from. {SRC['ga4utm']} explains each one, and our {L('/blog/utm-parameters-explained/', 'plain-English guide to UTM parameters')} covers naming in more depth.</p>
<p>A QR destination for a spring mailer to Kingwood might look like this:</p>
<p><code>https://yourdomain.com/spring-tuneup/?utm_source=mailer-kingwood&amp;utm_medium=qr&amp;utm_campaign=spring-2027</code></p>
<p>Keep <code>utm_medium=qr</code> on every code, so all of your printed codes can be grouped together. Change <code>utm_source</code> for each placement: mailer-kingwood, yard-sign, invoice, truck-door, table-tent. Then in Google Analytics 4, open Reports, then Acquisition, then Traffic acquisition, and switch the table to Session source / medium. Each placement shows up as its own row with sessions and, if you’ve set them up, key events like form submissions.</p>
<!--fig:trackingsteps-->
<p>Two gaps to close. Phone calls from a QR landing page won’t show up unless you track them, which is what our {L('/blog/call-tracking-which-ads-make-phone-ring/', 'call tracking guide')} is for. And form submissions only count if your GA4 key events are configured; the setup is in {L('/blog/track-form-submissions-phone-calls-ga4-google-ads/', 'how to track form submissions and calls')}.</p>
<p>One more habit: test every code on two phones (an iPhone and an Android) and confirm the UTM tags survive the trip. Redirects sometimes strip them, and you only find out when the report shows nothing.</p>"""),

            ("Do QR code scams mean customers won’t scan yours?", f"""<p>Some won’t, and you should design for that. {SRC['ftc']} warns that people have reported scammers covering legitimate QR codes on parking meters with their own, sending people to fake sites that take money or personal information. It tells consumers to check the link their phone previews for misspellings or swapped letters before opening it.</p>
<p>This isn’t abstract for Houston. In January 2022, {SRC['abc13qr']} reported fraudulent QR codes stuck on downtown on-street pay stations, after San Antonio and Austin found the same thing, and the city said it doesn’t use QR codes on its pay stations at all. {SRC['fbi']} had already warned that criminals tamper with physical codes and that people should inspect them for stickers placed over the original.</p>
<p>What that means for your codes:</p>
<!--fig:trust-->
<p>The single most useful fix is to make the preview look like you. A link that previews as your own domain reads as safe. A link that previews as a string of random characters on a shortener you’ve never heard of looks exactly like what the FTC tells people to avoid.</p>
<p>And never use a QR code to take a payment you could take another way. If a customer has to pay, send them to a page they can reach by typing your domain, or take the card in person.</p>"""),

            ("A first month of QR codes that you can actually measure", f"""<p>Don’t roll out codes everywhere at once. Pick two placements, give each its own tagged URL, and run them for four weeks. Here’s a shape that fits most service businesses in The Woodlands, Spring and Conroe:</p>
<p><b>Week 1:</b> build two landing pages (or one page with two tagged links), set up the redirect on your domain, confirm GA4 key events fire, and print a test card. <b>Week 2:</b> start the review QR on every invoice and receipt. <b>Week 3:</b> drop a mailer or put codes on job-site signs, each with its own source tag. <b>Week 4:</b> read the Traffic acquisition report, compare sessions and leads by source, and decide which placement gets more budget.</p>
<!--fig:map-->
<p>Expect small numbers. A few dozen scans from a mailer can still be a winner if three of them turn into jobs. That’s why the report has to go past scans to forms and calls. Our {L('/blog/understanding-cost-per-lead/', 'cost per lead explainer')} shows how to put a dollar figure on each placement once you have the counts.</p>
<p>If you’re spending real money on mailers, signs or truck wraps and can’t tell which ones bring in work, <a href="/contact/">get in touch</a> and tell us what you’re printing; a senior strategist will build a tracking plan around it.</p>"""),
        ],
        "faq": [
            ("Do QR codes expire?",
             "Static QR codes never expire because the web address is built into the pattern. They stop working only if the page they point to is taken down. Dynamic codes go through a vendor’s redirect, and some services deactivate them when a subscription ends or a trial runs out. If you want a code that lasts, point a static code at a redirect on your own domain, which you can update forever without reprinting anything.",
             ),
            ("Can I see how many people scanned my QR code without a paid generator?",
             "Yes. Add UTM parameters to the address the code points to, such as utm_medium=qr and a utm_source for each placement. Google Analytics 4 then shows sessions from each code in the Traffic acquisition report under Session source and medium. That counts visits, not raw scans, but visits and form submissions are the numbers that matter for a small business anyway.",
             ),
            ("Is it OK to put a QR code on my business card?",
             "It works, but keep it modest. A business card is scanned at arm’s length, so a code around three quarters of an inch to one inch wide is enough. Point it at a contact page or a digital contact card rather than your homepage, and keep your phone number and web address printed too, since plenty of people still type them in or save them by hand.",
             ),
            ("Should a QR code go to my homepage?",
             "Almost never. A homepage makes the person hunt for what the code promised. Send each code to the specific page that matches where it was printed: the offer on the mailer, the review form on the invoice, the project gallery on the yard sign. Matching the page to the placement raises conversions and makes the tracking in Google Analytics much easier to read.",
             ),
            ("How do I make customers trust my QR code with all the scams around?",
             "Make the link preview show your own domain instead of a random short link, print your web address under the code, and add a line saying where it goes, like “Scan to book on our site.” Check codes in public places for stickers placed over them. Never use a code to collect a payment, since the FTC and FBI both warn about fake payment codes.",
             ),
        ],
        "figures": {
            "placements": {
                "type": "stats",
                "title": "QR codes in numbers that actually matter",
                "stats": [["4", "Modules of blank margin a QR code needs on every side"], ["25%", "Of the code Level Q can rebuild if it’s dirty or scratched"], ["10:1", "Rough max ratio of scan distance to code width"], ["900+", "Houston pay stations the city checked for fake codes in 2022"]],
                "note": "Sources: Denso Wave (qrcode.com), ABC13. The 10:1 ratio is a print rule of thumb, not a standard.",
                "alt": "Key QR code numbers for Houston and The Woodlands small businesses: quiet zone, error correction, sizing ratio and Houston parking scam",
                "caption": "Three of these are about printing the code right. The fourth is why some customers hesitate to scan.",
            },
            "scanfunnel": {
                "type": "funnel",
                "title": "Where a mailer QR code leaks",
                "stages": [["Postcards delivered", "5,000"], ["People who scan", "60"], ["Visit stays past 10 sec", "40"], ["Form or call", "9"], ["Booked jobs", "4"]],
                "note": "Illustrative example",
                "alt": "Illustrative funnel of a direct mail QR code campaign in The Woodlands and Houston from postcards delivered to booked jobs",
                "caption": "Most of the loss happens before the scan. Once someone scans, the landing page decides the rest.",
            },
            "sizes": {
                "type": "bars",
                "title": "Minimum QR code width by placement",
                "sub": "Using the rough 10:1 distance-to-size rule",
                "items": [["Business card, 8 in away", 0.8, "0.8 in"], ["Menu or table tent, 2 ft", 2.4, "2.4 in"], ["Window decal, 5 ft", 6, "6 in"], ["Yard sign, 10 ft", 12, "12 in"], ["Rear van doors, 15 ft", 18, "18 in"], ["Truck side at 50 ft", 60, "60 in"]],
                "highlight": [3],
                "note": "Rule of thumb, not a standard. Test with real phones at the real distance before printing.",
                "alt": "Bar chart of minimum QR code sizes for business cards, menus, yard signs and trucks for Houston and The Woodlands businesses",
                "caption": "The bottom bar is why we tell people to skip QR codes on moving trucks.",
            },
            "staticdynamic": {
                "type": "compare",
                "neutral": True,
                "title": "Static vs. dynamic QR codes",
                "left": {"title": "Static code", "items": ["Free from any generator", "Never expires", "Destination fixed once printed", "No scan dashboard of its own", "Track visits with UTM tags in GA4"]},
                "right": {"title": "Dynamic code", "items": ["Usually a monthly subscription", "Can stop working if you cancel", "Change the destination anytime", "Scan counts in the vendor’s dashboard", "Still needs UTM tags to track leads"]},
                "alt": "Comparison of static and dynamic QR codes for small business marketing in Houston and The Woodlands",
                "caption": "A static code pointing at a redirect on your own domain gets you the flexibility without the subscription.",
            },
            "trackingsteps": {
                "type": "steps",
                "title": "Build a QR code you can track",
                "sub": "Takes about 30 minutes per placement",
                "steps": [["Pick the page", "One landing page that matches the placement and has a form or a call button."], ["Tag the link", "Add utm_source for the placement, utm_medium=qr and a utm_campaign name."], ["Use your own domain", "Point the code at yourdomain.com/go/name and redirect it to the tagged link."], ["Generate and size", "Error correction Q or H for outdoor use, four-module margin, dark on light."], ["Test twice", "Scan on an iPhone and an Android and confirm the visit appears in GA4 Realtime."]],
                "alt": "Five steps to create a trackable QR code with UTM parameters for Houston and The Woodlands businesses",
                "caption": "Step three is the one that saves you from reprinting when a page moves.",
            },
            "trust": {
                "type": "checklist",
                "title": "Make your QR code look safe to scan",
                "sub": "Small changes that answer the scam worry",
                "items": ["Link preview shows your own domain", "Your web address printed under the code", "A line saying where it goes, like Scan to book", "Your logo and brand colors around the code", "No payment collected through a code", "Public codes checked for stickers monthly", "HTTPS on the landing page"],
                "alt": "Checklist for making a business QR code trustworthy to customers in Houston and The Woodlands",
                "caption": "Everything here is cheap. Most of it is a design decision you make once.",
            },
            "map": {
                "type": "map",
                "title": "One code per route, one row per area",
                "sub": "Give each mail drop or sign cluster its own utm_source",
                "highlight": ["The Woodlands", "Kingwood", "Cypress", "Atascocita", "Spring", "Conroe"],
                "note": "Example areas only",
                "alt": "Map of Greater Houston areas such as The Woodlands, Kingwood and Cypress where a business might test separate QR codes on mailers",
                "caption": "Separate codes by area turn one mailer into a test of which neighborhoods answer.",
            },
        },
    },

    # ------------------------------------------------------------------ post 2: workshops
    {
        "slug": "host-a-workshop-to-get-customers",
        "title": "How to Host a Workshop or Class That Brings In Customers",
        "seo_title": "How to Host a Workshop That Brings In Customers",
        "desc": "A playbook for Houston and The Woodlands businesses: workshop topics by industry, where to host, permits to check, a six-week promotion plan and follow-up.",
        "category": "Local marketing",
        "icons": ["Google Business Profile", "Facebook", "Nextdoor"],
        "art": "b6",
        "hero": "speech",
        "hero_alt": "Illustration of a speech bubble for hosting a customer workshop or class in Houston and The Woodlands",
        "related": ["how-to-sell-more-event-tickets-houston", "speed-to-lead-response-time-follow-up-crm", "referral-program-service-business-houston"],
        "sections": [
            (None, f"""<p>Picture a Saturday morning in March in Spring. A landscaping company has set up folding chairs under the oaks in its own yard, and fourteen homeowners are listening to the owner explain which plants survived the last freeze and which ones won’t make it through a Houston August. Nobody is being sold to. By noon, five of them have asked for a quote.</p>
<p>That’s the whole idea of a customer workshop, and it works for far more businesses than people assume.</p>
<p><b>The short answer:</b> pick one problem your best customers already ask you about, teach it in 45 to 60 minutes at a time and place they can easily reach, collect names and phone numbers at sign-up, and follow up within a day with one specific offer. Promote it for about six weeks, mostly to people who already know you.</p>
<p>What follows is the playbook: which topic to teach, where to host it in Houston or The Woodlands (including the rooms that won’t let you), the permits worth checking, a promotion calendar, how to cut no-shows, and the follow-up that turns a room of attendees into booked work.</p>
<!--fig:numbers-->"""),

            ("What kind of workshop should a local business host?", f"""<p>The best topic is something people are already searching for or asking your staff about, with a natural next step that you sell. The worst is a disguised sales pitch. People can smell the second one from the parking lot, and they tell their neighbors.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Business</th><th>Workshop idea</th><th>Best season in Houston</th><th>The natural next step</th></tr></thead>
<tbody>
<tr><td>HVAC</td><td>“Cut your summer bill: thermostats, filters and what a tune-up checks”</td><td>April to May</td><td>Spring tune-up or maintenance plan</td></tr>
<tr><td>Plumbing</td><td>“Freeze-proof your house in an afternoon”</td><td>November to December</td><td>Pipe insulation or whole-home inspection</td></tr>
<tr><td>Landscaping or nursery</td><td>“Plants that survive Houston heat and the odd freeze”</td><td>February to March, October</td><td>Bed redesign or seasonal install</td></tr>
<tr><td>Roofing</td><td>“What to do after a storm, before you call insurance”</td><td>May, before hurricane season</td><td>Free inspection booking (if you offer one)</td></tr>
<tr><td>Med spa or skincare</td><td>“Sun damage and skincare for Texas summers” Q&amp;A night</td><td>Spring</td><td>Consultation booking</td></tr>
<tr><td>Fitness or Pilates studio</td><td>“Intro to reformer” or back-care class</td><td>January, late August</td><td>Intro package</td></tr>
<tr><td>Restaurant or bakery</td><td>Hands-on class: pasta, kolaches, holiday pies</td><td>November, February</td><td>Catering, gift cards, private events</td></tr>
<tr><td>Interior designer or remodeler</td><td>“Planning a kitchen remodel without surprises”</td><td>January to February</td><td>Design consultation</td></tr>
</tbody></table></div>
<p>Notice that the season column does most of the work. A freeze class in December gets full rooms in Kingwood and Tomball because people remember 2021. The same class in June gets nobody. Match the topic to what Houston weather is about to do to your customers.</p>
<p>A good test for the title: could someone forward it to their spouse with no explanation? “Plants that survive Houston heat” passes. “Landscape Design Seminar” doesn’t.</p>
<!--fig:topicpick-->"""),

            ("Where can you host a workshop in Houston or The Woodlands?", f"""<p>Your own space is almost always the best venue. People see your shop, meet your team and find out where you are, which is half the point. If you don’t have room, here are the options and the catches.</p>
<p><b>Public libraries.</b> Free rooms, central locations, and the wrong fit for most business workshops. {SRC['hcpl']} prohibits selling or soliciting products and services and charging admission or registration fees, and requires meetings to be open to the public. Requests can be made up to 12 weeks ahead. {SRC['hpl']} goes further: no private business in its spaces, no handing out business cards or promotional materials, and no collecting contacts to sell to later. That rules out the sign-up sheet, which is the thing you came for. Libraries suit genuinely free community talks with no pitch; anything with a follow-up offer belongs elsewhere.</p>
<p><b>A partner’s space.</b> This is our favorite workaround. A garden center hosts the landscaper, a brewery’s back room in Spring hosts the financial planner’s Tuesday talk, a kitchen showroom hosts the remodeler. Both businesses promote it to their own lists, and both get the names. Agree in writing who owns the sign-up list before you print anything.</p>
<p><b>Parks and pavilions.</b> In The Woodlands, park pavilions can be reserved online, and recreation center rentals have their own policies, per {SRC['twparks']}. Read the use rules before you plan a sales-oriented event; public spaces often limit commercial activity. And outdoors in Houston means checking the calendar: a covered pavilion in October is pleasant, the same pavilion at 2 p.m. in July is a liability.</p>
<p><b>Paid meeting rooms.</b> Coworking spaces, hotel meeting rooms near Market Street or the Galleria, and restaurant private dining rooms all rent by the hour or with a food minimum. They cost money but come with chairs, a screen and parking, and nobody will tell you to put the clipboard away.</p>
<!--fig:map-->"""),

            ("Permits and facility rules worth checking first", f"""<p>Most workshops in your own space need nothing special. Three things change that.</p>
<p><b>Selling food.</b> If you’re selling food at an event inside Houston city limits, the Houston Health Department issues temporary food dealer permits per event, starting at $83.22 for one day, with a $59.45 late fee, per {SRC['hhdfood']}. Each separate booth or table needs its own. Outside the city, the county health department handles it. If you’re only putting out coffee and store-bought pastries for guests, ask your local health office whether anything applies rather than assuming either way.</p>
<p><b>Alcohol.</b> Wine at a design night sounds nice and gets complicated fast. {SRC['tabc']} covers private events for licensed retailers and temporary permits for nonprofits; it doesn’t give a simple rule for an unlicensed business pouring drinks at a ticketed event. If your ticket price would include drinks, call TABC before you announce anything, or hold the event at a licensed restaurant or bar and let them handle it.</p>
<p><b>Your lease and your landlord.</b> Retail centers in The Woodlands, Sugar Land and Katy often have rules about after-hours events, parking and signage. A quick email to the property manager beats a complaint from the tenant next door. Occupancy limits for your space are set by your building and local fire officials; if you expect a crowd, ask.</p>"""),

            ("How far ahead should you promote a workshop?", f"""<p>Six weeks is about right for a free or low-cost local class. Less than three and you’re relying on luck. More than eight and people forget.</p>
<!--fig:timeline-->
<p>Where the sign-ups come from, in rough order of what tends to work for local businesses:</p>
<p><b>Your own customer list.</b> Email and text the people who already bought from you, and ask them to bring a neighbor. Texts need prior consent under federal rules, which our {L('/blog/sms-marketing-small-business-texas-rules/', 'SMS marketing rules guide')} walks through. If your list is thin, our {L('/blog/email-marketing-basics/', 'email marketing basics')} post is the place to start building it.</p>
<p><b>Google Business Profile.</b> Add an Event post: from your profile, select Posts, then Add post, and choose Event. It needs a title and start and end dates, per {SRC['gbpposts']}, which also notes that a post with a phone number in the description may be rejected if Google can’t tie the number to your business. Put the sign-up link in the button instead. Whether posts move the needle on their own is debatable, and our take is in {L('/blog/google-business-profile-posts-do-they-work/', 'do Google Business Profile posts work')}; for a dated event they’re worth the five minutes.</p>
<p><b>Facebook event plus a small boosted post.</b> A Facebook event gives people a reminder and an “interested” button. A modest paid push aimed at a few miles around the venue, at people interested in the topic, fills the gaps. Keep the radius tight: a class in The Woodlands rarely pulls people from Pearland. If you want help with the targeting, that’s our {L('/services/paid-social-advertising/', 'paid social team')}’s daily work.</p>
<p><b>Nextdoor and neighborhood groups.</b> Useful for home-related topics. Post as the business, say plainly that it’s free and what they’ll learn, and answer comments quickly.</p>
<p><b>Partners.</b> The garden center, the realtor who just closed on twenty homes in Harper’s Preserve, the HOA newsletter. Cross-promotion is free and lands with people who trust the messenger.</p>
<p><b>Sign-up page.</b> Your own website form is ideal because you own the data and can track it. Eventbrite is fine too; it charges no fees for free events, and on paid tickets it adds a 3.7% plus $1.79 service fee per ticket and 2.9% processing, usually paid by the buyer, per {SRC['eventbrite']}. Our post on {L('/blog/how-to-sell-more-event-tickets-houston/', 'selling more event tickets in Houston')} has more on ticketing if you go the paid route.</p>"""),

            ("How do you stop free workshop sign-ups from not showing up?", f"""<p>Free events have a no-show problem. People sign up on a Tuesday with good intentions and wake up on Saturday to a soccer game in Cypress. You can’t fix it completely, but you can shrink it.</p>
<!--fig:noshow-->
<p>The biggest lever is a small commitment. A $10 or $15 ticket that’s credited toward a purchase changes behavior more than any reminder. If that doesn’t fit your brand, at least ask for a phone number and send a text the day before with the address, parking instructions and what to bring.</p>
<p>Overbook by a reasonable margin. If your room holds 20 comfortably, a free class can take 30 sign-ups. Then cap it, show a waitlist, and let scarcity do some of the promotion.</p>"""),

            ("Running the class: an hour that doesn’t feel like a pitch", f"""<p>Here’s the shape we’d use for a 60-minute session:</p>
<p><b>First 5 minutes:</b> who you are, how long you’ve served The Woodlands or wherever you are, and what they’ll walk out knowing. <b>Next 35 minutes:</b> teach. Real tips they can use without you. Show photos from real jobs (with permission). <b>Next 10 minutes:</b> questions, which is where your expertise really shows. <b>Last 10 minutes:</b> one offer, said once, with a clear deadline, and a sign-up card or QR code on every seat.</p>
<p>The offer should be specific and limited: a discounted tune-up for attendees booked within 14 days, a design consult with a fee credited to the project, a class pack at the intro price. If you use a QR code for it, our {L('/blog/qr-code-marketing/', 'QR code guide')} covers how to make it trackable. Have someone other than the presenter run the sign-up table so the teacher never has to switch into sales mode.</p>
<p>Get permission before photographing attendees, and ask two or three happy ones if they’d mind writing a review afterward. Don’t offer anything in exchange for reviews; Google prohibits that.</p>"""),

            ("Follow-up: where the customers actually come from", f"""<p>The workshop creates warm leads. The follow-up turns them into customers, and most businesses wait too long. Call or text attendees who asked a question within one business day. Our {L('/blog/speed-to-lead-response-time-follow-up-crm/', 'speed-to-lead guide')} explains why the first day matters so much.</p>
<!--fig:followup-->
<p>What to track afterward, so the next one is better: sign-ups, attendees, consults or quotes requested, and booked revenue within 60 days, plus where each sign-up came from. Ask on the form, “How did you hear about this?” That one question tells you whether to spend next time on Facebook, partners or your own list.</p>
<!--fig:econ-->
<p>Get more out of the hour by recording it. Not a polished production, just a phone on a tripod. One class can turn into three or four short clips for Instagram and Facebook, a blog post answering the best questions from the room, and a “next class” sign-up page that collects names year-round. The questions people asked out loud are the same ones they type into Google at 11 p.m., so they make good page topics too.</p>
<p>Should the next one be virtual? A webinar is cheaper to run and pulls from all of Greater Houston, but attendance drops off faster and you lose the handshake and the tour of the shop. For local service businesses we’d keep the main event in person and use a recording as the backup for people who couldn’t make it.</p>
<p>Then repeat it. A workshop that runs every spring becomes something people look for, and attendees start bringing friends. Satisfied attendees are also prime candidates for a {L('/blog/referral-program-service-business-houston/', 'referral program')}.</p>
<p>If you’ve got a topic in mind and want help filling the room and turning attendees into booked jobs, <a href="/contact/">get in touch</a> and tell us what you’d teach; a senior strategist will map out the promotion and follow-up.</p>"""),
        ],
        "faq": [
            ("Should I charge for a business workshop or keep it free?",
             "Free gets more sign-ups and more no-shows. A small fee, often $10 to $25, cuts no-shows sharply, especially if it’s credited toward a purchase. Charge when the class has obvious standalone value, like a cooking or skincare class. Keep it free when the goal is to fill a pipeline for bigger jobs like remodeling or HVAC, and offset no-shows with reminders and overbooking.",
             ),
            ("Can I hold a business seminar at a Houston public library?",
             "Generally not if you plan to sell. Harris County Public Library prohibits selling, soliciting and charging fees in its meeting rooms, and Houston Public Library doesn’t allow private business, handing out business cards or collecting contacts to sell to later. Library rooms work for free, open community talks with no follow-up pitch. For workshops that lead to an offer, use your own space or a partner’s.",
             ),
            ("How many people should I expect at a local business workshop?",
             "For a first free workshop promoted mostly to an existing customer list, a room of 10 to 25 people is a solid result for most local businesses. Expect a meaningful share of sign-ups not to show, so overbook. Attendance grows when the class repeats each season, partners cross-promote, and attendees are encouraged to bring a neighbor or friend.",
             ),
            ("What day and time works best for a workshop in The Woodlands or Houston?",
             "Weekday evenings around 6:30 p.m. and Saturday mornings tend to work best for homeowners, since they avoid commutes on I-45 and 290 and most youth sports. Avoid holiday weekends, spring break week and big local events like rodeo season or IRONMAN Texas weekend. Business-to-business sessions do better at breakfast or lunch on Tuesday through Thursday.",
             ),
            ("Do I need insurance to host a workshop at my business?",
             "Check your general liability policy before you invite the public in, especially for hands-on classes involving tools, heat, food or exercise. Many policies already cover customers on site, but some limit events or off-site venues. Partner venues and rented rooms may ask for a certificate of insurance naming them. A quick call to your agent settles it.",
             ),
        ],
        "figures": {
            "numbers": {
                "type": "stats",
                "title": "Workshop numbers to plan around",
                "stats": [["6 wks", "Promotion runway for a free local class"], ["60 min", "Long enough to teach, short enough to keep"], ["24 hrs", "Window to follow up while interest is warm"], ["$0", "Eventbrite fee on a free event"]],
                "note": "Planning guidelines from our experience; Eventbrite fee from Eventbrite’s pricing page",
                "alt": "Key planning numbers for hosting a customer workshop in Houston and The Woodlands: promotion time, length, follow-up window and fees",
                "caption": "The third tile is the one most businesses miss, and it’s the one that pays for the event.",
            },
            "topicpick": {
                "type": "steps",
                "title": "Pick a workshop topic in four questions",
                "steps": [["What do customers ask us most?", "Check calls, emails and reviews for the question that keeps coming up."], ["Is Houston weather about to make it urgent?", "Freeze, heat, storms or the school calendar make a topic timely."], ["Can we teach it without selling?", "Attendees should leave able to do something on their own."], ["Is there one clear next step?", "A tune-up, a consult, an intro pack. Only one."]],
                "alt": "Four-step decision guide for picking a workshop topic for a Houston or The Woodlands local business",
                "caption": "If the answer to the third question is no, it’s a sales meeting. Rename it or rethink it.",
            },
            "map": {
                "type": "map",
                "title": "Keep the drive under 20 minutes",
                "sub": "A class pulls from nearby neighborhoods, not the whole metro",
                "highlight": ["The Woodlands", "Spring", "Shenandoah", "Conroe", "Magnolia", "Tomball"],
                "note": "Example drive area for a class in The Woodlands",
                "alt": "Map of the area around The Woodlands, Spring, Conroe and Tomball that a local workshop would realistically draw attendees from",
                "caption": "Target promotion to this radius. Ads aimed at all of Houston fill seats with people who never come.",
            },
            "timeline": {
                "type": "steps",
                "title": "Six-week promotion plan",
                "sub": "For a free or low-cost class",
                "steps": [["6 weeks out", "Lock the date, room and topic. Build the sign-up page and tag the links."], ["5 weeks out", "Email and text your customer list. Ask partners to share."], ["4 weeks out", "Business Profile Event post, Facebook event, Nextdoor post."], ["2 weeks out", "Small paid push within a few miles of the venue. Second email."], ["2 days out", "Reminder text with address, parking and what to bring."], ["Day after", "Thank-you email with the offer and deadline. Calls to warm leads."]],
                "alt": "Six-week promotion timeline for a local business workshop in Houston and The Woodlands",
                "caption": "Your own list does most of the work in weeks five and four. Paid ads only top it off.",
            },
            "noshow": {
                "type": "checklist",
                "title": "No-show reducers",
                "items": ["Small fee credited toward a purchase", "Phone number required at sign-up", "Reminder text the day before", "Calendar invite sent with the confirmation", "Parking and entrance details spelled out", "Waitlist shown once you hit capacity", "Bring-a-friend option on the form"],
                "alt": "Checklist of ways to reduce no-shows at a free workshop for Houston and The Woodlands businesses",
                "caption": "The fee does more than everything else on the list combined.",
            },
            "followup": {
                "type": "funnel",
                "title": "From sign-up to customer",
                "stages": [["Sign-ups", "30"], ["Attended", "18"], ["Asked for a quote", "7"], ["Booked within 60 days", "4"]],
                "note": "Illustrative example",
                "alt": "Illustrative funnel of workshop sign-ups, attendees, quote requests and booked customers for a Houston-area business",
                "caption": "The drop from attended to quote is where follow-up speed shows up.",
            },
            "econ": {
                "type": "bars",
                "title": "What one workshop might cost",
                "sub": "A free class in your own space",
                "items": [["Paid social push, 2 weeks", 300, "$300"], ["Printed handouts and signage", 120, "$120"], ["Coffee and snacks", 80, "$80"], ["Staff time, 2 people", 250, "$250"], ["Room rental", 0, "$0"]],
                "highlight": [0],
                "note": "Illustrative example. Your numbers will vary.",
                "alt": "Illustrative bar chart of costs to host a free customer workshop for a Houston or The Woodlands small business",
                "caption": "Under a thousand dollars all in. Compare that to what four booked jobs are worth to you.",
            },
        },
    },

    # ------------------------------------------------------------------ post 3: business name scorecard
    {
        "slug": "choosing-a-business-name-for-seo",
        "title": "Choosing a Business Name: What Helps (and Hurts) Your Marketing and SEO",
        "seo_title": "Choosing a Business Name for Marketing and SEO",
        "desc": "Score your business name ideas before you file: memorability, search, domain, trademark, Google Business Profile rules, and Texas assumed name basics.",
        "category": "Websites & branding",
        "icons": ["Google Business Profile", "Google", "Google Ads"],
        "art": "b1",
        "hero": "key",
        "hero_alt": "Illustration of a key for choosing a business name that helps marketing and SEO in Houston and The Woodlands",
        "related": ["branding-logo-design-cost-houston", "competitors-bidding-on-your-brand-name", "how-to-rebrand-without-losing-customers"],
        "sections": [
            (None, f"""<p>Should your business name have “Houston” or your main service in it, so you rank better on Google?</p>
<p><b>The short answer:</b> mostly no. A keyword in your name gives a small, shrinking edge in local search and costs you in places that matter more: it’s harder to trademark, harder to stand out with, and easy to confuse with competitors. Choose a name that’s easy to say, spell and search, has an available domain, clears a trademark search, and is the exact name you’ll use on your sign, your Texas filing and your Google Business Profile.</p>
<p>That last point catches a lot of owners. Google requires your Business Profile name to match your real-world name, and stuffing extra keywords into it can get the profile suspended. So the name you pick on day one is the name you’ll be judged by in Maps for years.</p>
<p>Below is the scorecard we’d run any name idea through, with the reasoning for each line, followed by the Texas and federal filing basics so you know what you’re protecting and what you aren’t.</p>
<!--fig:scorecard-->"""),

            ("The business name scorecard", f"""<p>Score each name idea from 0 to 2 on every row. Anything under 10 out of 14 needs a hard second look. A 0 on trademark or Google rules is disqualifying no matter how good the rest looks.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Test</th><th>How to check it</th><th>2 points if…</th></tr></thead>
<tbody>
<tr><td>Say it</td><td>Say it out loud on a phone call to someone who’s never heard it</td><td>They can spell it back without help</td></tr>
<tr><td>Remember it</td><td>Tell five people, ask them the next day</td><td>At least four remember it</td></tr>
<tr><td>Search it</td><td>Google the exact name from a Houston location</td><td>No other business owns page one for it</td></tr>
<tr><td>Domain</td><td>Check the .com and obvious misspellings</td><td>The .com is available or affordable, no hyphens</td></tr>
<tr><td>Trademark</td><td>Search USPTO and the Texas SOS records</td><td>No similar marks in your line of business</td></tr>
<tr><td>Google rules</td><td>Compare with Google’s Business Profile name guidelines</td><td>The real-world name passes as-is</td></tr>
<tr><td>Room to grow</td><td>Picture a second service or a second city</td><td>The name still fits</td></tr>
</tbody></table></div>
<p>The rows aren’t equal. In our experience, names fail most often on the phone test and the search test, because owners judge names by how they look on a logo mockup. Most customers will hear your name before they see it: from a neighbor, on the radio, on a call. If they can’t spell it, they can’t find you.</p>"""),

            ("Does putting a keyword in your business name help SEO?", f"""<p>A little, sometimes, and less every year. In the Google map pack, a business literally named “Spring Roof Repair” can get a small relevance bump for “roof repair Spring TX.” That edge is real enough that some businesses fake it, which is why Google polices it.</p>
<p>Per {SRC['gbpname']}, your Business Profile name should reflect your real-world name as it appears on your storefront, website and stationery. Google doesn’t allow adding service or product information, location information, marketing taglines, phone numbers or store codes, and it says including unnecessary information in the name can lead to suspension. Its own example: “Verizon Wireless” is acceptable, “Verizon Wireless 4G LTE” isn’t. Legal terms like LLC aren’t allowed either, unless your signage and invoices consistently show them as part of the name.</p>
<p>So the keyword only “counts” if it’s genuinely your name, on your sign, your invoices and your filing. If your sign says “Lone Pine Builders” and your profile says “Lone Pine Builders | Kitchen Remodeling The Woodlands,” you’re one competitor’s edit suggestion away from a problem. If that happens, our guide to {L('/blog/google-business-profile-suspended-reinstatement/', 'getting a suspended Business Profile reinstated')} walks through the recovery.</p>
<!--fig:keyword-->
<p>Meanwhile, the costs of a descriptive name show up everywhere else. “Houston Plumbing Services” is nearly impossible to own on page one because the words match every plumber in town. It’s weak as a trademark (more below). Customers mix it up with “Houston Plumbing Pros.” And when you run Google Ads, people searching your name see ads for everyone else, a problem our post on {L('/blog/competitors-bidding-on-your-brand-name/', 'competitors bidding on your brand name')} covers in detail. A distinctive name makes your own brand searches clean.</p>
<p>The better SEO play is the boring one: a strong Business Profile, a website with a page for each service and area, and reviews. Those move rankings far more than a word in the name, and our {L('/blog/the-woodlands-spring-conroe-address-local-seo/', 'guide to addresses and local SEO in The Woodlands, Spring and Conroe')} covers the location side.</p>"""),

            ("Memorable, sayable, searchable", f"""<p>Some practical filters we run on name ideas:</p>
<p><b>The radio test.</b> Say it once, fast, the way a radio spot or a friend would. Clever spellings (“Kwik,” “Xpert,” dropped vowels) fail here. So do names that sound like a common word but are spelled differently. Every misspelling is a lost search.</p>
<p><b>The Google test.</b> Search the exact name, in quotes and without, from a Houston address. If a national brand, a band or a popular product owns the results, you’ll spend years fighting for your own name. Also search it in Maps for Houston and The Woodlands; a business with a near-identical name two exits up I-45 will get your reviews and your phone calls.</p>
<p><b>The meaning test.</b> Check what the name means in Spanish, Vietnamese and Chinese if those communities are in your market, which in Houston they almost always are. It takes ten minutes with a native speaker and saves an embarrassing reprint.</p>
<p><b>The growth test.</b> “Woodlands Lawn Care” is a fine name until you expand to Katy or add pest control. Names tied to one town or one service box you in. You can rebrand later, and our {L('/blog/how-to-rebrand-without-losing-customers/', 'rebranding guide')} explains how, but it’s cheaper not to need to.</p>
<p>Once you have a shortlist, the look comes next: logo, colors, signage. Our {L('/blog/branding-logo-design-cost-houston/', 'branding and logo design cost guide for Houston')} lays out what that costs. A good name makes every one of those jobs easier.</p>"""),

            ("Domain names: what to buy and how to own it", f"""<p>Get the .com if you can. Customers type .com by habit, and a .net or .co sends some of your traffic to whoever owns the .com. The wholesale price of a .com rose to $10.97 a year on Nov. 1, 2026, per {SRC['verisign']}; retail registrars add their margin on top, so expect a modest annual fee for a normal domain. Premium domains that someone is already sitting on can cost hundreds or thousands.</p>
<p>If the exact .com is taken, adding a short word works better than hyphens or odd spellings: getlonepine.com or lonepinebuilders.com beats lone-pine.com. Adding your city (lonepinehouston.com) is fine in a domain as long as the business name itself stays clean.</p>
<p>Two habits that save headaches. Register the domain in an account you control, with your own email, not your web designer’s; our post on {L('/blog/get-website-domain-back-from-web-designer/', 'getting your domain back from a web designer')} exists because this goes wrong often. And grab the obvious misspelling and point it at your main site.</p>
<p>Check the social handles at the same time. Matching handles on Instagram, Facebook and TikTok aren’t required, but a close match makes you easier to tag and find.</p>"""),

            ("Trademarks: what a filing protects and what it doesn’t", f"""<p>This is where descriptive names hurt most. Trademark law protects distinctive names. A made-up or unexpected name (“Kodak,” “Apple” for computers) is strong. A name that just describes the service (“Houston Plumbing Services”) is weak and often can’t be registered without years of proof that customers associate it with you. That’s a legal question for an attorney, but the principle should shape your shortlist.</p>
<p>Search before you fall in love. The USPTO’s trademark search is free. A federal application costs $350 per class of goods or services, with surcharges of $100 per class for insufficient information and $200 per class if you write your own description instead of using the USPTO’s ID Manual, per {SRC['uspto']}. Many small businesses file in one class.</p>
<p>Texas also has state registration through the Secretary of State. Per {SRC['sostm']}, the mark must already be in use in Texas (no intent-to-use applications), a registration lasts five years, and a state registration doesn’t let you use the ® symbol, which is only for federal registrations. The same FAQ notes the state only searches Texas and USPTO marks, so you still need to look for businesses using the name without registering it.</p>
<!--fig:costs-->
<p>One point surprises almost everyone: forming an LLC or filing a DBA doesn’t give you rights to a name. The Secretary of State says so plainly; we’ll get to that next.</p>"""),

            ("Texas assumed name (DBA) basics", f"""<p>If you do business under any name other than your legal name, Texas requires an assumed name certificate. Who files where depends on how you’re organized.</p>
<p><b>LLCs, corporations and partnerships registered with the state</b> file Form 503 with the Secretary of State. The fee is $25, and the certificate lasts up to 10 years, per {SRC['sos503']}. Since a 2019 law change, these entities no longer also file with the county clerk.</p>
<p><b>Sole proprietors and general partnerships</b> file with the county clerk in each county where they keep a business office, per {SRC['sosfaq']}. In Harris County, {SRC['hcclerk']} lists the fee at $24 notarized or $25 non-notarized for the first owner and offers an assumed name search. If your office is in The Woodlands or Conroe, that’s Montgomery County; Sugar Land and Missouri City are Fort Bend County. Check your county clerk’s site for its current fee.</p>
<!--fig:map-->
<p>The critical part: the Secretary of State files an assumed name without deciding whether you have any right to use it, multiple businesses can have the same assumed name on file, and filing doesn’t stop anyone else from using it, per {SRC['sosfaq']}. The state does offer preliminary name checks by phone at (512) 463-5555, but it warns that only processing a filing gives a final answer. A DBA is a disclosure. A trademark is protection. Don’t confuse them.</p>
<!--fig:stats-->
<p>Once the name is filed, use it exactly the same way everywhere: your sign, your invoices, your website footer, your Business Profile, Yelp, Apple Maps, Nextdoor, the chamber directory. Google compares those mentions to decide whether a business is legitimate and where it belongs. “Lone Pine Builders” on the sign, “Lone Pine Builders LLC” on the website and “LonePine Construction” on Yelp looks like three businesses, or one that isn’t paying attention. Pick one spelling, one capitalization and one format for the phone number, and keep a short document of it so whoever updates a listing next year gets it right.</p>
<p>That consistency matters when you move, too. A Woodlands business that relocates to Conroe keeps its name and reviews, but every listing needs the new address on the same day. A name you’ve kept consistent makes that a one-afternoon job instead of a month of cleanup.</p>
<!--fig:order-->"""),

            ("If you already have a name you’re unsure about", f"""<p>Run it through the scorecard anyway. Plenty of businesses in Houston and The Woodlands do well with imperfect names because they have great reviews and a strong Business Profile. A name scoring 9 isn’t a reason to rebrand by itself.</p>
<p>It becomes one when you hit a trademark conflict, when customers keep confusing you with a competitor, or when the name no longer fits what you sell. If that’s you, the {L('/blog/what-is-a-brand-really/', 'what is a brand, really')} post is a good gut check before you spend money, and our {L('/services/creative-branding/', 'creative and branding team')} handles naming and rebrands end to end.</p>
<!--fig:verdicts-->
<p>If you’re torn between a few name ideas, or wondering whether your current one is holding back your search results, <a href="/contact/">get in touch</a> and send us the shortlist; a senior strategist will score it with you and build the launch plan around the winner.</p>"""),
        ],
        "faq": [
            ("Can I add keywords to my Google Business Profile name if competitors do?",
             "No. Google’s guidelines say your Business Profile name must match your real-world name and can’t include service, location or marketing information. Competitors who stuff keywords risk suspension, and you can suggest an edit or report them through Google Maps. Adding keywords yourself might help briefly but puts your profile, reviews and calls at risk. Compete with categories, reviews, photos and service pages instead.",
             ),
            ("Does an LLC name protect my business name in Texas?",
             "Not in the way most people think. Forming an LLC with the Texas Secretary of State requires your entity name to be distinguishable from others on the state’s records, but the state says entity and assumed name filings don’t give you rights to use the name in commerce. Trademark protection comes from using the name and, more strongly, from registering it with the USPTO.",
             ),
            ("How much does it cost to trademark a business name?",
             "The USPTO charges $350 per class of goods or services for a federal application, plus possible surcharges of $100 per class for missing information and $200 per class for a custom description instead of the ID Manual. Most small businesses file in one or two classes. Attorney fees for a search and filing are extra and vary, so get a quote first.",
             ),
            ("Do I need a DBA if my business name is different from my LLC name in Texas?",
             "Yes. If your LLC does business under any name other than its exact legal name, Texas requires an assumed name certificate filed with the Secretary of State on Form 503. The fee is $25 and the certificate lasts up to 10 years. Sole proprietors file with the county clerk instead, in each county where they keep a business office.",
             ),
            ("Should my business name include my city, like Houston or The Woodlands?",
             "Usually not. A city in the name ties you to one area, makes the name less distinctive for trademark purposes, and doesn’t add much ranking power since Google already knows your address. It can make sense for a business that will always serve one community. Putting the city in your domain or your website’s service pages gets most of the benefit without the drawbacks.",
             ),
        ],
        "figures": {
            "scorecard": {
                "type": "checklist",
                "title": "Seven checks before you commit to a name",
                "sub": "Score each 0 to 2; aim for 10 or more out of 14",
                "items": ["Spellable after hearing it once on the phone", "Remembered by four of five people a day later", "Page one of Google isn’t owned by someone else", ".com available or affordable, no hyphens", "No similar trademark in your line of work", "Passes Google’s Business Profile name rules as-is", "Still fits a new service or a new city"],
                "alt": "Checklist scorecard for choosing a business name that helps marketing and SEO for Houston and The Woodlands businesses",
                "caption": "Trademark and Google rules are pass/fail. The rest are judgment calls you can weigh.",
            },
            "keyword": {
                "type": "compare",
                "title": "Keyword name vs. distinctive name",
                "neutral": True,
                "left": {"title": "Houston Plumbing Services", "items": ["Small map-pack relevance boost", "Matches every competitor’s wording", "Weak, often unregistrable trademark", "Easy to confuse with similar names", "Boxed in if you expand"]},
                "right": {"title": "A distinctive name", "items": ["Own page one for your name", "Brand searches lead only to you", "Stronger trademark position", "Easier to remember and refer", "Fits new services and areas"]},
                "alt": "Comparison of a keyword-based business name versus a distinctive business name for SEO in Houston and The Woodlands",
                "caption": "The keyword name wins one row. The distinctive name wins the rest, for years.",
            },
            "costs": {
                "type": "bars",
                "title": "What locking down a name costs",
                "sub": "Government and wholesale fees, before any attorney or registrar markup",
                "items": [[".com domain, wholesale per year", 10.97, "$10.97"], ["Texas DBA, Form 503", 25, "$25"], ["Harris County DBA, sole proprietor", 25, "$24-$25"], ["USPTO application, one class", 350, "$350"], ["USPTO with free-form ID", 550, "$550"]],
                "highlight": [3],
                "note": "Sources: Webhosting.today, Texas SOS, Harris County Clerk, USPTO. Registrars and attorneys charge more.",
                "alt": "Bar chart of fees to register a domain, Texas assumed name and federal trademark for a Houston or The Woodlands business name",
                "caption": "The trademark is the big line, and the only one that protects the name.",
            },
            "map": {
                "type": "map",
                "title": "Sole proprietors file by county",
                "sub": "The clerk in each county where you keep a business office",
                "highlight": ["Houston", "The Woodlands", "Conroe", "Sugar Land", "Missouri City", "Katy"],
                "note": "Harris: Houston. Montgomery: The Woodlands, Conroe. Fort Bend: Sugar Land, Missouri City. Katy spans three counties.",
                "alt": "Map of Greater Houston showing where sole proprietors in Houston, The Woodlands and Sugar Land file assumed name certificates by county",
                "caption": "LLCs and corporations skip this and file once with the Secretary of State.",
            },
            "order": {
                "type": "steps",
                "title": "The order we’d do it in",
                "steps": [["Shortlist and score", "Run three to five names through the scorecard."], ["Search", "Google, Maps, USPTO and the Texas SOS for each survivor."], ["Buy the domain", "In an account you control. Grab the misspelling too."], ["Form the entity", "LLC or corporation with the Texas SOS, if you need one."], ["File the DBA", "Form 503 with the state, or the county clerk for sole proprietors."], ["Trademark", "USPTO application once the name is in use or ready to launch."]],
                "alt": "Six steps to choose, check, register and protect a business name in Houston and The Woodlands, Texas",
                "caption": "Buy the domain before you announce the name anywhere. Squatters watch filings.",
            },
            "stats": {
                "type": "stats",
                "title": "Name rules in four numbers",
                "stats": [["$25", "Texas SOS assumed name filing fee"], ["10 yrs", "How long a Texas assumed name certificate lasts"], ["5 yrs", "Term of a Texas state trademark registration"], ["$350", "USPTO base fee per class"]],
                "note": "Sources: Texas Secretary of State, USPTO",
                "alt": "Key fees and terms for Texas assumed names and trademarks for Houston and The Woodlands business owners",
                "caption": "Put the renewal dates on a calendar the day you file.",
            },
            "verdicts": {
                "type": "columns",
                "title": "Example scorecard results",
                "sub": "Three hypothetical names for a remodeler, out of 14",
                "labels": ["Woodlands Remodel Pros", "Kwik Kitchenz", "Lone Pine Builders"],
                "values": [57, 43, 93],
                "highlight": [2],
                "y_label": "Score %",
                "note": "Illustrative example: 8/14, 6/14 and 13/14",
                "alt": "Illustrative column chart comparing scorecard results for three hypothetical remodeling company names in The Woodlands and Houston",
                "caption": "The clever spelling scores worst. It fails the phone test and the search test at once.",
            },
        },
    },
]
