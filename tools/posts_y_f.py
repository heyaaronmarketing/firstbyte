"""Batch 25 (module y_f): LinkedIn for business owners, YouTube for small business, and Google Ads vs. Facebook Ads.

Research, LinkedIn post: AuthoredUp's LinkedIn character limit guide (updated Nov. 5, 2026: headline 220, About 2,600,
post 3,000, comment 1,250, connection note 300, company tagline 120, company description 2,000); LinkedIn's Pages best
practices page (complete Pages get 30% more weekly views, weekly posting 2x engagement, images 2x comment rate, video
5x engagement, live 24x, 150 followers as a growth point); lemlist's help article on LinkedIn invitation limits
(roughly 100 per rolling week; free-account notes capped at 200 characters and a few per month); Dripify's help
article (free accounts get roughly 5 to 10 personalized notes a month); U.S. Chamber of Commerce on LinkedIn's
Services marketplace (request-a-proposal button, clients can message without Premium, reviews). LinkedIn's own help
center could not be fetched from here, so invitation numbers are attributed to the third-party tools that report them.

Research, YouTube post: YouTube Help on feature eligibility (phone verification unlocks videos over 15 minutes, custom
thumbnails and live streaming; advanced features unlock clickable links in descriptions, pinned comments, chapters
and A/B testing); YouTube Help on three-minute Shorts (vertical or square up to 3 minutes, uploads from Oct. 15, 2024;
Shorts over one minute with a Content ID claim are blocked); the YouTube blog announcement of longer Shorts.

Research, Google vs. Facebook post: WordStream/LocaliQ 2026 Google Ads benchmarks (13,474 US search campaigns, April
2025 to March 2026: CTR 6.64%, CPC $5.42, CVR 8.18%, CPL $66.69; home and home improvement CPC $8.33, CPL $90.92;
attorneys CPC $9.87, CPL $131.63; business services CPL $93.69; dentists CPL $72.97; physicians CPL $40.04) and
WordStream/LocaliQ 2026 Facebook ads benchmarks (traffic CTR 1.93%, CPC $0.60; leads CTR 2.70%, CPC $1.80, CVR
8.54%, CPL $27.39; home and home improvement leads CPL $42.95), both last updated September 2026.
"""

A = lambda url, name: f'<a href="{url}" target="_blank" rel="noopener">{name}</a>'  # noqa: E731

SRC = {
    # LinkedIn post
    "limits": A("https://authoredup.com/blog/linkedin-character-limit", "AuthoredUp’s LinkedIn character limit guide"),
    "pages": A("https://business.linkedin.com/advertise/linkedin-pages/best-practices", "LinkedIn’s Pages best practices"),
    "lemlist": A("https://help.lemlist.com/en/articles/8514157-linkedin-connection-requests-limits-best-practices-avoiding-restrictions", "lemlist’s guide to LinkedIn invitation limits"),
    "dripify": A("https://help.dripify.com/en/articles/8490987-limited-personalized-connection-request-notes-for-free-linkedin-accounts", "Dripify"),
    "services": A("https://www.uschamber.com/co/good-company/the-leap/linkedin-services-marketplace", "the U.S. Chamber of Commerce"),
    # YouTube post
    "ytfeat": A("https://support.google.com/youtube/answer/9890437", "YouTube Help"),
    "ytshorts": A("https://support.google.com/youtube/answer/15424877", "YouTube’s three-minute Shorts page"),
    "ytperm": A("https://support.google.com/youtube/answer/9481328", "YouTube’s channel permissions page"),
    "noaa": A("https://www.noaa.gov/news-release/noaa-predicts-below-normal-2026-atlantic-hurricane-season", "NOAA"),
    "ytblog": A("https://blog.youtube/news-and-events/tall-updates-coming-to-shorts/", "YouTube’s announcement"),
    # Google vs Facebook post
    "gbench": A("https://www.wordstream.com/blog/2026-google-ads-benchmarks", "WordStream and LocaliQ’s 2026 Google Ads benchmarks"),
    "fbench": A("https://www.wordstream.com/blog/facebook-ads-benchmarks-2026", "WordStream and LocaliQ’s 2026 Facebook ads benchmarks"),
    "metasac": A("https://developers.facebook.com/docs/marketing-api/audiences/special-ad-category", "Meta’s Special Ad Categories documentation"),
    "gloc": A("https://support.google.com/google-ads/answer/1722038", "Google Ads Help"),
}

L = lambda href, text: f'<a href="{href}">{text}</a>'  # noqa: E731

