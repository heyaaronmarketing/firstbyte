"""Batch 26 (module z_f): hiring a marketing coordinator (job description, Houston pay, interview questions, first 30
days, agency comparison); website vs social media for a new business; getting more calls from a Google Business Profile.

Research, coordinator post: O*NET OnLine local wages for Market Research Analysts and Marketing Specialists (13-1161,
BLS 2025 wage data; Houston-Pasadena-The Woodlands median $67,370, 10th pct $26,950, 90th pct $125,760; Texas median
$72,520; U.S. median $78,760) and Marketing Managers (11-2021; Houston median $153,030); BLS Southwest regional release
of Aug. 13, 2026 (May 2025 data; Houston-area mean hourly wage $32.51 vs $33.54 nationally); BLS Employer Costs for
Employee Compensation, September 2026 (released Dec. 16, 2026: private industry benefits 30.0% of compensation, $14.22
of $47.39 per hour); Texas Attorney General new-hire reporting (within 20 calendar days). BLS has no separate
"marketing coordinator" code, so 13-1161 is used and labeled as the closest category. Agency and tool costs are
labeled as our experience or illustrative.

Research, website-vs-social post: Pew Research Center social media fact sheet (survey Jan. 30-June 18, 2026: YouTube
84%, Facebook 70%, Instagram 51%, TikTok 37%, LinkedIn 31%, Nextdoor 18%); BrightLocal 2026 Local Consumer Review
Survey (54% visit the business's website after reading positive reviews; 97% read reviews; ChatGPT and other AI tools
45% as a review source); Webhosting.today on Verisign's .com wholesale price ($10.97 from Nov. 1, 2026); Google
Business Profile guidelines (free profile, website must be one the business controls).

Research, GBP calls post: Google Business Profile help pages on performance metrics (calls = clicks on the call button;
views counted once per person per day; searches update monthly with up to 5 days' delay), guidelines for representing
your business (fewest categories, local number, no redirecting URLs, special hours), contact info (up to 2 additional
numbers; Edit profile > Contact), local business links (Booking / Food ordering; preferred link) and links policies
(verified profile, no social or shortener URLs, must load without login), chat options (WhatsApp, text, Messenger; select
regions), changes to chat and call history (removed July 31, 2024), local ranking (relevance, distance, prominence);
Search Engine Roundtable on the U.S. launch of text and WhatsApp chat (Jan. 2025); BrightLocal 2026 Local Consumer
Review Survey (74% want reviews from the last three months; 68% only use 4+ stars; 89% expect owner responses).
"""

A = lambda url, name: f'<a href="{url}" target="_blank" rel="noopener">{name}</a>'  # noqa: E731

SRC = {
    # coordinator post
    "onet_spec": A("https://www.onetonline.org/link/localwages/13-1161.00?zip=77380", "BLS 2025 wage data via O*NET OnLine"),
    "onet_mgr": A("https://www.onetonline.org/link/localwages/11-2021.00?zip=77380", "the same BLS data for marketing managers"),
    "bls_hou": A("https://www.bls.gov/regions/southwest/news-release/2026/occupationalemploymentandwages_houston_20260813.htm", "the BLS Houston wage release"),
    "ecec": A("https://www.bls.gov/news.release/ecec.nr0.htm", "the BLS Employer Costs for Employee Compensation release"),
    "newhire": A("https://texasattorneygeneral.gov/child-support/employers/new-hire-reporting", "the Texas Attorney General"),
    # website vs social post
    "pew": A("https://www.pewresearch.org/internet/fact-sheet/social-media/", "Pew Research Center"),
    "bl": A("https://www.brightlocal.com/research/local-consumer-review-survey/", "BrightLocal’s 2026 Local Consumer Review Survey"),
    "verisign": A("https://webhosting.today/2026/05/21/verisign-starts-a-four-year-com-price-cycle-the-first-7-hits-in-november/", "Webhosting.today"),
    "sqs": A("https://www.squarespace.com/pricing", "Squarespace’s pricing page"),
    "gbpguide": A("https://support.google.com/business/answer/3038177?hl=en", "Google’s Business Profile guidelines"),
    # gbp calls post
    "perf": A("https://support.google.com/business/answer/9918094?hl=en", "Google’s performance help page"),
    "contact": A("https://support.google.com/business/answer/16750496?hl=en", "Google’s contact info help page"),
    "links": A("https://support.google.com/business/answer/6218037?hl=en", "Google’s local business links page"),
    "linkpol": A("https://support.google.com/business/answer/13769188?hl=en", "Google’s business links policies"),
    "chat": A("https://support.google.com/business/answer/15013580", "Google’s chat help page"),
    "chathist": A("https://support.google.com/business/answer/14919056?hl=en", "Google"),
    "rank": A("https://support.google.com/business/answer/7091?hl=en", "Google’s local ranking page"),
    "ser": A("https://seroundtable.com/google-business-profiles-chat-whatsapp-us-38784.html", "Search Engine Roundtable"),
}

L = lambda href, text: f'<a href="{href}">{text}</a>'  # noqa: E731