POSTS = [
    # ------------------------------------------------------------------ post 1: LinkedIn for business owners
    {
        "slug": "linkedin-for-business-owners",
        "title": "LinkedIn for Business Owners: How to Get Clients Without Ads",
        "seo_title": "LinkedIn for Business Owners: Get Clients Without Ads",
        "desc": "How Houston and The Woodlands business owners get clients on LinkedIn without ads: profile and Page setup with real limits, plus a weekly posting routine.",
        "category": "Social media",
        "icons": ["LinkedIn", "Google Analytics", "HubSpot"],
        "art": "b6",
        "hero": "growth",
        "hero_alt": "Illustration of a rising growth line for LinkedIn client acquisition by Houston and The Woodlands business owners",
        "related": ["linkedin-ads-b2b-houston", "b2b-marketing-houston-energy-industrial", "cpa-accounting-firm-marketing-houston"],
        "sections": [
            (None, f"""<p>Say you own a 12-person commercial insurance agency off Lake Robbins Drive in The Woodlands. Your best clients came from referrals, golf and the chamber breakfast. Then a referral partner retires, and you realize you don’t know how anyone new would find you. You log into LinkedIn for the first time in two years. Your headline still says the title you had at your last job.</p>
<p>That’s the starting point for most owners we talk to, and it’s fixable in about a month.</p>
<p><b>The short answer:</b> to get clients on LinkedIn without ads, fix your personal profile first (headline, About, Featured), build a basic company Page, then spend about two hours a week on a routine: one or two useful posts, 20 minutes of comments on buyers’ posts, and a handful of personal connection requests and follow-ups to people who fit your client profile.</p>
<p>The rest of this page is the setup, with the real character limits, and a week-by-week routine built for a Houston B2B or professional services owner. If you’d rather pay to reach people, our {L('/blog/linkedin-ads-b2b-houston/', 'LinkedIn Ads guide for Houston B2B')} covers the paid side. This one is about the hours, not the budget.</p>"""),

            ("Why LinkedIn works for owners, and when it doesn’t", f"""<p>LinkedIn rewards people, not logos. A post from an owner who explains how a Harris County permit delay changed a client’s schedule will reach more of the right people than the same post from a company Page with 140 followers. That’s good news for a small firm, because the owner is the asset the big competitor can’t copy.</p>
<p>It works best when three things are true: your buyer has a job title (CFO, operations manager, practice administrator, facilities director), a client is worth a few thousand dollars or more, and the sale involves trust. Engineering firms in the Energy Corridor, CPAs in Sugar Land, commercial contractors along the Grand Parkway, IT providers, staffing firms in The Woodlands, law firms and consultants fit. Our {L('/blog/b2b-marketing-houston-energy-industrial/', 'B2B marketing guide for Houston energy and industrial companies')} goes deeper on those sectors.</p>
<p>It works poorly for a nail salon, a food truck or a plumber who mostly serves homeowners. Their customers are on LinkedIn too, but they aren’t in buying mode there. If that’s you, your time is better spent on Google Business Profile and reviews.</p>
<!--fig:map-->"""),

            ("Step one: the personal profile, with the limits that matter", f"""<p>Your profile is the landing page for everything else in this post. When someone sees your comment and clicks your name, they decide in about five seconds if you’re worth a connection. Here are the fields that matter, and how much room LinkedIn gives you, per {SRC['limits']}.</p>
<!--fig:limits-->
<p><b>Headline (220 characters).</b> Most owners waste this on a title: “Owner at Smith & Co.” Say who you help and with what instead. A few patterns we like:</p>
<ul>
<li>“I help Houston manufacturers cut freight costs | Owner, Gulf Coast Logistics Partners”</li>
<li>“Fractional CFO for The Woodlands and Spring businesses doing $2M-$20M in revenue”</li>
<li>“Commercial roofing for warehouses and retail centers in Katy, Cypress and Tomball”</li>
</ul>
<p><b>About (2,600 characters).</b> Only the first few lines show before “see more,” so the opening has to say who you work with and what changes for them. Then a short paragraph on how you work, two or three specific results you can actually back up, and a last line telling people how to reach you. Write it in first person. A third-person bio reads like a press release.</p>
<p><b>Featured section.</b> Pin three things: a post that explains your approach, a case study or one-page PDF, and a link to your contact page. This is the closest thing LinkedIn has to a sales page.</p>
<p><b>Photo and banner.</b> A recent, well-lit headshot. Use the banner to state what you do and where, in large type: “Commercial HVAC service, Greater Houston.” A skyline photo says nothing.</p>
<p><b>Experience.</b> Your current role should describe the business in plain language, not your duties. Add the service area. Somebody in Pearland searching for an outsourced controller should be able to tell you serve Pearland.</p>
<p><b>Services.</b> LinkedIn lets service providers list what they offer on their profile, with a “request a proposal” button that lets prospects message you without paying for InMail, and room for client reviews, according to {SRC['services']}. If you sell a service, fill this in. It’s one of the few places LinkedIn puts a buy button next to your name.</p>
<!--fig:profile-->"""),

            ("Do I need a LinkedIn company page for my small business?", f"""<p>Yes, but don’t expect it to bring in clients on its own. A company Page gives you credibility (people check it), a place for employees to link their profiles and a home for job posts. It’s also required if you ever run LinkedIn ads. Growth on a small Page is slow, though, and most of your reach will come from your own profile.</p>
<p>Set it up properly once, then spend most of your time elsewhere. {SRC['pages']} says Pages with complete information get 30% more weekly views, and companies that post weekly see twice the engagement. Complete, for LinkedIn, means a logo, a cover image, an overview with the words your buyers use, and the website, location, industry and company size filled in. You can also customize the call-to-action button, which is worth pointing at your contact page.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Company Page field</th><th>Limit</th><th>What to put there</th></tr></thead>
<tbody>
<tr><td>Tagline</td><td>120 characters</td><td>Who you serve and where: “IT support for law firms and medical practices in Greater Houston”</td></tr>
<tr><td>Overview (description)</td><td>2,000 characters</td><td>What you do, who for, service area towns, how to start a conversation</td></tr>
<tr><td>Call-to-action button</td><td>Preset options</td><td>“Contact us” pointing to your contact page, with UTM tags so you can see it in GA4</td></tr>
<tr><td>Location</td><td>Address fields</td><td>Your real office, plus additional locations if you have them</td></tr>
<tr><td>Logo and cover image</td><td>Image upload</td><td>Logo that reads at small size; cover with one line of text about what you do</td></tr>
</tbody></table></div>
<p>Character limits per {SRC['limits']}. LinkedIn changes layouts often, so check the editor’s counter when you paste.</p>
<!--fig:pagevsprofile-->"""),

            ("What should a business owner post on LinkedIn?", f"""<p>Posts that a buyer would forward to a colleague. That usually means one of five types, and you can rotate through them without running out of ideas for a year.</p>
<ol>
<li><b>The lesson from a job.</b> What went wrong on a project, what you learned, what you’d tell the next client. Keep client names out unless you have written permission.</li>
<li><b>The local change.</b> A new Texas rule, a city of Houston permitting change, a Montgomery County development, a toll road opening. Explain what it means for your buyer.</li>
<li><b>The myth you correct often.</b> “Most owners think their key-person insurance covers X. It doesn’t, and here’s what does.”</li>
<li><b>The number.</b> A useful figure from your work, with context. “In the warehouses we service, compressor failures cluster in the first week over 95 degrees.” If it’s your experience, say so.</li>
<li><b>The opinion.</b> Something you believe about your industry that others in it won’t say. These get comments.</li>
</ol>
<p>Posts can run up to 3,000 characters, per {SRC['limits']}, but the strongest ones from owners we’ve seen are often 150 to 300 words. Put the point in the first two lines, because that’s all people see before “see more.” Images and video help: LinkedIn’s own guidance says images typically double the comment rate and video gets five times the engagement, per {SRC['pages']}. A phone video of you explaining one thing in 60 seconds, filmed in your shop or on a job site in Conroe, beats a stock photo every time.</p>
<p>Leave the link out of the post body when you can; put it in the first comment or skip it. In accounts we’ve worked on, posts that keep people on LinkedIn tend to travel further. For ideas you can adapt across platforms, our {L('/blog/content-marketing-service-businesses/', 'content marketing guide for service businesses')} has more.</p>
<!--fig:boost-->"""),

            ("The weekly routine: about two hours", f"""<p>The routine matters more than any single post. Most owners post three times in January and disappear by Valentine’s Day. Here’s a week that fits around a real job.</p>
<!--fig:week-->
<p><b>Monday, 20 minutes.</b> Write the week’s post. Draft it on your phone in the truck or between meetings. Note one question a client asked you last week; that’s usually the topic.</p>
<p><b>Tuesday, 15 minutes.</b> Publish in the morning, then stay around for 15 minutes to answer every comment. Early replies help the post reach more people and they’re where conversations start.</p>
<p><b>Wednesday, 20 minutes.</b> Comment on posts from 8 to 10 people who fit your client profile or refer to people who do. A real comment adds something: a related experience, a question, a respectful disagreement. “Great post!” is invisible.</p>
<p><b>Thursday, 25 minutes.</b> Send connection requests to people you’ve interacted with, people who viewed your profile and fit, and people met at events. Then follow up with existing connections who engaged with your posts.</p>
<p>None of this requires being in an office. Plenty of owners in The Woodlands and Spring do Wednesday’s comments from a phone between site visits.</p>
<p><b>Friday, 20 minutes.</b> Log what happened in your CRM or a spreadsheet: new connections, conversations, calls booked. If you don’t track it, in three months you won’t know whether LinkedIn is worth the time.</p>
<p>Optional second post on Thursday once the routine sticks. Two strong posts a week beat five weak ones.</p>"""),

            ("How many LinkedIn connection requests can I send a week?", f"""<p>LinkedIn doesn’t publish the exact number, but outreach tools report a cap of roughly 100 invitations per rolling week, per {SRC['lemlist']}. Free accounts also get only a few personalized notes a month: {SRC['lemlist']} puts it at 3 and {SRC['dripify']} at 5 to 10, with notes capped at 200 characters on most free accounts. Premium lifts the note limit.</p>
<p>For an owner doing this by hand, the cap isn’t the problem. Twenty to thirty thoughtful requests a week is plenty, and quality keeps your acceptance rate high. If a lot of people ignore or report your requests, LinkedIn can restrict you.</p>
<p>If you have a note, make it short and specific:</p>
<blockquote>“Hi Dana, saw your comment on the TxDOT 249 post. We do site work for a few developers along that corridor in Magnolia. Would be glad to connect.”</blockquote>
<p>No pitch in the request. No pitch in the first message after they accept, either. Thank them, and if their profile gives you a real reason to talk, mention it. The pitch, if it ever comes, comes after they’ve engaged with something you posted or asked a question.</p>
<p>Avoid automation tools that send invites and messages for you. They break LinkedIn’s rules, they can get your account restricted, and buyers can tell. The whole advantage of LinkedIn for a small firm is that a real person is on the other end.</p>
<!--fig:pipeline-->"""),

            ("From conversation to client", f"""<p>A LinkedIn conversation turns into business when you move it off LinkedIn. Once someone has replied a couple of times and there’s a real need, suggest a 15-minute call. Give them a scheduling link or two time options. Then treat it like any other lead: fast follow-up, a clear next step, a note in your CRM. Our post on {L('/blog/speed-to-lead-response-time-follow-up-crm/', 'speed to lead and follow-up')} covers why the first hour matters.</p>
<p>Send people somewhere useful when they want to learn more. If your website’s service pages are thin, LinkedIn traffic will bounce off them. A page for each service with a clear contact form does more than a homepage. And add your newsletter or email list to your Featured section; a LinkedIn connection is something LinkedIn can take away, but an email subscriber is yours. Our {L('/blog/email-marketing-basics/', 'email marketing basics')} guide covers the setup.</p>
<p>Track the source. Put UTM tags on every link you share from LinkedIn (utm_source=linkedin, utm_medium=organic, utm_campaign=profile or post) so GA4 shows LinkedIn as its own line. Ask every new client how they heard about you, and write the answer down.</p>"""),

            ("Mistakes that make owners quit too early", f"""<p>The most common one is judging LinkedIn by likes. A post with 11 reactions that gets a message from a facilities manager at a hospital in the Texas Medical Center is a great post. Count conversations, not reactions.</p>
<p>The second is posting only from the company Page. The Page is your storefront; your profile is the salesperson. Share Page posts from your own profile and ask your team to do the same, but write most posts as yourself.</p>
<p>The third is treating every post like an ad. If every post says “call us,” people stop reading. Teach for months, and mention what you sell when it fits the topic.</p>
<p>The fourth is quitting at week six. LinkedIn’s own Pages guide says growth tends to pick up after a Page reaches 150 followers, per {SRC['pages']}, and in our experience personal profiles behave similarly: the first months feel quiet. Give the routine a full quarter before you judge it.</p>
<p>Last, ignoring the rest of your marketing. LinkedIn works best when someone who sees your post can Google you and find good reviews, a clear website and consistent branding. If that part is shaky, start with our {L('/blog/law-firm-marketing-houston/', 'law firm marketing guide')} or the {L('/blog/cpa-accounting-firm-marketing-houston/', 'CPA marketing guide')} for how that whole system fits together in a professional services firm, or see our {L('/services/paid-social-advertising/', 'paid social')} and {L('/services/creative-branding/', 'branding')} work.</p>
<p>If you’d like a senior strategist to look at your profile, your Page and your buyer list and turn them into a plan your schedule can actually keep, <a href="/contact/">get in touch</a> and tell us who your best clients are.</p>"""),
        ],
        "faq": [
            ("Is LinkedIn Premium worth it for a small business owner?",
             "For most owners doing a few hours of outreach a week, start without it. The free account lets you post, comment and send connection requests. Premium mainly adds more personalized notes, InMail credits and more detail on who viewed your profile. If you find yourself hitting the note limit every month because the routine is working, that’s the point where paying for Premium makes sense."),
            ("How long does it take to get clients from LinkedIn?",
             "Plan on a full quarter of steady posting and outreach before you judge results. Owners who post weekly and comment consistently usually see conversations within the first month or two, but signed clients often take longer because B2B sales cycles are long. Track conversations and calls booked rather than likes, so you can see progress before the revenue shows up."),
            ("Should I post on LinkedIn as myself or as my company?",
             "Post mostly as yourself. Personal profiles usually reach far more people than a small company Page, and buyers want to know who they would work with. Keep the company Page complete and active with a weekly post, and reshare its posts from your profile. Encourage a few employees to share too, since their networks add reach for free."),
            ("What should I write in my LinkedIn headline as a business owner?",
             "Say who you help and what you help them with, then add your role. For example, IT support for medical practices in The Woodlands and Houston, Owner at your company name. You have 220 characters. Skip vague words like passionate or results-driven, and include the industry and area your buyers would search for."),
            ("Can I get in trouble for sending too many LinkedIn connection requests?",
             "Yes. LinkedIn limits weekly invitations, reported by outreach tools as roughly 100 per rolling week, and it can restrict accounts that send many requests people ignore or mark as unknown. Automation tools that send invites for you break LinkedIn’s user agreement. Twenty to thirty targeted, personal requests a week is safer and usually works better."),
        ],
        "figures": {
            "map": {
                "type": "map",
                "title": "Where Houston’s B2B buyers work",
                "sub": "Office clusters worth targeting by location in your LinkedIn searches",
                "highlight": ["The Woodlands", "Memorial", "Galleria", "Sugar Land", "Clear Lake", "Katy", "Spring"],
                "alt": "Map of Greater Houston B2B office clusters for LinkedIn prospecting, from The Woodlands to the Energy Corridor, Galleria and Clear Lake",
                "caption": "LinkedIn’s location filter is metro-wide. Use company names and job titles to narrow to the clusters you actually serve.",
            },
            "limits": {
                "type": "stats",
                "title": "LinkedIn profile and post limits",
                "stats": [["220", "characters in your headline"], ["2,600", "characters in your About section"], ["3,000", "characters in a post"], ["120", "characters in a company Page tagline"]],
                "note": "Source: AuthoredUp LinkedIn character limit guide, updated Nov. 2026",
                "alt": "LinkedIn character limits for headlines, About sections, posts and Page taglines for Houston and The Woodlands business owners",
                "caption": "Only the first lines of the About and of each post show before “see more,” so the real limit is much shorter.",
            },
            "profile": {
                "type": "checklist",
                "title": "Profile fixes for week one",
                "sub": "Do these before you post or send a single request",
                "items": ["Headline says who you help and where", "About opens with your client and their problem", "Featured: one post, one case study, contact link", "Recent headshot and a banner that states what you do", "Current role describes the business and service area", "Services filled in so the proposal button appears", "Custom profile URL with your name", "Contact info includes your website with UTM tags"],
                "alt": "Checklist of LinkedIn profile fixes for business owners in Houston and The Woodlands before starting outreach",
                "caption": "Every comment you leave sends people here. Fix it first or the rest of the routine leaks.",
            },
            "pagevsprofile": {
                "type": "compare", "neutral": True,
                "title": "Company Page vs. your own profile",
                "left": {"title": "Company Page", "items": ["Credibility when people check you out", "Home for job posts and team links", "Needed if you ever run ads", "Slow follower growth for small firms", "Post weekly, then move on"]},
                "right": {"title": "Your personal profile", "items": ["Where most organic reach comes from", "Can comment and connect as a person", "Buyers want to know who they hire", "Builds trust one conversation at a time", "Where most of your two hours go"]},
                "alt": "Comparison of a LinkedIn company page and a personal profile for small business owners in Houston and The Woodlands",
                "caption": "Build both. Spend your time on the right-hand column.",
            },
            "boost": {
                "type": "bars",
                "title": "What LinkedIn says lifts Page results",
                "sub": "Multiplier vs. a baseline, from LinkedIn’s own guidance",
                "items": [["Live video, engagement", 24, "24x"], ["Video, engagement", 5, "5x"], ["Images, comment rate", 2, "2x"], ["Posting weekly, engagement", 2, "2x"], ["Complete Page, weekly views", 1.3, "+30%"]],
                "highlight": [1],
                "note": "Source: LinkedIn Pages best practices",
                "alt": "Bar chart of LinkedIn's engagement multipliers for video, images and weekly posting for Houston and The Woodlands businesses",
                "caption": "Live is the headline number, but a plain phone video is the one most owners can do every week.",
            },
            "week": {
                "type": "steps",
                "title": "A two-hour LinkedIn week",
                "sub": "For a Houston B2B or professional services owner",
                "steps": [["Monday", "Draft one post from a question a client asked last week."], ["Tuesday", "Publish in the morning; answer every comment for 15 minutes."], ["Wednesday", "Leave real comments on posts from 8 to 10 buyers or referrers."], ["Thursday", "Send 20 to 30 personal connection requests and follow-ups."], ["Friday", "Log connections, conversations and calls booked."]],
                "alt": "Weekly LinkedIn posting and outreach routine for business owners in Houston and The Woodlands",
                "caption": "Same days every week. The habit matters more than the content calendar.",
            },
            "pipeline": {
                "type": "funnel",
                "title": "One quarter of outreach",
                "stages": [["Requests sent", "300"], ["Accepted", "150"], ["Real conversations", "25"], ["Calls booked", "8"], ["New clients", "2"]],
                "note": "Illustrative example",
                "alt": "Funnel showing LinkedIn outreach from connection requests to new clients for a Houston or The Woodlands service business",
                "caption": "Your rates will differ. The point is to measure each step so you know which one is stuck.",
            },
        },
    },
    # ------------------------------------------------------------------ post 2: YouTube for small business
    {
        "slug": "youtube-for-small-business",
        "title": "YouTube for Small Business: Is It Worth It, and What Should You Post?",
        "seo_title": "YouTube for Small Business: Is It Worth It?",
        "desc": "Is YouTube worth it for a Houston or The Woodlands small business? Our verdict, video ideas by industry, Shorts vs. long-form and channel setup basics.",
        "category": "Social media",
        "icons": ["YouTube", "Google", "Google Business Profile"],
        "art": "b1",
        "hero": "play",
        "hero_alt": "Illustration of a play button for YouTube marketing by small businesses in Houston and The Woodlands",
        "related": ["youtube-ads-cost-local-business-houston", "video-production-cost-houston", "social-media-content-ideas-for-small-business"],
        "sections": [
            (None, f"""<p><b>Our verdict:</b> YouTube is worth it for a small business when customers research before they buy and the job is expensive enough that a few new clients pay for the time. Think remodelers, med spas, dentists, HVAC, lawyers, financial advisors. Post answers to the questions customers already ask. For a coffee shop, it’s usually not worth the effort.</p>
<p>That’s the honest version. YouTube rarely makes a small business famous. What it does well is quieter: it answers a buyer’s question at 10 p.m., shows your face and your work before they call, and keeps doing it for years. A good video about “how much does a pool resurface cost in Katy” can bring in calls long after you’ve forgotten filming it.</p>
<p>This post covers who should bother, an idea bank by industry, when to use Shorts vs. long-form, and the channel setup that gets you the features you need. It’s about organic YouTube. If you want to pay for views, our guide to {L('/blog/youtube-ads-cost-local-business-houston/', 'YouTube ads cost for Houston businesses')} covers that, and if you’re pricing a crew, see {L('/blog/video-production-cost-houston/', 'video production cost in Houston')}.</p>
<!--fig:verdict-->"""),

            ("Is YouTube worth it for a small business? A quick test", f"""<p>Answer these four questions honestly.</p>
<ol>
<li><b>Do customers search before they buy?</b> If people Google “how long does a roof replacement take” or “is Invisalign worth it,” there’s a video audience. If they walk in because they’re hungry, there isn’t much of one.</li>
<li><b>Is a new customer worth more than a few hundred dollars?</b> A video takes real time. One extra kitchen remodel a year pays for a lot of filming. One extra latte doesn’t.</li>
<li><b>Can someone on your team talk on camera for two minutes?</b> It doesn’t have to be you. It does have to be someone who knows the work and doesn’t freeze up.</li>
<li><b>Can you commit to two videos a month for six months?</b> Channels that post four videos and stop rarely get anywhere.</li>
</ol>
<p>Three or four yeses: start a channel. One or two: film short clips for your website, Google Business Profile and social accounts, and skip the channel strategy for now. Zero: put the time into reviews and photos.</p>
<!--fig:fit-->"""),

            ("What should a small business post on YouTube? An idea bank by industry", f"""<p>The best topics are questions you answer on the phone every week. Write down every question customers ask for two weeks and you’ll have a year of videos. To get you started, here’s what we’d film first in a few Houston-area industries.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Industry</th><th>Long-form ideas (5-12 min)</th><th>Shorts ideas (under 3 min)</th></tr></thead>
<tbody>
<tr><td>HVAC and plumbing</td><td>“Repair or replace? How we decide on a 12-year-old AC in Houston heat”; “What a maintenance visit actually includes”</td><td>Filter change in 40 seconds; what a frozen coil looks like; freeze prep for exposed pipes</td></tr>
<tr><td>Remodeling and roofing</td><td>Full kitchen walkthrough in Kingwood with costs explained; “What hail damage looks like after a Cypress storm”</td><td>Before and after reveal; one material compared side by side</td></tr>
<tr><td>Dental and medical</td><td>“What happens at your first visit”; procedure explainer with the doctor</td><td>Myth vs. fact; a 60-second answer to one common question</td></tr>
<tr><td>Med spa and aesthetics</td><td>Treatment explainer with realistic expectations and recovery time</td><td>Provider answering one question; a tour of the treatment room</td></tr>
<tr><td>Law firms</td><td>“What to do after a crash on I-45”; “How probate works in Texas, step by step”</td><td>One legal myth per clip; what to bring to a consultation</td></tr>
<tr><td>Real estate</td><td>Neighborhood tours: The Woodlands villages, Tomball, Magnolia, Sugar Land</td><td>One home feature; “What $500K buys in Spring right now”</td></tr>
<tr><td>Accounting and financial</td><td>Year-end tax moves for small business owners; how an S-corp election works</td><td>One deadline reminder; one common mistake</td></tr>
<tr><td>Fitness and wellness</td><td>Full beginner class or program walkthrough</td><td>Form tip; member story (with written permission)</td></tr>
</tbody></table></div>
<p>Notice how many of these mention a place. Local terms in titles and descriptions help the right viewers find you, and they make the video useful to someone in Spring or Conroe instead of someone in Ohio. Keep the claims honest. Medical, legal and financial videos should stay educational and stick to what you can back up, and anything with prices should say when it was filmed.</p>
<p>For more topic ideas that work across platforms, see our list of {L('/blog/social-media-content-ideas-for-small-business/', 'social media content ideas for small businesses')}.</p>"""),

            ("YouTube Shorts vs. long-form videos for a small business", f"""<p>Use both, for different jobs. Shorts reach new people quickly; long-form videos convert people who are already shopping.</p>
<p>Shorts can now run up to three minutes, per {SRC['ytblog']}. A video counts as a Short if it’s vertical or square and three minutes or less; wider videos stay long-form, per {SRC['ytshorts']}. One catch worth knowing: a Short over one minute with an active Content ID claim is blocked worldwide, so use royalty-free music from the YouTube Audio Library or none at all on anything over a minute.</p>
<!--fig:formats-->
<p>In practice, a small business gets the most from long-form videos that answer specific buying questions, because those show up in YouTube and Google search for months. Shorts are the trailer. They’re cheap to make, they reach people who don’t know you yet, and the best ones send viewers to the related long video. Clickable links in long-form descriptions require advanced features, per {SRC['ytfeat']}, so set that up before you rely on description links.</p>
<p>A rough split we like for a new channel: every long video gets two or three Shorts cut from it, and each Short’s title or pinned comment points to the full answer. That way Shorts feed the long videos instead of competing with them for your time.</p>
<p>Don’t chase trends unless they fit. A roofer dancing to a trending sound may get views from teenagers in another state. A roofer showing what a failed flashing looks like gets fewer views from people who might hire them.</p>"""),

            ("Film once, publish four times", f"""<p>The cheapest way to keep a channel going is to film one longer video and cut it into pieces. A typical monthly shoot for a Houston service business might look like this.</p>
<!--fig:workflow-->
<p>The same clips work on Instagram Reels, Facebook, TikTok and your Google Business Profile. Google’s video verification process uses video too, which we covered in our post on {L('/blog/google-business-profile-video-verification/', 'Google Business Profile video verification')}. Embed the long version on the matching service page of your website, where it helps visitors decide.</p>
<p>Equipment doesn’t need to be fancy. A recent phone, a $20-$40 clip-on microphone and daylight are enough for most videos. Sound matters more than picture: people will watch a slightly soft video but click away from bad audio. Film in the morning in summer; a Houston job site at 3 p.m. in August is hard on people and phones. When you’re ready for a produced brand video, that’s a different budget, and our {L('/blog/video-production-cost-houston/', 'video production cost guide')} has the ranges.</p>"""),

            ("Channel setup basics: getting the features you need", f"""<p>A new channel starts with standard features: you can upload videos and Shorts, make playlists and use the Posts tab. That’s not enough for a business, per {SRC['ytfeat']}.</p>
<p><b>Verify your phone number</b> to turn on intermediate features: videos longer than 15 minutes, custom thumbnails, live streaming from a computer and custom playlist covers. Do this on day one. Custom thumbnails alone are worth it.</p>
<p><b>Advanced features</b> open up through channel history or by verifying with an ID or a short video. They include clickable links in long-form descriptions, posts and channel details, pinned comments, chapters and thumbnail A/B testing, per {SRC['ytfeat']}. Pinned comments and description links are how you send viewers to your website, so they matter.</p>
<!--fig:setup-->
<p>Create the channel from a company Google account, not an employee’s personal Gmail. Ownership matters more than it sounds: per {SRC['ytperm']}, the Owner role can’t be transferred to other users, and only the Owner can delete the channel or link a Google Ads account. Give your marketing person or agency the Manager or Editor role instead of a password. An Editor can upload and publish but can’t manage permissions or delete the channel, which is usually the right level for an outside editor.</p>
<p>Write the channel description for a person deciding whether to call you: what you do, which towns you serve (Houston, The Woodlands, Spring, Conroe, Katy, wherever it’s true) and how to reach you. Add your website and phone to the channel details. Organize videos into playlists by service so a viewer who finishes one video finds the next.</p>"""),

            ("Houston-specific videos that outperform generic ones", f"""<p>The national how-to channels already own “how to change an air filter.” You won’t beat them, and you don’t need to. What they can’t make is a video about your market. That’s the gap a Houston or The Woodlands business can fill.</p>
<!--fig:map-->
<p><b>Weather timing.</b> Houston’s seasons are predictable enough to plan around. Hurricane season runs June 1 to Nov. 30, with the peak from mid-September through October, per {SRC['noaa']}. A roofer or tree service should publish the “what to check after a storm” video in May, not the week a storm is in the Gulf. An HVAC company’s best months for “why is my AC blowing warm air” are June through August. Plumbers should have a freeze-prep video live before the first cold front in December, so it’s already ranking when the forecast turns.</p>
<p><b>Neighborhood specifics.</b> Homes in older parts of Kingwood and Spring have different problems from new builds in Cypress, Magnolia or the newer Woodlands villages. A remodeler can make a video on updating a 1980s Kingwood kitchen that a national channel never would. A real estate agent can tour a different village of The Woodlands every month. A pool builder can explain why clay soil in Katy and Fulshear matters for a pool shell.</p>
<p><b>Local rules and process.</b> Permits, HOA approvals, Texas-specific legal steps and Harris or Montgomery County processes are exactly what people search for and rarely find explained on video. Keep these accurate and dated, and say plainly when someone should call a professional.</p>
<p><b>Titles that match searches.</b> Put the question first and the place second: “Repair or Replace Your AC? A Houston HVAC Tech Explains (2027)” reads better than “Episode 14.” Write the description like a short article: two lines on what the video covers, a few timestamps, your service area and a tracked link.</p>"""),

            ("How YouTube turns into leads", f"""<p>Views don’t pay the bills. A few small habits make sure the right viewers become calls.</p>
<!--fig:path-->
<p>Say what to do next in the video itself, once, near the end: “If your system is over 12 years old and you’re in the north Houston area, call us for a second opinion.” Put the same thing in the first two lines of the description with a tracked link (utm_source=youtube&amp;utm_medium=organic). Pin a comment with the link. Send the link to a matching service page, not your homepage; our post on {L('/blog/landing-pages-101/', 'landing pages')} explains why.</p>
<p>Ask new customers where they found you. YouTube often shows up as “I saw your videos” even when the click came through Google. That’s fine. It means the videos did their job before the call.</p>
<p>Use real customers carefully. A happy client on camera is the strongest video you can make, but get written permission, and don’t script their words. Our piece on {L('/blog/ugc-vs-influencers-creator-content/', 'UGC vs. influencers')} covers how to get usable footage from customers and creators.</p>"""),

            ("What we’d expect in the first six months", f"""<p>Expect slow. Most small business channels get modest views for months, and that’s normal. You aren’t trying to reach everyone; you’re trying to reach the few hundred people in Greater Houston who are about to buy what you sell.</p>
<p>Judge the channel on the calls it produces, booked consultations and comments like “I watched your video on…”. Look in YouTube Studio for search terms that brought people in, and make more videos on the ones that work. After six months of steady posting, you’ll know whether to keep going, change topics or put the effort elsewhere.</p>
<p>If you’ve decided YouTube is worth it but don’t have time to plan topics, film and edit, our {L('/services/creative-branding/', 'creative team')} does this for Houston and The Woodlands businesses. Tell us what your customers ask most and what a new client is worth, and a senior strategist will map out the first six months of videos; <a href="/contact/">get in touch</a> when you’re ready.</p>"""),
        ],
        "faq": [
            ("How often should a small business post on YouTube?",
             "Two long-form videos a month plus a few Shorts cut from them is a pace most small businesses can keep. Consistency matters more than volume, because channels that post a handful of videos and stop rarely build an audience. Film several videos in one session so a busy month doesn't break the schedule, and keep a list of customer questions to draw topics from."),
            ("Do I need professional equipment to start a YouTube channel for my business?",
             "No. A recent smartphone, an inexpensive clip-on microphone and natural light are enough for most business videos. Clear audio matters more than perfect picture, since viewers leave quickly when they can't hear. Spend money on professional production later for a brand video or a homepage video, once you know which topics your customers respond to."),
            ("How long should YouTube Shorts be for a business?",
             "Shorts can run up to three minutes, but most business Shorts work best between 20 and 60 seconds, focused on one tip or one before-and-after. Keep music royalty-free, because a Short over one minute with an active Content ID claim is blocked. Use Shorts to reach new viewers and point them to a longer video or your website."),
            ("Can YouTube videos help my business show up on Google?",
             "Often, yes. Google shows video results for many how-to and cost questions, and a well-titled YouTube video can appear there alongside websites. Embedding the same video on a matching service page also gives visitors a reason to stay. Use clear titles with the question and the area you serve, and write a useful description rather than a list of keywords."),
            ("Should my business YouTube channel be under my personal Gmail?",
             "No. Create the channel from a company Google account, then give team members and agencies their own access through channel permissions, such as the Manager or Editor role. If a channel lives under a former employee's personal account, getting it back can be slow or impossible. Keep the owner login with the business, and review who has access once or twice a year."),
        ],
        "figures": {
            "verdict": {
                "type": "stats",
                "title": "YouTube numbers to know before you start",
                "stats": [["3 min", "maximum length of a Short"], ["15 min", "longest upload before phone verification"], ["1 min", "length after which a claimed Short is blocked"], ["2/mo", "long videos we suggest as a starting pace"]],
                "note": "Sources: YouTube Help; posting pace is our recommendation",
                "alt": "Key YouTube limits for small businesses in Houston and The Woodlands: Shorts length, verification and posting pace",
                "caption": "The first three are YouTube’s rules. The last is ours, and it’s the one that decides whether a channel works.",
            },
            "fit": {
                "type": "columns",
                "title": "Who gets the most from organic YouTube",
                "sub": "Our rough fit score by business type, 0-100",
                "labels": ["Remodeling", "Med spa", "Law firm", "HVAC", "Dental", "Coffee shop"],
                "values": [90, 85, 80, 75, 75, 20],
                "highlight": [0],
                "y_label": "Fit",
                "note": "Illustrative example, based on research-heavy purchases and job value",
                "alt": "Column chart of YouTube fit by small business type in Houston and The Woodlands, from remodeling to coffee shops",
                "caption": "Big ticket plus lots of questions before the purchase is the sweet spot.",
            },
            "formats": {
                "type": "compare", "neutral": True,
                "title": "Shorts vs. long-form for a business",
                "left": {"title": "Shorts (up to 3 min)", "items": ["Reach people who don’t know you", "Vertical or square, quick to film", "One tip or one reveal per clip", "Short shelf life in the feed", "Music claims block clips over 1 min"]},
                "right": {"title": "Long-form (5-12 min)", "items": ["Answer a specific buying question", "Found in YouTube and Google search", "Shows expertise and your face", "Keeps bringing calls for years", "Embed on matching service pages"]},
                "alt": "Comparison of YouTube Shorts and long-form videos for small businesses in Houston and The Woodlands",
                "caption": "Shorts get attention. Long-form gets the call. Most channels need both.",
            },
            "workflow": {
                "type": "steps",
                "title": "One shoot, a month of video",
                "sub": "A simple monthly routine for a service business",
                "steps": [["Pick 2 questions", "From the calls and emails you got this month."], ["Film for 90 minutes", "Two long answers, plus B-roll on a job site."], ["Edit the long videos", "Titles with the question and the area you serve."], ["Cut 4-6 Shorts", "One tip or one reveal each, vertical."], ["Post everywhere", "YouTube, Reels, Facebook, your Business Profile."], ["Embed and link", "Long video on the matching service page."]],
                "alt": "Monthly YouTube filming and publishing workflow for small businesses in Houston and The Woodlands",
                "caption": "Batching the filming is what keeps a channel alive through busy season.",
            },
            "setup": {
                "type": "checklist",
                "title": "Channel setup, day one",
                "sub": "Before your first upload",
                "items": ["Create the channel from a company Google account", "Verify the phone number for intermediate features", "Upload a profile image and banner that say what you do", "Write a description with your services and towns served", "Add website, phone and business email to channel details", "Create playlists by service", "Add teammates with channel permissions, not a shared password", "Qualify for advanced features to get links and pinned comments"],
                "alt": "Checklist for setting up a YouTube channel for a small business in Houston or The Woodlands",
                "caption": f"Feature tiers from {SRC['ytfeat']}.",
            },
            "path": {
                "type": "funnel",
                "title": "From viewer to customer",
                "stages": [["Finds a video in search", "1,000"], ["Watches past halfway", "400"], ["Clicks to your site", "30"], ["Calls or fills a form", "6"], ["Becomes a customer", "2"]],
                "note": "Illustrative example",
                "alt": "Funnel showing how YouTube viewers become customers for a Houston or The Woodlands small business",
                "caption": "Small numbers. For a remodeler or a law firm, two customers a month from free video is a lot.",
            },
            "map": {
                "type": "map",
                "title": "Put real places in your titles",
                "sub": "Towns and areas buyers type into YouTube and Google",
                "highlight": ["The Woodlands", "Spring", "Conroe", "Katy", "Cypress", "Kingwood", "Sugar Land"],
                "alt": "Map of Houston-area towns to use in YouTube video titles for local small businesses, centered on The Woodlands",
                "caption": "Only name the areas you actually serve. A Katy video from a Conroe company sets up a bad phone call.",
            },
        },
    },
    # ------------------------------------------------------------------ post 3: Google Ads vs. Facebook Ads
    {
        "slug": "google-ads-vs-facebook-ads",
        "title": "Google Ads vs. Facebook Ads: Which Is Better for Your Business?",
        "seo_title": "Google Ads vs. Facebook Ads: Which Is Better?",
        "desc": "Google Ads vs. Facebook Ads, scored on intent, cost, targeting and creative, with 2026 benchmarks and which to start with for your Houston-area business.",
        "category": "Paid ads",
        "icons": ["Google Ads", "Meta", "Facebook"],
        "art": "b2",
        "hero": "scale",
        "hero_alt": "Illustration of a balance scale weighing Google Ads against Facebook Ads for Houston and The Woodlands businesses",
        "related": ["facebook-instagram-ads-local-businesses", "small-business-guide-google-ads-2026", "google-ads-cost-per-click-houston-benchmarks"],
        "sections": [
            (None, f"""<p>$66.69 vs. $27.39. That’s the median cost per lead on Google search ads vs. Facebook lead campaigns in the 2026 benchmark reports from WordStream and LocaliQ. On that number alone, Facebook wins easily. It’s also the most misleading number in this post, and we’ll explain why.</p>
<p><b>The short answer:</b> Google Ads is usually better when people already search for what you sell, like emergency repairs, legal help or a dentist near them, because you pay to show up at the moment of need. Facebook Ads is usually better when people don’t search for it yet, like a new restaurant, an event, a med spa offer or a product they’d buy on impulse. Most local service businesses should start with Google; most businesses that sell with pictures should start with Facebook.</p>
<!--fig:numbers-->
<p>Below is a head-to-head scorecard on intent, cost, targeting and creative, followed by a “start with” recommendation by business type. If you’re new to paid ads, our explainer on {L('/blog/what-is-ppc-pay-per-click-advertising/', 'what PPC is')} covers the basics first.</p>"""),

            ("The scorecard", f"""<p>Here’s how the two platforms compare for a typical Houston or The Woodlands small business. “Wins” means “usually better for most local businesses,” not always.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Category</th><th>Google Ads (search)</th><th>Facebook and Instagram (Meta)</th><th>Usually wins</th></tr></thead>
<tbody>
<tr><td>Buyer intent</td><td>High: the person typed what they want</td><td>Low to medium: the person was scrolling</td><td>Google</td></tr>
<tr><td>Cost per click</td><td>$5.42 median</td><td>$0.60 traffic, $1.80 lead campaigns</td><td>Facebook</td></tr>
<tr><td>Cost per lead</td><td>$66.69 median</td><td>$27.39 median (lead campaigns)</td><td>Facebook, on paper</td></tr>
<tr><td>Lead quality</td><td>Usually higher; they asked for you</td><td>Mixed; instant forms invite casual sign-ups</td><td>Google</td></tr>
<tr><td>Targeting</td><td>Keywords plus location, schedule, device</td><td>Location, interests, behaviors, lookalikes, your lists</td><td>Depends on the job</td></tr>
<tr><td>Creative needs</td><td>Text ads, a good landing page</td><td>Photos and video, refreshed often</td><td>Google is easier</td></tr>
<tr><td>Demand creation</td><td>Can’t create searches that don’t exist</td><td>Can put a new offer in front of people</td><td>Facebook</td></tr>
<tr><td>Speed to first lead</td><td>Fast if people search for it</td><td>Fast with a strong offer</td><td>Tie</td></tr>
</tbody></table></div>
<p>Benchmarks from {SRC['gbench']} (13,474 U.S. search campaigns, April 2025 to March 2026) and {SRC['fbench']} (U.S. traffic and lead campaigns, April 2025 to June 2026). Both use medians.</p>"""),

            ("Round 1: intent", f"""<p>This is the biggest difference and the one that decides most cases.</p>
<p>On Google, someone in Spring types “water heater leaking” at 7 a.m. They need a plumber today. Your ad appears, they tap call, and you have a job. You didn’t persuade anyone of anything; you just showed up.</p>
<p>On Facebook, nobody is looking for a plumber. They’re looking at their cousin’s vacation photos. Your ad has to interrupt, interest and convince, all in a thumb’s scroll. That’s harder, and it’s why a Facebook lead often needs more follow-up before it turns into a sale.</p>
<!--fig:intent-->
<p>But intent cuts the other way, too. If nobody searches for what you sell, Google has nothing to show you against. A new cryotherapy studio in The Woodlands, a Tex-Mex restaurant opening in Tomball, a holiday market or a new class at a Katy gym all have tiny search volume. Facebook and Instagram can put them in front of thousands of nearby people who would be interested but would never think to search.</p>
<p>Our rule of thumb: if customers find you in a hurry, start with Google. If customers discover you, start with Meta.</p>"""),

            ("Round 2: cost. Is Facebook cheaper than Google Ads?", f"""<p>Per click and per lead, yes, by a lot. The 2026 medians from WordStream and LocaliQ:</p>
<ul>
<li>Google search: 6.64% click-through rate, $5.42 per click, 8.18% conversion rate, $66.69 per lead, per {SRC['gbench']}.</li>
<li>Facebook lead campaigns: 2.70% click-through rate, $1.80 per click, 8.54% conversion rate, $27.39 per lead. Traffic campaigns averaged $0.60 per click, per {SRC['fbench']}.</li>
</ul>
<p>The industry numbers show the same pattern. Home and home improvement ran $90.92 per lead on Google and $42.95 on Facebook lead campaigns. On Google, attorneys and legal services averaged $131.63 per lead, business services $93.69, dentists $72.97 and physicians and surgeons $40.04.</p>
<!--fig:cpl-->
<p>So why did we call the cheaper number misleading? Because a lead isn’t a customer. A Google lead from someone who searched “AC repair Conroe” and called you is often ready to book. A Facebook lead from an instant form may be someone who tapped through without reading, typed a wrong number or forgot they did it by the time you call. In accounts we’ve managed, it’s common for Facebook leads to close at a noticeably lower rate than search leads, which can erase the price gap. Our post on {L('/blog/facebook-lead-ads-bad-leads-fix-quality/', 'fixing bad Facebook lead quality')} covers how to narrow that gap.</p>
<p>Compare cost per customer, not cost per lead. That means tracking each lead from form or call to closed job, which most small businesses don’t do. Our guide on {L('/blog/track-form-submissions-phone-calls-ga4-google-ads/', 'tracking form submissions and phone calls')} walks through the setup, and {L('/blog/understanding-cost-per-lead/', 'understanding cost per lead')} explains the math.</p>
<!--fig:rates-->
<p>Houston note: competitive local categories, like personal injury, roofing after a hailstorm and HVAC in July, often run above national medians on Google. Our {L('/blog/google-ads-cost-per-click-houston-benchmarks/', 'Houston Google Ads cost-per-click benchmarks')} post breaks that down.</p>"""),

            ("Round 3: targeting", f"""<p>Google targets what people say. Meta targets who people are and what they do.</p>
<p>With Google search, your targeting is mostly the keyword list. A roofer might bid on “roof repair The Woodlands,” “roof leak repair near me” and “hail damage roof inspection,” and add negative keywords like “jobs,” “DIY,” “shingles for sale” and “salary” to keep the wrong searchers out. Location settings matter: Google’s default, Presence or Interest, also reaches people who have shown interest in your area, per {SRC['gloc']}. For most local service businesses, we switch it to Presence, which reaches people located or regularly located in your area, so a person in Dallas researching Houston roofers doesn’t eat your budget.</p>
<p>With Meta, you choose an area and then let the algorithm find people, with optional interests, customer lists and lookalike audiences. It’s powerful for reaching, say, homeowners within 10 miles of your Cypress showroom. Some businesses get less of that power. Housing, employment and credit ads fall under Meta’s Special Ad Categories, which fix the age range at 18 to 65+, remove gender and ZIP code targeting, require a minimum radius around locations and turn off lookalike audiences, per {SRC['metasac']}. Meta also added a financial products and services category for U.S. advertisers. Real estate agents, mortgage lenders, recruiters and some financial advisors should expect broader, less precise audiences on Facebook.</p>
<!--fig:map-->"""),

            ("Round 4: creative", f"""<p>Google search ads are text. You write headlines and descriptions, and Google mixes them. A good one for a Woodlands HVAC company might read:</p>
<blockquote>AC Repair in The Woodlands | Same-Day Service Available<br>Licensed techs. Upfront pricing before we start. Call now or book online in 60 seconds.</blockquote>
<p>What makes or breaks Google is the landing page and the follow-up, not the ad. If the page loads slowly, buries the phone number or sends everyone to the homepage, you pay for clicks that leave. Our post on {L('/blog/google-ads-not-converting-clicks-no-calls/', 'Google Ads clicks that don’t turn into calls')} covers the usual causes.</p>
<p>Facebook and Instagram run on pictures and video. The ad is the product. You need a steady supply of images and short vertical videos, and they wear out: the same ad shown to the same local audience for weeks will see results slide. A small business on Meta should plan for new creative every few weeks. Phone video works. Real photos of your team, your work and your customers (with permission) usually beat stock.</p>
<p>A first Facebook ad for a Sugar Land med spa might be a 15-second video of the provider saying: “Most people who come in for their first Botox appointment ask us the same three questions. Here are the answers.” Then the offer and a button. It educates, it shows a face, and it doesn’t look like an ad.</p>
<!--fig:creative-->"""),

            ("Which should I start with? Our recommendation by business type", f"""<p>If you have budget for one platform, pick by how customers find you. Here’s where we’d start in most cases.</p>
<p><b>Start with Google Ads:</b> plumbers, electricians, HVAC, roofing, garage door and appliance repair, pest control, locksmiths, towing, personal injury and family law, dentists and urgent care, accountants at tax time, B2B services with clear search terms. Home service businesses should also compare Local Services Ads; see our post on {L('/blog/local-services-ads-vs-google-ads-home-services/', 'Local Services Ads vs. Google Ads')}.</p>
<p><b>Start with Facebook and Instagram:</b> restaurants and bars, boutiques and ecommerce, med spas and salons with clear offers, fitness studios, events and entertainment, new businesses that nobody knows to search for yet, and real estate listings (within the Special Ad Category rules). Our guide to {L('/blog/facebook-instagram-ads-local-businesses/', 'Facebook and Instagram ads for local businesses')} covers setup.</p>
<p><b>Either, depending on the offer:</b> remodelers, landscapers, pool builders, chiropractors, gyms, home health and senior care. These have some search demand and benefit from visual proof. Start where your best offer fits, then add the other.</p>
<!--fig:decide-->
<p>Budget matters too. Google needs enough budget to get a meaningful number of clicks at Houston prices; with a $5 to $10 click, a very small budget buys only a handful of clicks a day. Facebook can produce something on a smaller budget, but only if the creative is good. Our post on {L('/blog/set-a-marketing-budget-small-business/', 'setting a marketing budget')} has a way to size it, and the {L('/blog/small-business-guide-google-ads-2026/', 'small business guide to Google Ads')} covers account setup.</p>"""),

            ("How to test Google vs. Facebook fairly", f"""<p>If you can’t decide and you have the budget, run a clean test instead of arguing about it. Most tests we see are rigged by accident: Google gets a polished landing page and Meta gets a boosted post, or one runs in March and the other in July.</p>
<p>Keep these the same on both sides: the offer, the service area, the dates and the person who follows up. Give each platform the same monthly budget, and run for at least eight weeks so you get past the learning period and a few slow weeks. Send Google clicks to a service page and Meta leads to either the same page or an instant form with one qualifying question (“What’s your ZIP code?” or “When do you need this done?”). The question costs you some volume and saves your sales team a lot of dead calls.</p>
<p>Then judge on three numbers, in this order: cost per customer, average job value and the share of leads you could reach at all. Picture a Pearland remodeler whose Facebook leads cost half as much, but only one in four answers the phone and the jobs are smaller. That remodeler’s cheaper leads may be the more expensive customers. The reverse happens too, and that’s why the test is worth running.</p>
<p>Write down what you learned. Next spring, when someone pitches you on the other platform, you’ll have your own numbers instead of a national average.</p>"""),

            ("When to run both", f"""<p>Most businesses that grow past one platform end up using both, because they do different jobs. Google catches people who are ready now. Meta builds familiarity with people who will be ready later, and retargets people who visited your site without calling.</p>
<p>A typical combination for a Houston service business: Google search for the money keywords, plus a small Meta budget showing reviews, before-and-after photos and team videos to people in your service area and past site visitors. When someone later searches, they recognize your name, and that tends to help clicks and calls. Add the second platform once the first is tracked and profitable, not before. Two half-funded platforms usually do worse than one funded properly.</p>
<p>Before spending on either, make sure calls and forms are tracked as conversions, someone answers the phone during ad hours and leads get a reply within minutes. If those aren’t in place, neither platform will look good.</p>
<p>We run both sides every day through our {L('/services/search-marketing/', 'search marketing')} and {L('/services/paid-social-advertising/', 'paid social')} teams. If you’re torn between Google and Facebook and want a straight recommendation for your business and budget, <a href="/contact/">get in touch</a>; tell us what you sell, where your customers are and what a new customer is worth, and a senior strategist will lay out where we’d put the first dollar.</p>"""),
        ],
        "faq": [
            ("Is Google Ads or Facebook Ads better for a small local business?",
             "For businesses people search for when they need them, such as plumbers, lawyers, dentists and HVAC companies, Google Ads usually produces better leads because it reaches people at the moment of need. For businesses people discover, such as restaurants, boutiques, events and med spa offers, Facebook and Instagram usually work better. Many local businesses eventually use both for different jobs."),
            ("Why are Facebook leads cheaper than Google leads?",
             "Facebook reaches people who were not looking for you, and its instant lead forms make it very easy to submit details without leaving the app. That lowers the cost per lead, with a 2026 median of $27.39 compared with $66.69 on Google search. It also means more low-intent and unreachable leads, so compare the cost per paying customer before deciding which platform is cheaper."),
            ("How much should I spend on Google Ads vs Facebook Ads to start?",
             "Start with one platform and fund it well enough to learn. With Google search clicks often costing $5 to $10 in Houston, a very small daily budget buys only a few clicks. Facebook can show results on less, if the creative and offer are strong. Run the first platform for at least a couple of months with tracking in place before adding the second."),
            ("Can I run Facebook ads for real estate or job postings?",
             "Yes, but they fall under Meta’s Special Ad Categories for housing and employment. Those ads cannot target by age, gender or ZIP code, must use a minimum radius around locations and cannot use lookalike audiences. Credit and financial products ads have similar limits in the U.S. Expect broader audiences and plan your creative to attract the right people on its own."),
            ("Should I use Google Ads and Facebook Ads at the same time?",
             "Once one platform is tracked and profitable, adding the other often helps. Google captures people ready to buy, and Facebook and Instagram build familiarity and retarget people who visited your site. Running both on a small budget from day one usually spreads money too thin to learn anything, so start with the platform that fits how your customers find you."),
        ],
        "figures": {
            "numbers": {
                "type": "stats",
                "title": "2026 medians, Google vs. Facebook",
                "stats": [["$5.42", "Google search cost per click"], ["$1.80", "Facebook lead campaign cost per click"], ["$66.69", "Google search cost per lead"], ["$27.39", "Facebook lead campaign cost per lead"]],
                "note": "Sources: WordStream and LocaliQ 2026 Google Ads and Facebook ads benchmarks",
                "alt": "2026 cost per click and cost per lead benchmarks for Google Ads vs. Facebook Ads, relevant to Houston and The Woodlands businesses",
                "caption": "National medians. Houston’s competitive categories often run higher on Google.",
            },
            "intent": {
                "type": "compare", "neutral": True,
                "title": "Two different moments",
                "left": {"title": "Facebook and Instagram", "items": ["Person is scrolling, not shopping", "Ad has to interrupt and convince", "Creates demand that didn’t exist", "Great for offers, events, new places", "Leads need more follow-up"]},
                "right": {"title": "Google search", "items": ["Person typed what they need", "Ad just has to show up and be clear", "Captures demand that already exists", "Great for urgent and high-value services", "Leads are often ready to book"]},
                "alt": "Comparison of user intent on Google Ads vs. Facebook Ads for small businesses in Houston and The Woodlands",
                "caption": "For most local service businesses, the right-hand moment is worth paying more for.",
            },
            "cpl": {
                "type": "bars",
                "title": "Cost per lead by industry",
                "sub": "2026 medians, Google search unless noted",
                "items": [["Attorneys and legal", 131.63, "$131.63"], ["Business services", 93.69, "$93.69"], ["Home improvement, Google", 90.92, "$90.92"], ["Dentists", 72.97, "$72.97"], ["All industries, Google", 66.69, "$66.69"], ["Home improvement, Facebook", 42.95, "$42.95"], ["Physicians and surgeons", 40.04, "$40.04"], ["All industries, Facebook", 27.39, "$27.39"]],
                "highlight": [2, 5],
                "note": "Sources: WordStream and LocaliQ 2026 benchmarks",
                "alt": "Bar chart of 2026 cost per lead by industry on Google Ads and Facebook Ads for Houston and The Woodlands businesses",
                "caption": "Home improvement leads cost about half as much on Facebook. Whether they close as often is the real question.",
            },
            "rates": {
                "type": "columns",
                "title": "Click and conversion rates",
                "sub": "2026 medians, percent",
                "labels": ["Google CTR", "Facebook CTR", "Google CVR", "Facebook CVR"],
                "values": [6.64, 2.70, 8.18, 8.54],
                "highlight": [0],
                "y_label": "Percent",
                "note": "Facebook figures are lead campaigns. Sources: WordStream and LocaliQ",
                "alt": "Column chart of click-through and conversion rates for Google Ads and Facebook lead ads, for Houston and The Woodlands advertisers",
                "caption": "Conversion rates are close. Facebook’s easy instant forms help its number, which is part of why quality varies.",
            },
            "map": {
                "type": "map",
                "title": "Targeting a service area",
                "sub": "Google: keywords inside a location. Meta: people inside a radius.",
                "highlight": ["The Woodlands", "Spring", "Conroe", "Tomball", "Magnolia", "Kingwood"],
                "alt": "Map of a north Houston service area around The Woodlands for Google Ads and Facebook Ads location targeting",
                "caption": "Draw the area you actually drive to. A tech stuck on I-45 at 5 p.m. defines your radius better than a round number.",
            },
            "creative": {
                "type": "checklist",
                "title": "What each platform needs from you",
                "sub": "Before launch and every month after",
                "items": ["Google: 10-15 headlines and 4 descriptions", "Google: a fast landing page for each service", "Google: keyword and negative keyword lists", "Google: call and form tracking working", "Meta: 3-5 images or short vertical videos", "Meta: a clear offer people can act on", "Meta: new creative every few weeks", "Both: someone who answers leads within minutes"],
                "alt": "Checklist of creative and setup needs for Google Ads and Facebook Ads for Houston and The Woodlands businesses",
                "caption": "Google asks for words and a good page. Meta asks for a steady supply of pictures.",
            },
            "decide": {
                "type": "steps",
                "title": "Where to put the first dollar",
                "sub": "A quick decision path",
                "steps": [["Do people search for it?", "If customers type what you sell into Google, start there."], ["Is it urgent?", "Emergency and same-week jobs: Google, no contest."], ["Does it sell with pictures?", "Food, fashion, spaces, results: Meta first."], ["Is it new to the area?", "No search demand yet: Meta builds it."], ["Special Ad Category?", "Housing, jobs, credit: expect broad Meta targeting."], ["Add the second", "Once the first is tracked and profitable."]],
                "alt": "Decision steps for choosing Google Ads or Facebook Ads first for a small business in Houston or The Woodlands",
                "caption": "Most businesses get a clear answer by step three.",
            },
        },
    },
]