POSTS = [
    # ------------------------------------------------------------------ post 1: marketing coordinator
    {
        "slug": "hiring-a-marketing-coordinator",
        "title": "Hiring a Marketing Coordinator: Job Description, Pay and When an Agency Makes More Sense",
        "seo_title": "Hiring a Marketing Coordinator: Job Description & Pay",
        "desc": "A ready-to-use marketing coordinator job description, 2025 Houston pay data, interview questions, a first-30-days plan, and when an agency is the better buy.",
        "category": "Strategy",
        "icons": ["LinkedIn", "Google Analytics", "Meta"],
        "art": "b3",
        "hero": "key",
        "hero_alt": "Illustration of a key for hiring a marketing coordinator in Houston and The Woodlands",
        "related": ["fractional-cmo-vs-agency-vs-in-house-houston", "diy-vs-hiring-an-agency", "how-to-write-a-marketing-brief"],
        "sections": [
            (None, f"""<p>$67,370. That’s the 2025 median pay for marketing specialists in the Houston-Pasadena-The Woodlands metro, the federal category most “marketing coordinator” jobs fall into, per {SRC['onet_spec']}. Add benefits and payroll costs and a mid-market coordinator costs a Houston business somewhere near $96,000 a year.</p>
<p><b>The short answer:</b> hire a marketing coordinator when you already know what your marketing should be and need someone to run it every day. Budget roughly $55,000 to $75,000 in salary in Houston or The Woodlands. If you don’t know yet what to run, or you need ads and SEO expertise, an agency or fractional lead usually comes first.</p>
<!--fig:pay-->
<p>Below is a job description you can paste into LinkedIn or Indeed tonight, the pay data behind it, the interview questions we’d ask, a first-30-days plan, and an honest look at when the money is better spent elsewhere. If you’re still deciding between a senior hire, a fractional CMO and an agency, our {L('/blog/fractional-cmo-vs-agency-vs-in-house-houston/', 'fractional CMO vs agency vs in-house guide')} covers that bigger decision. This page is about the coordinator seat specifically.</p>"""),

            ("What does a marketing coordinator actually do?", f"""<p>A coordinator keeps the marketing machine running. They schedule and publish social posts, update the website, send the monthly email, chase the photographer, book the booth at the chamber expo, answer the reviews, keep the brand files tidy and make sure the agency gets what it asked for on Tuesday instead of next Friday.</p>
<p>What they usually aren’t, at least at the salary most small businesses offer: a strategist, a Google Ads specialist, a designer or an SEO. Some candidates can do a bit of each. Very few can do all of them well, and the ones who can are interviewing for marketing manager jobs at energy and healthcare companies along the Grand Parkway and in the Energy Corridor, at twice the pay.</p>
<p>That gap is where most coordinator hires go wrong. The owner writes a job description that needs a manager, pays for a coordinator, and six months later wonders why the Google Ads account still loses money. The coordinator did what coordinators do. The job just asked for something else.</p>
<!--fig:roles-->"""),

            ("A marketing coordinator job description you can copy", f"""<p>Edit the bracketed parts and delete anything that isn’t true for your business. Honest job posts get better applicants, and Texas candidates read “fast-paced environment” the same way you do.</p>
<div class="bp-tbl"><table>
<thead><tr><th>Section</th><th>Copy</th></tr></thead>
<tbody>
<tr><td>Title</td><td>Marketing Coordinator ([full-time], [on-site in The Woodlands / hybrid])</td></tr>
<tr><td>About us</td><td>[Business name] is a [what you do] serving [The Woodlands, Spring, Conroe and north Houston] since [year]. We have [number] employees and [number] locations. Most of our customers find us through [Google, referrals, Instagram].</td></tr>
<tr><td>The role</td><td>You’ll own the day-to-day of our marketing: social media, email, website updates, reviews and local events. You’ll work with [our agency / our owner] on campaigns and report what’s working every month.</td></tr>
<tr><td>What you’ll do</td><td>Plan and publish [3-4] social posts a week on [Instagram and Facebook]. Send a monthly email to our customer list. Update website pages, hours and promotions. Request and respond to Google reviews. Coordinate photo and video shoots. Keep our Google Business Profile current. Pull a one-page monthly report on leads, calls and reviews.</td></tr>
<tr><td>Must have</td><td>1-3 years in marketing, communications or a related job. Clear writing (we’ll ask for samples). Comfort with Canva, Meta Business Suite and a website editor like WordPress or Squarespace. Organized enough to run a content calendar without reminders.</td></tr>
<tr><td>Nice to have</td><td>Spanish. Short-form video editing. Basic Google Analytics 4. Experience in [your industry].</td></tr>
<tr><td>Pay and benefits</td><td>$[your range] a year, [health insurance, PTO days, 401(k)]. Monday-Friday, [hours].</td></tr>
<tr><td>How to apply</td><td>Send a resume and one thing you wrote or made that you’re proud of. Tell us in two sentences what you’d change about our Instagram.</td></tr>
</tbody></table></div>
<p>That last line does a lot of filtering. People who actually looked at your account will say something specific. People mass-applying won’t.</p>
<p>Two things we’d leave out. Don’t list Google Ads management, SEO strategy and graphic design as requirements unless you’re paying for them. And don’t write “wear many hats.” Name the hats.</p>"""),

            ("How much does a marketing coordinator make in Houston?", f"""<p>BLS doesn’t track “marketing coordinator” as its own job. The closest federal category is market research analysts and marketing specialists, and in the Houston-Pasadena-The Woodlands metro that group’s 2025 median was $67,370, with the bottom 10 percent at $26,950 and the top 10 percent at $125,760, per {SRC['onet_spec']}. The Texas median was $72,520 and the U.S. median $78,760.</p>
<p>That’s a wide category. It includes analysts with graduate degrees, which pulls the top end up, and part-time and entry-level roles, which pull the bottom down. For a true coordinator with one to three years of experience, most of the Houston offers we see land in the $50,000 to $70,000 range. Treat that range as our read of the market, not a statistic. For context, the same data puts Houston marketing managers at a $153,030 median, per {SRC['onet_mgr']}, which is why “coordinator pay, manager duties” rarely works.</p>
<p>Houston overall runs a bit under the national average: the area’s mean hourly wage across all jobs was $32.51 in May 2025, against $33.54 nationally, per {SRC['bls_hou']}.</p>
<!--fig:truecost-->
<p>Salary isn’t the cost. In September 2026, benefits made up 30.0 percent of what private employers spent on compensation, $14.22 of every $47.39 an hour, per {SRC['ecec']}. Flip that around and wages are 70 percent of the total, so a $60,000 salary implies roughly $86,000 in total cost at the national average. A small business with a lean benefits package will come in under that. Then add a laptop, software seats (Canva, a scheduling tool, an email platform) and the time you spend managing them.</p>
<p>One Texas detail people forget: you have to report a new hire within 20 calendar days of the day they start work, per {SRC['newhire']}. Your payroll provider usually handles it, but check.</p>"""),

            ("The interview: questions that separate doers from describers", f"""<p>Most marketing interviews reward people who talk well about marketing. You want someone who ships. These questions are built to tell the difference.</p>
<ol>
<li><b>“Walk me through the last campaign you ran, start to finish. What did you personally do?”</b> Listen for “I.” Candidates who only say “we” may have been in the room, not at the keyboard.</li>
<li><b>“How did you know it worked?”</b> Good answers name a number: calls, form fills, sales, sign-ups. Weak answers stop at likes and reach.</li>
<li><b>“Here’s our Google Business Profile. What would you change first?”</b> Pull it up on your phone. A prepared candidate has already looked.</li>
<li><b>“A customer leaves a one-star review on a Friday night claiming we overcharged them. What do you do?”</b> You want: tell the owner, check the job record, reply calmly within a day, never argue in public. Our guide on {L('/blog/how-to-respond-to-negative-reviews/', 'responding to negative reviews')} is a decent answer key.</li>
<li><b>“Our agency asks for photos and approvals by Wednesday. It’s Tuesday and you have nothing. What happens next?”</b> This is the coordinator job in one question.</li>
<li><b>“What tools have you used every day, not once?”</b> Separates real Meta Business Suite and WordPress users from résumé keywords.</li>
<li><b>“What would you want to learn in your first year?”</b> Ambition is fine. A plan to become your Google Ads expert in month two is a flag for unrealistic expectations on both sides.</li>
</ol>
<p>Then give a paid test. Two or three hours, paid at the hourly rate you’re offering: write a week of social posts and one email for a real promotion. It’s fair to the candidate and tells you more than the whole interview.</p>"""),

            ("The first 30 days: what a new coordinator should do", f"""<p>A new coordinator without a plan will default to posting on Instagram, because it’s visible and feels like work. Give them a plan that starts with access and measurement instead.</p>
<!--fig:first30-->
<p>Week one is mostly logins. Make sure the business, not the coordinator, owns every account: add them as a user in Meta Business Suite (Settings, then People), as a manager on the Google Business Profile, and with their own login on the website. Never hand over your personal password. Our post on {L('/blog/who-owns-google-ads-account-switch-agencies/', 'who owns your Google Ads account')} explains why ownership matters when people leave.</p>
<p>By week two they should know where leads come from. If calls and forms aren’t being tracked yet, that’s their first project, and our guide to {L('/blog/track-form-submissions-phone-calls-ga4-google-ads/', 'tracking form submissions and phone calls')} is the walkthrough. Week three is a written monthly plan (our {L('/blog/how-to-write-a-marketing-brief/', 'marketing brief template')} works for this). Week four is the first one-page report to you.</p>
<p>What you should hold back in month one: brand changes, a new website, and any ad spend they’d manage alone. Let them learn the business first.</p>"""),

            ("How do you know your marketing coordinator is working out?", f"""<p>Give it 90 days and judge on things you agreed in writing during the first month. Vague goals like “grow our social” turn every review into a conversation about feelings.</p>
<div class="bp-tbl"><table>
<thead><tr><th>What to check at 90 days</th><th>Good sign</th><th>Worry sign</th></tr></thead>
<tbody>
<tr><td>Consistency</td><td>Posts, emails and updates went out on schedule without you chasing</td><td>You still remind them about the monthly email</td></tr>
<tr><td>Reviews</td><td>Steady new Google reviews, every one answered within a few days</td><td>Same review count as day one</td></tr>
<tr><td>Reporting</td><td>A one-page report that ties activity to calls, forms or bookings</td><td>Screenshots of follower counts</td></tr>
<tr><td>Vendor handoffs</td><td>Your agency, printer and photographer get what they need on time</td><td>Deadlines slip and you hear about it from the vendor</td></tr>
<tr><td>Judgment</td><td>They flag problems early, like a broken form or a wrong holiday hour</td><td>Problems surface when a customer complains</td></tr>
</tbody></table></div>
<p>Notice what isn’t in that table: revenue growth. A coordinator affects revenue, but in most small businesses they don’t control the offer, the pricing, the sales follow-up or the ad budget. Holding them to a sales number they can’t move is how good coordinators leave in under a year. Hold the plan to the revenue number and the coordinator to the plan.</p>
<p>If you want a fuller set of numbers to watch once the basics are steady, our post on {L('/blog/measure-marketing-success-metrics/', 'measuring marketing success')} lists the ones we use for Houston service businesses, and {L('/blog/set-a-marketing-budget-small-business/', 'how to set a marketing budget')} helps decide how much of next year goes to people versus ad spend.</p>
<p>A fair warning about the 90-day mark. Most of the time, the problem at day 90 isn’t the person. It’s that nobody wrote down what the job was. If you skipped the first-30-days plan, write it now and reset the clock.</p>"""),

            ("When does an agency make more sense than a coordinator?",f"""<p>A coordinator is cheaper than an agency for execution. An agency is cheaper than a coordinator for expertise. Which one you need depends on what’s actually broken.</p>
<!--fig:compare-->
<p>Picture a Spring HVAC company spending $6,000 a month on Google Ads with no idea which calls come from it. A coordinator won’t fix that; it’s a specialist problem. Now picture a Woodlands dental practice with ads that work and an agency doing them, but nobody posting, answering reviews or sending the recall email. That’s a coordinator problem, and an agency would charge more to do it worse, because they aren’t in the building.</p>
<!--fig:costs-->
<p>Plenty of Houston businesses end up with both: a coordinator who handles the daily work and an agency that runs paid media, SEO and creative. That only works if someone owns the plan. Our {L('/blog/diy-vs-hiring-an-agency/', 'DIY vs agency guide')} has the split most small businesses land on, and {L('/blog/what-does-a-marketing-agency-do/', 'what a marketing agency does')} lays out what you’d actually be buying.</p>
<!--fig:map-->
<p>One Houston-specific note on hiring: commute matters more than candidates admit. A coordinator who lives in Katy won’t last at an office in Conroe once they’ve sat on the Grand Parkway at 5:30 for a few months. Post the job with the real address and say whether there’s a hybrid option.</p>
<p>If you’re weighing a coordinator against outside help and want someone to look at what your marketing actually needs, <a href="/contact/">get in touch</a>. Tell us about the business and your goals, and a senior strategist will lay out which pieces belong in-house and which don’t, including our {L('/services/search-marketing/', 'search marketing')} work if that’s the gap.</p>"""),
        ],
        "faq": [
            ("Is a marketing coordinator an entry-level job?",
             "Usually it is the step just after entry level. Most coordinator postings ask for one to three years of experience in marketing, communications or a related role. A recent graduate with strong internships can do the job, but expect to spend more time training them. If you want someone who can run your marketing with little supervision, you are describing a specialist or manager role and should budget for that."),
            ("Should a marketing coordinator be full-time or part-time for a small business?",
             "If your marketing needs fewer than about 20 hours of hands-on work a week, a part-time coordinator or a contractor is often a better fit than a full-time hire. Count the recurring tasks: posts, emails, website updates, review replies and event work. Full-time makes sense once those tasks fill most of a week, or when you have several locations across the Houston area."),
            ("Can a marketing coordinator run our Google Ads?",
             "They can monitor a well-built account, pause things that obviously fail and report the numbers. Building and optimizing a profitable account takes specialized skill that most coordinators have not had a chance to develop. A common setup is a specialist or agency managing the account while the coordinator handles landing page updates, call notes and the monthly report on which leads turned into customers."),
            ("What software does a marketing coordinator need?",
             "Most small business coordinators need a design tool such as Canva, Meta Business Suite for Facebook and Instagram, a website editor, an email platform, access to the Google Business Profile and Google Analytics 4. Add a shared calendar or project board so work does not live in their head. Make sure the business owns every account and the coordinator is added as a user, never given a personal password."),
            ("How long does it take to hire a marketing coordinator in Houston?",
             "Plan on roughly four to eight weeks from posting to first day. That covers a week or two of applications, a round of phone screens, an in-person interview, a short paid test and a notice period of about two weeks. Posting the real pay range and office location tends to speed it up, because people who would not accept the role screen themselves out early."),
        ],
        "figures": {
            "pay": {
                "type": "stats",
                "title": "What marketing specialists earn around Houston",
                "stats": [["$67,370", "Houston metro median, 2025"], ["$72,520", "Texas median"], ["$78,760", "U.S. median"], ["$126K", "Houston top 10% earn this or more"]],
                "note": "Source: BLS 2025 wage data via O*NET (Market Research Analysts and Marketing Specialists, 13-1161)",
                "alt": "Marketing coordinator and specialist pay in Houston and The Woodlands compared with Texas and U.S. medians",
                "caption": "Houston pays a little under the state median for this category. Coordinators usually sit below the metro median.",
            },
            "roles": {
                "type": "checklist",
                "title": "A coordinator’s job, realistically",
                "sub": "What fits the role at coordinator pay",
                "items": ["Scheduling and publishing social posts", "Monthly customer email", "Website text, hours and promo updates", "Review requests and replies", "Google Business Profile upkeep", "Photo and video shoot logistics", "Event and sponsorship coordination", "One-page monthly report"],
                "alt": "Checklist of typical marketing coordinator duties for a small business in Houston and The Woodlands",
                "caption": "Strategy, paid ads and SEO aren’t on this list on purpose. They’re different jobs.",
            },
            "truecost": {
                "type": "bars",
                "title": "Salary vs. what a coordinator really costs",
                "sub": "Total cost if benefits match the national private-industry share (30%)",
                "items": [["$50,000 salary", 71, "~$71K"], ["$60,000 salary", 86, "~$86K"], ["$67,370 (Houston median)", 96, "~$96K"], ["$75,000 salary", 107, "~$107K"]],
                "highlight": [2],
                "note": "Salary divided by 0.70, per the BLS ECEC September 2026 release. Small businesses with lighter benefits will come in lower.",
                "alt": "Bar chart of total employer cost for a marketing coordinator at different salaries in Houston and The Woodlands",
                "caption": "Budget from the right-hand number, then add software and a laptop.",
            },
            "first30": {
                "type": "steps",
                "title": "A new coordinator’s first 30 days",
                "sub": "Access and measurement before content",
                "steps": [["Days 1-5", "Logins under business ownership: Meta, Google Business Profile, website, email platform."], ["Days 6-10", "Find out where leads come from. Set up call and form tracking if missing."], ["Days 11-15", "Audit the Google profile, reviews and website for outdated info and fix it."], ["Days 16-22", "Write a one-month plan: posts, email, review asks, one promotion."], ["Days 23-30", "Ship the plan and deliver the first one-page report."]],
                "alt": "Five-step first 30 days plan for a new marketing coordinator at a Houston or The Woodlands business",
                "caption": "Instagram can wait a week. Ownership of the accounts can’t.",
            },
            "compare": {
                "type": "compare",
                "neutral": True,
                "title": "Coordinator or agency?",
                "left": {"title": "Hire a coordinator if", "items": ["You know what marketing works", "The work is daily and local", "You need someone on site", "Ads and SEO are handled", "You can manage them weekly"]},
                "right": {"title": "Hire an agency if", "items": ["You don’t know what works yet", "Ads or SEO are losing money", "You need several specialists", "Nobody can manage a hire", "You want results to judge by"]},
                "alt": "Comparison of hiring a marketing coordinator versus an agency for Houston and The Woodlands small businesses",
                "caption": "Both columns are good answers. They solve different problems.",
            },
            "costs": {
                "type": "bars",
                "title": "Rough yearly cost of each option",
                "sub": "Typical small-business setups in Greater Houston",
                "items": [["Part-time coordinator (20 hrs)", 40, "$35K-$45K"], ["Full-time coordinator, all-in", 86, "$75K-$95K"], ["Agency retainer, one channel", 50, "$30K-$70K"], ["Coordinator plus agency", 140, "$110K-$170K"]],
                "highlight": [1],
                "note": "Illustrative example based on our experience; excludes ad spend",
                "alt": "Bar chart comparing yearly cost of a marketing coordinator, an agency retainer and both for Houston and The Woodlands businesses",
                "caption": "Ad spend sits on top of every one of these, and it’s usually the bigger number.",
            },
            "map": {
                "type": "map",
                "title": "Where your candidates will commute from",
                "sub": "North Houston hiring pools along I-45, 249 and the Grand Parkway",
                "highlight": ["The Woodlands", "Spring", "Conroe", "Tomball", "Kingwood", "Cypress", "Shenandoah"],
                "alt": "Map of north Houston and The Woodlands showing where marketing coordinator candidates commute from",
                "caption": "Post the real office address. A 50-minute commute is the quiet reason coordinators quit in month seven.",
            },
        },
    },
    # ------------------------------------------------------------------ post 2: website vs social first
    {
        "slug": "website-vs-social-media-which-first",
        "title": "Website or Social Media: Which Should a New Business Build First?",
        "seo_title": "Website or Social Media First? A New Business Guide",
        "desc": "Should a new business build a website or social media first? Our verdict, a side-by-side by business type, and the minimum version of each with real costs.",
        "category": "Websites",
        "icons": ["Google Business Profile", "Instagram", "Google"],
        "art": "b2",
        "hero": "browser",
        "hero_alt": "Illustration of a browser window for choosing a website or social media first for a new Houston business",
        "related": ["how-to-start-a-business-website", "social-media-marketing-for-small-business", "grand-opening-marketing-plan-30-days"],
        "sections": [
            (None, f"""<p><b>Our verdict:</b> for most new businesses in Houston and The Woodlands, build a small website and a Google Business Profile first, then add one social account you’ll actually keep up. The website is the only one you own outright, and it’s where Google, AI tools and customers who read your reviews go to check you out. Social media comes second for almost everyone, and first for a short list of businesses.</p>
<p>That’s the answer. The rest of this page explains the exceptions, shows the call side by side for a dozen kinds of business, and lays out the smallest version of each that does the job, with what it costs.</p>
<!--fig:verdict-->"""),

            ("Why the website usually comes first", f"""<p>Three reasons, in order of how much they matter to a new business.</p>
<p><b>You own it.</b> A website on your own domain is yours. A Facebook page or Instagram account lives on a platform that can change its rules, cut your reach or lock the account, and there isn’t much you can do about it. Plenty of Houston owners have learned this the week their only storefront went dark. Own the domain in your business’s name from day one; our post on {L('/blog/get-website-domain-back-from-web-designer/', 'getting a domain back from a web designer')} exists because so many people don’t.</p>
<p><b>People check.</b> When someone in Spring or Cypress finds you on Google or hears your name from a neighbor, they look for proof you’re real. In {SRC['bl']}, 54 percent of consumers said they visit a business’s website after reading positive reviews. More people went to the website than called or booked. A business with reviews but no site sends that interest somewhere else.</p>
<p><b>Google and AI tools read websites.</b> Your Google Business Profile can link to a website, and search engines and AI answer tools pull service details, prices and service areas from pages they can crawl. The same BrightLocal survey found 45 percent of consumers now use ChatGPT or other AI tools to read about local businesses. A social account with captions and hashtags gives those tools very little to work with.</p>
<p>None of that means the website has to be big. It means it has to exist, load fast and answer the basic questions.</p>"""),

            ("When should a new business start with social media instead?", f"""<p>Some businesses sell with a camera. If the purchase decision is mostly visual or the product moves around, social can carry the first few months on its own.</p>
<ul>
<li><b>Food trucks and pop-ups.</b> Customers need to know where you are today. Instagram stories and Facebook posts do that better than a website. Our {L('/blog/food-truck-marketing-houston/', 'Houston food truck guide')} covers the rest.</li>
<li><b>Visual services sold on taste:</b> lash artists, tattoo studios, nail techs, photographers, cake decorators. Your portfolio is the pitch, and people browse portfolios on Instagram and TikTok.</li>
<li><b>Products with a story, at the very start.</b> A small-batch hot sauce or candle brand can test demand on social before paying for a store.</li>
<li><b>Anyone building an audience before opening.</b> A restaurant or gym opening in six months can collect followers and email sign-ups now, then launch the site a month before the doors open.</li>
</ul>
<p>Even then, we’d still claim the domain and put up a one-page site with your name, phone, area and a booking or order link. It costs little and you’ll want it the first time Meta flags your account for no reason you can find.</p>"""),

            ("Website or social media first: a side-by-side by business type", f"""<p>Here’s how we’d call it for common Houston-area businesses. “Both early” means start them within the same month.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Business type</th><th>Build first</th><th>Why</th></tr></thead>
<tbody>
<tr><td>Plumber, HVAC, roofer, electrician</td><td>Website + Google profile</td><td>Customers search when something breaks. Social barely matters at the moment of need.</td></tr>
<tr><td>CPA, attorney, financial advisor</td><td>Website</td><td>Trust and credentials get checked on a site. LinkedIn is second.</td></tr>
<tr><td>Dentist, chiropractor, med spa</td><td>Website + Google profile</td><td>Booking, insurance and service pages. Instagram helps med spas soon after.</td></tr>
<tr><td>Restaurant or coffee shop</td><td>Both early</td><td>Menu and hours on a site, food photos on Instagram.</td></tr>
<tr><td>Food truck</td><td>Social</td><td>Location changes daily. A one-page site can follow.</td></tr>
<tr><td>Lash, nails, tattoo, hair</td><td>Social, then a booking site</td><td>Portfolio sells. Move booking to your own link fast.</td></tr>
<tr><td>Boutique retail</td><td>Both early</td><td>Instagram for new arrivals, website for hours and online sales.</td></tr>
<tr><td>Gym or fitness studio</td><td>Website, then social</td><td>Class schedule and pricing need a page. Social shows the community.</td></tr>
<tr><td>Product brand (e-commerce)</td><td>Website store</td><td>Sales happen on the site. Social and ads feed it.</td></tr>
<tr><td>B2B or industrial supplier</td><td>Website</td><td>Buyers check capabilities and certifications. LinkedIn is second.</td></tr>
<tr><td>Wedding or event venue</td><td>Both early</td><td>Couples browse photos on social, then tour and price on the site.</td></tr>
</tbody></table></div>
<!--fig:sides-->
<p>Notice how few rows say “social first.” For most service businesses around The Woodlands, Katy and Sugar Land, the first customer comes through a search, and a search lands on a Google profile or a website.</p>"""),

            ("The minimum viable website", f"""<p>You don’t need twenty pages to start. You need five that answer what a stranger wants to know before they call.</p>
<!--fig:mvwebsite-->
<p>Each service you want calls for should get its own short section or page with the area you cover, like “AC repair in The Woodlands, Spring and Conroe,” not one long list. Your phone number goes at the top of every page as a tap-to-call link. And put a real photo of you, your crew or your space somewhere on the homepage. Stock photos of smiling strangers in hard hats fool nobody in Houston.</p>
<p>On cost: a .com domain’s wholesale price rose to $10.97 on Nov. 1, 2026, per {SRC['verisign']}, so expect to pay a registrar somewhat more than that each year. Builder plans on Squarespace run from $19 a month billed annually ($25 month to month) for Basic up to $99 a month for Advanced, per {SRC['sqs']}, and the annual plans include a domain for the first year. Wix and WordPress.com publish their own tiers; our {L('/blog/wordpress-vs-wix-vs-squarespace-vs-webflow-small-business/', 'platform comparison')} helps you pick.</p>
<p>So a do-it-yourself site can cost a few hundred dollars for the first year plus a weekend or two of your time. A professionally built small site costs more, and our guide to {L('/blog/how-much-does-a-website-cost-the-woodlands/', 'website costs in The Woodlands')} breaks down why. If you’re doing it yourself, {L('/blog/how-to-start-a-business-website/', 'how to start a business website')} walks through it step by step.</p>"""),

            ("The minimum viable social media presence", f"""<p>One account, kept alive, beats four abandoned ones. A dead Instagram with a last post from opening week tells people you might be closed.</p>
<!--fig:mvsocial-->
<p>Which one? Go where your customers are. Per {SRC['pew']}, in its 2026 survey, 84 percent of U.S. adults use YouTube, 70 percent Facebook, 51 percent Instagram, 37 percent TikTok and 31 percent LinkedIn. For most local businesses that means Facebook or Instagram (run both from Meta Business Suite with the same posts), LinkedIn for B2B and professional services, and TikTok only if you’ll make video every week. Our {L('/blog/facebook-vs-instagram-vs-tiktok-local-business/', 'Facebook vs Instagram vs TikTok comparison')} goes deeper.</p>
<!--fig:pew-->
<p>The accounts are free. The cost is time: two or three posts a week takes most owners two to four hours once they’ve got a rhythm, more if you’re shooting video. Good phone photos of real work count for more than design polish. Put the website link in your bio, and once there’s a booking page, send people there instead of to your DMs.</p>"""),

            ("What about a Google Business Profile?", f"""<p>Build it the same week as the website, or before it. It’s free, it’s what shows up in the map results when someone searches “bakery near me” in Kingwood, and for service businesses it often brings more calls than the website does in year one. Follow {SRC['gbpguide']} on your name, address and categories, and link it to your site. Our guide on why the {L('/blog/google-business-profile-number-one-asset/', 'Google Business Profile is your number one asset')} covers setup in detail.</p>
<p>If you have to choose where to spend your first ten hours, spend them on the Google profile and a five-page site. Then post on one social account each week.</p>
<!--fig:path-->"""),

            ("What does the first year cost for each?", f"""<p>A ballpark for the bare minimum, assuming you do the work yourself. Paid help changes the numbers a lot, mostly in time saved.</p>
<!--fig:costs-->
<p>The biggest cost on both sides is your hours. Owners usually underestimate social, because there’s no finish line. A website takes a burst of work, then an hour or two a month. Social takes a little time every week forever. That difference matters when you’re also answering the phone, doing the job and filing your sales tax.</p>"""),

            ("Already started on Instagram? How to add the website without losing momentum", f"""<p>Lots of owners in Houston start the other way around: the Instagram took off, the DMs are full, and now there’s no time to build anything. That’s a good problem, but it gets expensive. Every booking that happens in DMs is a conversation you have to answer by hand, often at 10 p.m., and none of it shows up in Google.</p>
<p>Say you run a lash studio in Cypress with 3,000 followers and a booking calendar handled through messages. The fix isn’t a big website project. It’s a weekend:</p>
<ol>
<li>Register the domain and build a three-page site: services and prices, about, and booking.</li>
<li>Connect a booking tool so clients pick their own time. Put that link in your bio and pin a post about it.</li>
<li>Reuse your best Instagram photos as the site’s portfolio. You already have the content.</li>
<li>Add the website and booking link to your Google Business Profile.</li>
<li>Reply to new DMs with the booking link for a month until people get used to it.</li>
</ol>
<p>Your followers move over fast once booking is easier than messaging. And the site starts collecting the searches you were missing, like “lash extensions Cypress TX,” which Instagram was never going to catch.</p>"""),

            ("Once you have both, make them feed each other", f"""<p>The website and social accounts work better as a pair than either does alone. A few habits that cost nothing:</p>
<ul>
<li><b>Post the work, link the page.</b> When you share a finished kitchen in Kingwood or a new menu item in The Woodlands, link to the matching service or menu page, not the homepage.</li>
<li><b>Put social proof on the site.</b> Embed a few recent posts or reviews on the homepage. New visitors see you’re active this month.</li>
<li><b>Collect emails on both.</b> Followers belong to the platform; an email list belongs to you. A simple sign-up on the site, promoted on social once a month, builds the one audience nobody can switch off.</li>
<li><b>Use the same name, photo and hours everywhere.</b> Mismatched hours between Instagram, Google and the website are a common reason people show up to a locked door, and a common reason for one-star reviews.</li>
</ul>
<p>When you’re ready to put money behind it, ads on Meta usually send traffic to a page on your website, not your profile, so the site you built in week one becomes the landing page for everything you run later. Our {L('/blog/social-media-marketing-for-small-business/', 'social media guide for small businesses')} covers the posting side once the basics are in place.</p>"""),

            ("Mistakes that cost new businesses their first customers",f"""<ul>
<li><b>A Linktree instead of a website.</b> Fine as a bio link, useless for Google. Nobody searching “pediatric dentist Pearland” will find it.</li>
<li><b>A website without a phone number above the fold.</b> Mobile visitors want to tap and call. Make it easy.</li>
<li><b>Opening on social, then going quiet after launch week.</b> Pick a pace you can keep for a year.</li>
<li><b>Building the site on someone else’s account.</b> The domain, hosting and Google profile should be in the business’s name, with your email as owner.</li>
<li><b>Waiting for perfect.</b> A clean five-page site live this month beats a beautiful one in April.</li>
</ul>
<p>If you’re opening soon, our {L('/blog/grand-opening-marketing-plan-30-days/', '30-day grand opening plan')} puts these pieces in order, and our {L('/services/web-design-seo-pr/', 'web design and SEO team')} builds sites for Houston businesses that need one done right the first time.</p>
<p>If you’re launching and not sure where your first dollars should go, <a href="/contact/">get in touch</a>. Tell us what you sell and who buys it, and a senior strategist will map out which channels to build first and what each should cost.</p>"""),
        ],
        "faq": [
            ("Can I use a Facebook page instead of a website for my business?",
             "You can at the very start, but it leaves gaps. A Facebook page doesn’t rank well for most local service searches, you don’t own it, and many customers who find you elsewhere will look for a website to confirm you’re real. A simple five-page site on your own domain fixes all three. Keep the Facebook page as a second place to show recent work and updates."),
            ("Do I need a website if I have a Google Business Profile?",
             "A Google Business Profile can bring in calls on its own, especially for service businesses. A website still helps. It gives Google and AI tools more detail about your services and areas, it’s where people go after reading your reviews, and it gives you landing pages for ads later. Most new businesses should build both within the same few weeks."),
            ("How many social media platforms should a new business be on?",
             "Start with one you can keep active, two at most. For most local businesses that’s Facebook or Instagram, which you can manage together from Meta Business Suite. Add LinkedIn for professional services and B2B. Reserve the account names on other platforms so nobody else takes them, but don’t post there until you can keep up a steady pace."),
            ("Is it worth paying for a website when I’m just starting out?",
             "It depends on your time and what a customer is worth. A do-it-yourself builder site can cost a few hundred dollars for the first year, plus a couple of weekends. A professional build costs more but is usually faster and better at turning visitors into calls. If one new customer pays for the site, paying for it early tends to make sense."),
            ("Should my business website or Instagram link to online booking?",
             "Both should. Put the booking link at the top of your website and in your Instagram bio, and add it to your Google Business Profile if Google supports your booking tool. Sending people to the same booking page from every channel cuts down on back-and-forth messages and makes it easier to see which channel brings in appointments."),
        ],
        "figures": {
            "verdict": {
                "type": "steps",
                "title": "The order we’d build it in",
                "sub": "For most new Houston-area businesses",
                "steps": [["Week 1", "Register the domain in the business’s name. Claim the Google Business Profile."], ["Weeks 1-3", "Launch a five-page website with tap-to-call and real photos."], ["Week 3", "Link the Google profile to the site. Ask first customers for reviews."], ["Week 4", "Open one social account and post two or three times a week."], ["Month 3", "Add a second channel only if the first one is steady."]],
                "alt": "Step order for building a website, Google Business Profile and social media for a new business in Houston and The Woodlands",
                "caption": "Visual businesses can swap weeks 2 and 4. Everyone else, build in this order.",
            },
            "sides": {
                "type": "compare",
                "neutral": True,
                "title": "What each one is good at",
                "left": {"title": "Website", "items": ["You own it outright", "Shows up in Google searches", "Readable by AI answer tools", "Holds prices, areas and forms", "Works for years with light upkeep"]},
                "right": {"title": "Social media", "items": ["Free to start today", "Shows personality and real work", "Reaches people not searching yet", "Easy to post what’s new this week", "Builds an audience before launch"]},
                "alt": "Comparison of a website and social media strengths for new businesses in Houston and The Woodlands",
                "caption": "They do different jobs. The website closes; social introduces.",
            },
            "mvwebsite": {
                "type": "checklist",
                "title": "The minimum viable website",
                "sub": "Five pages, plus the details that make people call",
                "items": ["Home: what you do, where, and a phone number", "Services: a short section for each one", "About: who you are, with a real photo", "Reviews or work samples", "Contact: form, phone, hours, service area", "Tap-to-call button on every page", "Loads fast on a phone", "Domain and accounts in the business’s name"],
                "alt": "Checklist of a minimum viable website for a new small business in Houston and The Woodlands",
                "caption": "Blog, pricing calculator and team page can all wait for month three.",
            },
            "mvsocial": {
                "type": "checklist",
                "title": "The minimum viable social presence",
                "sub": "One account, kept alive",
                "items": ["One platform where your customers are", "Profile photo, bio, hours and website link", "Two or three posts a week", "Real photos of work, people and place", "Booking or contact link, not DMs", "Same handle reserved on other platforms"],
                "alt": "Checklist of minimum social media setup for a new business in Houston and The Woodlands",
                "caption": "Reserving your name elsewhere costs nothing. Posting there before you’re ready costs credibility.",
            },
            "pew": {
                "type": "columns",
                "title": "Share of U.S. adults who use each platform",
                "sub": "Pew Research Center, 2026",
                "labels": ["YouTube", "Facebook", "Instagram", "TikTok", "LinkedIn", "Nextdoor"],
                "values": [84, 70, 51, 37, 31, 18],
                "highlight": [1, 2],
                "y_label": "% of adults",
                "note": "Source: Pew Research Center social media fact sheet, survey Jan. 30-June 18, 2026",
                "alt": "Column chart of social media platform use among U.S. adults for businesses in Houston and The Woodlands deciding where to post",
                "caption": "Facebook and Instagram still reach the widest local audience for most Houston businesses.",
            },
            "path": {
                "type": "funnel",
                "title": "How a new customer usually finds you",
                "stages": [["Searches on Google or Maps", "Need appears"], ["Finds your Google profile", "Reviews, photos"], ["Checks your website", "Proof you’re real"], ["Calls, books or fills a form", "Lead"]],
                "note": "Social often adds a step before the search: someone saw your post first",
                "alt": "Funnel showing how customers in Houston and The Woodlands find a new local business through Google, its profile and website",
                "caption": "Social helps at the top. The website and Google profile do the work at the bottom.",
            },
            "costs": {
                "type": "bars",
                "title": "First-year cost of the bare minimum",
                "sub": "Doing it yourself, before ad spend",
                "items": [["Google Business Profile", 0, "$0"], ["Social accounts", 0, "$0"], ["Domain name", 20, "~$15-$25"], ["Website builder, annual plan", 228, "$228-$468"], ["Photos (phone vs. a pro)", 300, "$0-$600"]],
                "highlight": [3],
                "note": "Builder figures from Squarespace’s Basic and Core annual plans. Domain and photo ranges are illustrative example estimates.",
                "alt": "Bar chart of first-year costs for a minimum website, domain and social media setup for a new Houston or The Woodlands business",
                "caption": "Your hours are the real cost, and social takes more of them over a year than a small site does.",
            },
        },
    },
    # ------------------------------------------------------------------ post 3: GBP calls
    {
        "slug": "how-to-get-more-calls-from-google-business-profile",
        "title": "How to Get More Calls From Your Google Business Profile",
        "seo_title": "How to Get More Calls From Your Google Business Profile",
        "desc": "A field-by-field tune-up for Houston and The Woodlands businesses: categories, services, hours, photos, the call button, booking links and reviews.",
        "category": "Local SEO",
        "icons": ["Google Business Profile", "Google", "Search Console"],
        "art": "b4",
        "hero": "phone",
        "hero_alt": "Illustration of a phone for getting more calls from a Google Business Profile in Houston and The Woodlands",
        "related": ["google-business-profile-number-one-asset", "google-business-profile-posts-do-they-work", "why-is-my-business-phone-not-ringing"],
        "sections": [
            (None, f"""<p>Picture a Saturday morning in Spring. A homeowner’s garage door won’t close, they search “garage door repair near me,” and three profiles show up in the map. One has 14 photos, hours that say “Open 24 hours,” and a call button that rings a number nobody answers on weekends. The second says “Closed.” The third shows Saturday hours, a fresh review from Tuesday and photos of an actual truck. Guess which one gets the call.</p>
<p><b>The short answer:</b> to get more calls from a Google Business Profile, make the call button the easiest next step. Pick the right primary category, list every service, keep hours accurate (including holidays), put a phone number on the profile that a person answers, add recent real photos, and keep fresh reviews coming in with replies to each one.</p>
<p>Our {L('/blog/google-business-profile-number-one-asset/', 'Google Business Profile guide')} covers setup and ranking. This page is narrower: you already show up, and you want more of the people who see you to pick up the phone. We’ll go field by field.</p>"""),

            ("How many calls is your Google Business Profile getting now?", f"""<p>Open your profile, choose Performance, set a date range and apply. Per {SRC['perf']}, “Calls” counts clicks on the call button on your profile, “Views” counts people who saw the profile on Search and Maps (one person counts once a day), and searches show the terms that surfaced you, updated at the start of each month with up to five days’ delay. The data covers both organic results and Google Ads.</p>
<p>Two caveats. A call click isn’t a conversation; someone can tap and hang up. And Google stopped showing call history on July 31, 2024, per {SRC['chathist']}, so you can no longer see who called from inside the profile. If you want to know which calls turned into jobs, you need call tracking; our {L('/blog/call-tracking-which-ads-make-phone-ring/', 'call tracking guide')} explains how to set it up without hurting your listing.</p>
<p>Then do one division: calls divided by views, for the last three months. That’s your call rate. It isn’t a Google metric, it’s ours, but it’s the most useful number on the page because it measures whether the profile convinces people, separate from whether Google shows it.</p>
<!--fig:callrate-->
<p>If views are healthy and the call rate is low, the profile is the problem and this page is for you. If views are low, that’s a ranking and relevance problem; start with {L('/blog/rank-in-google-map-pack-houston/', 'ranking in the Houston map pack')} instead.</p>"""),

            ("Field 1: the primary category", f"""<p>The primary category decides which searches you’re eligible for and what Google labels you as under your name. Get it wrong and you show up for the wrong searches, which is where bad call rates come from.</p>
<p>Google’s guidelines say to use as few categories as possible to describe your core business, per {SRC['gbpguide']}. Pick the primary for the service that makes most of your money and the calls you most want. A Woodlands company that does mostly AC repair and some plumbing should be “Air conditioning repair service” or “HVAC contractor” first, with plumbing as a secondary. Then search your main keyword in an incognito window from a few ZIP codes and check which category the top three competitors use. If they all use something you don’t, find out why.</p>
<p>The mistake we see most: a category that’s too broad (“Contractor”) or too narrow for the call you want (“Water heater installation” as primary when water heaters are 10 percent of revenue).</p>"""),

            ("Field 2: services, and why they show up in more searches than you think", f"""<p>Under Edit profile, the services list lets you add Google’s suggested services for each category and your own custom ones. Fill it in completely, with plain names customers actually search for, like “AC not cooling” instead of “HVAC diagnostics,” or “root canal” instead of “endodontic therapy.” Add a one-line description and a starting price where you’re comfortable quoting.</p>
<p>Services help Google match you to specific searches and help the person reading the profile confirm you do the thing they need. A profile that lists “drain cleaning, sewer camera inspection, slab leak repair” gets the call from someone in Sugar Land with a slab leak. A profile that just says “Plumber” makes them check the website first, and some of them won’t come back.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Field</th><th>Where to find it</th><th>What to set for more calls</th></tr></thead>
<tbody>
<tr><td>Primary category</td><td>Edit profile &gt; Business information</td><td>The service you most want calls for</td></tr>
<tr><td>Services</td><td>Edit profile &gt; Services</td><td>Every service, in customer words, with short descriptions</td></tr>
<tr><td>Phone</td><td>Edit profile &gt; Contact</td><td>A local number answered during listed hours</td></tr>
<tr><td>Hours</td><td>Edit profile &gt; Hours</td><td>Real hours, plus special hours for holidays and storms</td></tr>
<tr><td>Chat</td><td>Edit profile &gt; Contact &gt; Chat</td><td>Text or WhatsApp if someone monitors it</td></tr>
<tr><td>Booking link</td><td>Profile &gt; Booking</td><td>Your scheduler, set as preferred link</td></tr>
<tr><td>Photos</td><td>Profile &gt; Add photo</td><td>Recent, real, and showing the people who show up</td></tr>
<tr><td>Reviews</td><td>Profile &gt; Read reviews / Ask for reviews</td><td>Steady new reviews and a reply to every one</td></tr>
</tbody></table></div>
<p>Menu names shift a little between the Search and Maps versions, but those are the paths as of late 2026.</p>"""),

            ("Field 3: the phone number and the call button", f"""<p>The call button only works if the number behind it gets answered. Google’s guidelines ask for a number that connects to your individual location and a local number instead of a central call center line where possible, per {SRC['gbpguide']}. Under Edit profile, then Contact, you can add up to two additional numbers besides the primary, per {SRC['contact']}.</p>
<p>That setup is what makes call tracking safe: many businesses put a tracking number in the primary slot and their main line as an additional number, so the profile’s calls are counted without losing the number customers and directories already know. Ask your call-tracking provider how they recommend doing it before you switch.</p>
<p>Then the unglamorous part. Call your own profile at 7:30 a.m., at lunch and at 5:45 p.m. on a weekday. If it rolls to a full voicemail box, you’ve found your call-rate problem. In accounts we’ve run, missed calls during listed hours cost more business than any setting on the profile. If you’re seeing calls drop for no obvious reason, our post on {L('/blog/why-is-my-business-phone-not-ringing/', 'why the phone isn’t ringing')} walks through the diagnosis.</p>
<!--fig:missed-->"""),

            ("Field 4: hours, special hours and storm days", f"""<p>Hours decide whether Google shows “Open” or “Closed” next to your name, and “Closed” kills calls even when you’d happily pick up. Set your real regular hours, then use special hours for holidays and one-off days, which Google’s guidelines specifically allow, per {SRC['gbpguide']}.</p>
<p>Houston adds its own reasons. Freezes in January, hurricanes from June through November, and the days after a storm when half of Cypress loses power. If you’re open and taking emergency calls after a storm, update special hours that morning. If you’re closed, say so, then reopen the profile the minute you’re back. Roofers, tree services, restoration companies and plumbers who answer on the worst day of the year earn a lot of the calls.</p>
<p>And if your phones are answered 24/7 but the office isn’t, list the hours someone will actually pick up. “Open 24 hours” with nobody answering at 2 a.m. turns into one-star reviews.</p>"""),

            ("Field 5: photos that make people call", f"""<p>Photos are the part of the profile people scroll before they decide. Google lists photos and videos among the things that help a profile, per {SRC['rank']}, but for calls the point is trust. Show the van with your name on it, the crew in uniform, the office front door, before-and-after shots of real jobs in recognizable Houston neighborhoods, and the owner. People call faces.</p>
<p>Add a few new photos every month so the newest ones aren’t from 2022. The full shot list by business type is in our {L('/blog/google-business-profile-photos/', 'Google Business Profile photos guide')}, so we won’t repeat it here. One addition: if customers have uploaded unflattering photos, the best answer is more good ones, not a fight with Google.</p>
<!--fig:photos-->"""),

            ("Field 6: booking links and chat, for people who won’t call", f"""<p>Some customers will never call, especially younger ones and anyone at work. Give them another way, or they leave.</p>
<p><b>Booking links.</b> From your profile, choose Booking and add a link, and if you have more than one you can mark a preferred link that shows at the top, per {SRC['links']}. Google’s link policies require a verified profile and a landing page for your business, and rule out social media, messaging and link-shortener URLs, per {SRC['linkpol']}. The page also has to load without a login or CAPTCHA blocking Google’s check. Point it at your real scheduler.</p>
<p><b>Chat.</b> Under Edit profile, then Contact, then Chat, you can add WhatsApp, a text-capable number or Facebook Messenger, per {SRC['chat']}, which says the option is available in select regions. {SRC['ser']} reported text and WhatsApp chat rolling out to U.S. businesses in January 2025. Only turn it on if someone answers messages within a few hours; an unanswered text is worse than no option.</p>
<p>Bookings show up as their own metric in Performance, but only for bookings managed through a booking provider, per {SRC['perf']}.</p>"""),

            ("Field 7: reviews, the field customers read hardest", f"""<p>Reviews are where people decide between you and the next profile. {SRC['bl']} found 74 percent of consumers look for reviews written in the last three months, 68 percent will only use a business rated four stars or higher, and 89 percent expect owners to respond.</p>
<!--fig:reviews-->
<p>So the goals are recency and replies, not just a big number. A profile with 400 reviews and nothing new since spring loses to one with 60 and three from this week. Ask every happy customer, the same day, with a direct link. Reply to every review, good and bad, within a few days, and write the replies like a person: mention the job, the neighborhood, the tech’s name. Our {L('/blog/complete-guide-google-reviews/', 'complete guide to Google reviews')} has scripts and the rules on what you can and can’t offer for a review.</p>"""),

            ("How long does it take to see more calls from Google?", f"""<p>Fixes that change what people see, like hours, the phone number, photos and the booking link, can move the call rate within a few weeks, because they affect people already looking at your profile. Category and services changes take longer, since they change which searches you appear in. Reviews compound over months.</p>
<!--fig:tuneup-->
<p>Measure in monthly blocks and compare the same months year over year when you can. Houston demand swings with the weather: an HVAC profile in The Woodlands gets more views in July than in February no matter what you change, which is why the call rate is a better yardstick than raw calls.</p>
<!--fig:area-->
<p>Service-area businesses should also check the service area itself. Google says service-area businesses should hide their address and set the area they serve, per {SRC['gbpguide']}. List the cities and ZIP codes you actually drive to (The Woodlands, Spring, Conroe, Magnolia, Tomball), not all of Greater Houston. Being far from the searcher is one of the three things Google weighs, alongside relevance and prominence, per {SRC['rank']}, so a radius you can’t serve mostly brings calls you’ll turn down. If you’ve moved or are thinking about it, read our post on {L('/blog/change-business-address-google-without-suspension/', 'changing your address without a suspension')} first.</p>
<p>Posts can help a little with the call rate too; our review of whether {L('/blog/google-business-profile-posts-do-they-work/', 'Google Business Profile posts work')} explains where they earn their time. And if the profile is doing its job and you want more of those searches, {L('/services/search-marketing/', 'our search marketing team')} runs the Google Ads and local SEO side.</p>
<p>If your profile gets plenty of views but the phone stays quiet, <a href="/contact/">get in touch</a>. Tell us about the business and the calls you want more of, and a senior strategist will put together a plan for the profile and everything around it.</p>"""),
        ],
        "faq": [
            ("Why does my Google Business Profile get views but no calls?",
             "Usually something on the profile makes people hesitate or choose another business. Common causes are a primary category that attracts the wrong searches, hours showing closed, old or stock photos, few recent reviews, or a phone number that goes to voicemail. Work out your call rate by dividing calls by views in Performance, then fix the fields in this guide one at a time and watch the rate."),
            ("Can I use a call tracking number on my Google Business Profile?",
             "Many businesses do. A common approach is to put the tracking number in the primary phone field and keep the main business line as an additional number, which Google allows up to two of. That keeps your main number tied to the listing while counting calls from the profile. Ask your call tracking provider for their recommended setup and keep the number local."),
            ("Does Google Business Profile show who called my business?",
             "Not anymore. Google removed call history from Business Profile on July 31, 2024. The Performance page still counts call button clicks, but it doesn’t show caller numbers or whether the call connected. To see who called and whether the call turned into a job, use a call tracking number or your phone system’s call logs alongside the profile data."),
            ("Do Google Business Profile calls count calls from Google Ads?",
             "Google says profile performance data includes interactions from both organic results and Google Ads. That means some call clicks in your profile performance may come from people who first saw an ad with your location. If you run Google Ads, track ad calls separately in your Google Ads account so you don’t count the same call twice when you compare channels."),
            ("How often should I update my Google Business Profile to get more calls?",
             "Check it weekly and update it whenever something changes. A good rhythm is new photos each month, special hours before every holiday and storm, a reply to each review within a few days, and a quick review of the call rate at the start of each month. Most of the gain comes from keeping the profile accurate and current rather than from big changes."),
        ],
        "figures": {
            "callrate": {
                "type": "stats",
                "title": "Your call rate, worked out",
                "stats": [["2,400", "Profile views in 3 months"], ["96", "Call button clicks"], ["4%", "Call rate: calls ÷ views"], ["6%", "Target after the tune-up"]],
                "note": "Illustrative example. Call rate is our own yardstick, not a Google metric.",
                "alt": "Example call rate calculation from Google Business Profile performance data for a Houston or The Woodlands business",
                "caption": "Two points of call rate on the same views is 48 more calls a quarter in this example.",
            },
            "missed": {
                "type": "funnel",
                "title": "Where profile calls leak",
                "stages": [["People who see the profile", "Views"], ["Tap the call button", "Calls metric"], ["Someone picks up", "Connected"], ["Booked a job", "Customer"]],
                "note": "Google reports the first two stages. Call tracking and your CRM cover the rest.",
                "alt": "Funnel showing how Google Business Profile views turn into calls and customers for Houston and The Woodlands businesses",
                "caption": "Most of the leak we see sits in stage three: nobody answered.",
            },
            "photos": {
                "type": "compare",
                "title": "Photos that cost calls vs. earn them",
                "left": {"title": "Costs calls", "items": ["Stock images", "Newest photo is two years old", "Logo uploaded five times", "Dark, blurry job photos", "No people anywhere"]},
                "right": {"title": "Earns calls", "items": ["Your crew, van and storefront", "New photos every month", "Before and after of real jobs", "Bright, phone-shot, honest", "The owner’s face"]},
                "alt": "Comparison of Google Business Profile photos that lose and win phone calls for Houston and The Woodlands businesses",
                "caption": "Polish matters less than proof that real people will show up.",
            },
            "reviews": {
                "type": "bars",
                "title": "What review readers expect",
                "sub": "Share of U.S. consumers, 2026",
                "items": [["Expect owners to respond", 89, "89%"], ["Want reviews from last 3 months", 74, "74%"], ["Only use 4+ star businesses", 68, "68%"], ["Only use 4.5+ star businesses", 31, "31%"]],
                "highlight": [0],
                "note": "Source: BrightLocal Local Consumer Review Survey 2026",
                "alt": "Bar chart of consumer review expectations relevant to Google Business Profile calls for Houston and The Woodlands businesses",
                "caption": "Replies and recency are the cheapest wins on the profile.",
            },
            "tuneup": {
                "type": "checklist",
                "title": "The call-rate tune-up, in order",
                "sub": "Fastest effect first",
                "items": ["Call the profile at three times of day", "Fix hours and add holiday special hours", "Put an answered local number in primary", "Add 10+ recent real photos", "Add booking link and set it as preferred", "Fill every service in customer words", "Check the primary category against competitors", "Ask every happy customer for a review this week", "Reply to every review in your own words"],
                "alt": "Checklist for tuning up a Google Business Profile to get more phone calls in Houston and The Woodlands",
                "caption": "The first three take an afternoon and fix most of what we find.",
            },
            "area": {
                "type": "map",
                "title": "Set the service area you actually drive",
                "sub": "Example for a north Houston service business",
                "highlight": ["The Woodlands", "Spring", "Conroe", "Magnolia", "Tomball", "Shenandoah"],
                "note": "Illustrative example",
                "alt": "Map of a realistic Google Business Profile service area around The Woodlands and north Houston",
                "caption": "A tight, honest area beats “Greater Houston” for calls you’ll actually take.",
            },
        },
    },
]
