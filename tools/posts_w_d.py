"""Batch 23 (module w_d): three broad, beginner-level organic social media posts. A Q&A guide to social media
marketing for small businesses, an Instagram profile teardown with growth tips, and an idea bank of 60 post ideas.

Research, all three posts: Pew Research Center, "Americans' Social Media Use 2025" (Nov. 20, 2025; share of U.S.
adults who ever use YouTube 84%, Facebook 71%, Instagram 50%, TikTok 37%, WhatsApp 32%, Reddit 26%; about half visit
Facebook and YouTube daily); Buffer's Instagram frequency study (Aug. 2025; 2.1 million posts from about 102,000
accounts; 3-5 posts a week the "sweet spot"; reach per post about 12% higher at 3-5 posts, 18% at 6-9, 24% at 10+
versus 1-2); Buffer's State of Social Media Engagement 2026 (52M+ posts; Instagram engagement as a share of reach:
carousels 6.90%, single images 4.44%, Reels 3.31%; median engagement Facebook 5.6%, Instagram 5.46%, TikTok 4.5%);
Sprout Social Index 2025 press release (Glimpse survey Sept. 13-27, 2024; 73% of consumers will buy from a competitor
if a brand doesn't respond on social; a third think brands jumping on viral trends is embarrassing; about half say
original content makes brands stand out); FTC press release on the final consumer reviews rule (Aug. 2024; bans
buying or selling fake indicators of social media influence such as followers or views for a commercial purpose);
FTC's Disclosures 101 for social media influencers; Buffer's Meta Business Suite guide (free scheduling for Facebook
and Instagram; automated replies in the inbox); Google's Business Profile posts help page (Updates, Offers, Events;
scheduling and repeat options).

Research, Instagram post: Social Media Today on Instagram's five-hashtag limit (Dec. 18, 2025) and Adam Mosseri's
2025 comments that hashtags don't increase reach; Social Media Today on Mosseri's top three ranking signals (watch
time, likes, sends; Jan. 22, 2025); Instagram's "Finding success on reels in 2025" (Jan. 21, 2025; Reels up to 3
minutes for U.S. creators; trial reels; audio on photos and carousels); Meta's trial reels announcement (Dec. 2024;
shown to non-followers first, metrics after about 24 hours, optional auto-share based on the first 72 hours);
Instagram Ranking Explained (watermarked, low-resolution and already-posted reels made less visible); TechCrunch on
five links in bio (April 2023); Sprout Social on the 150-character bio limit; PetaPixel on the switch to a taller
rectangular profile grid (Jan. 2025).

Research, ideas post: Fox 26 on RODEOHOUSTON 2027 (March 2-21); Texas Comptroller publication 98-490 (back-to-school
sales tax holiday Aug. 6-8, 2027); NOAA (hurricane season June 1 to Nov. 30); Slowtwitch on IRONMAN's 2027 schedule
(IRONMAN Texas April 24, 2027); Texas Tribune on Hurricane Beryl outages. Timelines, time estimates and weekly mixes
are labeled as our experience or illustrative. We left out an exact collaborator count for Instagram collab posts
because sources disagreed.
"""

A = lambda url, name: f'<a href="{url}" target="_blank" rel="noopener">{name}</a>'  # noqa: E731

SRC = {
    "pew": A("https://www.pewresearch.org/internet/2025/11/20/americans-social-media-use-2025/", "Pew Research Center"),
    "bufreq": A("https://buffer.com/resources/how-often-to-post-on-instagram/", "Buffer’s study of 2 million Instagram posts"),
    "bufeng": A("https://buffer.com/resources/state-of-social-media-engagement-2026/", "Buffer’s 2026 engagement report"),
    "sprout": A("https://sproutsocial.com/insights/press/the-days-of-trend-chasing-are-over-new-research-from-sprout-social-reveals-a-third-of-consumers-think-jumping-on-viral-trends-is-embarrassing-for-brands/", "the 2025 Sprout Social Index"),
    "ftcfake": A("https://www.ftc.gov/news-events/news/press-releases/2024/08/federal-trade-commission-announces-final-rule-banning-fake-reviews-testimonials", "the FTC’s rule on fake reviews and fake influence"),
    "ftcdisc": A("https://www.ftc.gov/business-guidance/resources/disclosures-101-social-media-influencers", "the FTC’s disclosure guide"),
    "mbs": A("https://buffer.com/resources/how-to-use-meta-business-suite/", "Meta Business Suite"),
    "gbp": A("https://support.google.com/business/answer/7342169?hl=en", "Google’s Business Profile help page"),
    "hashtags": A("https://www.socialmediatoday.com/news/instagram-implements-new-limits-on-hashtag-use/808309/", "Social Media Today"),
    "signals": A("https://www.socialmediatoday.com/news/instagram-shares-algorithm-2025/738034/", "Adam Mosseri, head of Instagram"),
    "reels25": A("https://creators.instagram.com/blog/the-latest-with-instagram", "Instagram’s creator blog"),
    "trial": A("https://about.fb.com/news/2024/12/trial-reels-try-content-non-followers/", "Meta’s trial reels announcement"),
    "ranking": A("https://about.instagram.com/blog/announcements/instagram-ranking-explained", "Instagram’s own ranking explainer"),
    "links": A("https://techcrunch.com/2023/04/18/instagram-takes-on-linktree-and-others-with-support-for-up-to-5-links-in-bio/", "TechCrunch"),
    "bio": A("https://sproutsocial.com/insights/instagram-bios-for-businesses/", "Sprout Social"),
    "grid": A("https://petapixel.com/2025/01/23/instagram-swaps-square-profile-grids-for-rectangles/", "PetaPixel"),
    "rodeo": A("https://www.fox26houston.com/news/2027-houston-rodeo-genre-calendar-concert-lineup", "Fox 26"),
    "taxhol": A("https://comptroller.texas.gov/taxes/publications/98-490/", "the Texas Comptroller"),
    "noaa": A("https://www.noaa.gov/news-release/noaa-predicts-below-normal-2026-atlantic-hurricane-season", "NOAA"),
    "ironman": A("https://www.slowtwitch.com/triathlon/ironman-releases-full-2027-american-and-canadian-race-schedule/", "IRONMAN’s 2027 schedule"),
    "beryl": A("https://www.texastribune.org/2024/07/08/hurricane-beryl-texas-damage-updates-rain/", "the Texas Tribune"),
}

L = lambda href, text: f'<a href="{href}">{text}</a>'  # noqa: E731

POSTS = [
    # ------------------------------------------------------------------ post 1: Q&A beginner's guide
    {
        "slug": "social-media-marketing-for-small-business",
        "title": "Social Media Marketing for Small Business: A Beginner’s Guide",
        "seo_title": "Social Media Marketing for Small Business (2026 Guide)",
        "desc": "Which platforms, how often to post, what to post, how long it takes and how to tell if it works: plain answers to the 8 questions small business owners ask.",
        "category": "Social media",
        "icons": ["Facebook", "Instagram", "TikTok"],
        "art": "b2",
        "hero": "growth",
        "hero_alt": "Illustration of a growth chart for a beginner’s guide to social media marketing for small businesses in Houston and The Woodlands",
        "related": ["facebook-vs-instagram-vs-tiktok-local-business", "social-media-management-cost-houston", "facebook-instagram-ads-local-businesses"],
        "sections": [
            (None, f"""<p>Pick one platform. Post three times a week for six months. Answer every message the same day. That’s most of social media marketing for a small business, and it’s the part most owners skip while they look for a trick.</p>
<p><b>The short answer:</b> social media marketing for a small business means using free accounts on platforms like Facebook and Instagram to get found, earn trust and start conversations that turn into sales. Start on the one platform your customers already use, post real, useful content three to five times a week, reply fast, and judge results over months, not days.</p>
<p>That’s the whole idea. The rest of this guide answers the eight questions we hear most from owners starting from zero, in the order they usually ask them. Two terms first, because they come up constantly. <b>Organic</b> means the free posts you publish on your own account. <b>Paid</b> means ads, where you pay the platform to show something to people who don’t follow you. This guide is mostly about organic, with one section on when to add money.</p>
<p>If you’re further along, we’ve gone deeper elsewhere: a head-to-head of {L('/blog/facebook-vs-instagram-vs-tiktok-local-business/', 'Facebook vs. Instagram vs. TikTok for a local business')}, what {L('/blog/social-media-management-cost-houston/', 'social media management costs in Houston')}, and {L('/blog/tiktok-ads-local-business-houston/', 'TikTok ads for local businesses')}.</p>"""),

            ("1. Which social media platforms should a small business use?", f"""<p>Start with one. Two if you have help. The platform matters less than showing up on it consistently, and spreading three hours a week across five apps gets you five dead accounts.</p>
<p>To choose, look at who uses what. According to {SRC['pew']}, 84% of U.S. adults use YouTube, 71% use Facebook, 50% use Instagram and 37% use TikTok. About half of adults visit Facebook at least once a day. Those are national numbers, but they hold up well around Houston in our experience: Facebook is still where homeowners in Kingwood, Cypress and The Woodlands swap contractor recommendations, and Instagram is where people check a restaurant or salon before they go.</p>
<!--fig:pew-->
<p>Then apply a second filter that most guides leave out: <i>can you actually make content for it?</i> TikTok and YouTube run on video. If nobody on your team will film, those are the wrong first choice no matter how big they are.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Platform</th><th>Good first pick for</th><th>What it runs on</th><th>Minimum to do it well</th></tr></thead>
<tbody>
<tr><td>Facebook</td><td>Home services, family businesses, anything aimed at 35+</td><td>Photos, short video, local groups, events</td><td>3 posts a week, fast replies</td></tr>
<tr><td>Instagram</td><td>Restaurants, salons, boutiques, fitness, med spas</td><td>Reels, carousels, Stories, DMs</td><td>3 posts a week plus Stories</td></tr>
<tr><td>TikTok</td><td>Businesses with a personality on camera, younger buyers</td><td>Vertical video only</td><td>3-5 videos a week</td></tr>
<tr><td>YouTube</td><td>Anything people research before buying (remodels, pools, legal)</td><td>Longer how-to video, Shorts</td><td>1-2 videos a month</td></tr>
<tr><td>LinkedIn</td><td>B2B: engineering, staffing, commercial services</td><td>The owner’s personal posts more than the company page</td><td>2 posts a week</td></tr>
</tbody></table></div>
<p>A few quick matches. A plumbing company in Spring should start on Facebook, because that’s where neighbors ask “who do you use?” A boutique near Market Street in The Woodlands should start on Instagram. An industrial supplier in the Energy Corridor belongs on LinkedIn and can ignore TikTok for now.</p>
<p>One more “platform” that isn’t social media but acts like it: your Google Business Profile. It takes posts, photos and offers, and it shows up when people search for you. Most local businesses should keep it updated no matter which social app they pick. We cover whether those {L('/blog/google-business-profile-posts-do-they-work/', 'Google Business Profile posts actually do anything')} in a separate post.</p>"""),

            ("2. How often should a small business post on social media?", f"""<p>Three times a week is a good floor for most small businesses. Five is better if you can keep it up. Daily is fine for restaurants and retail with constant new things to show, and unnecessary for most service businesses.</p>
<p>There’s real data behind that. {SRC['bufreq']} (about 102,000 accounts) found that posting 3-5 times a week got about 12% more reach per post than posting 1-2 times, and the gains kept rising with frequency but flattened out. Weeks with no posts at all dragged growth below the account’s normal baseline.</p>
<!--fig:freq-->
<p>The catch is the word “keep.” An account that posts daily for three weeks and then goes silent for two months looks abandoned, and an abandoned account is worse than none, because a customer checking you out wonders if you’re still open. Pick a number you can hit in your worst month, not your best one. For an HVAC company in Houston, the worst month is August. Plan for that.</p>
<p>Stories (the full-screen posts that disappear after 24 hours on Instagram and Facebook) don’t count toward the three. Think of them as the casual layer: behind-the-scenes clips, a quick “two openings Friday,” a reshared customer tag. They take 30 seconds and keep you in front of people who already follow you.</p>"""),

            ("3. What should a small business post?", f"""<p>Most owners freeze here, so here’s a simple rule. Every post should do one of four jobs:</p>
<ul>
<li><b>Show the work.</b> Before-and-after photos, the finished plate, the completed install, the new arrivals.</li>
<li><b>Show the people.</b> The owner, the techs, the stylists, the person who answers the phone. People buy from people, especially locally.</li>
<li><b>Teach something.</b> A tip a customer can use today, a common question answered, a myth corrected.</li>
<li><b>Ask for the sale.</b> An offer, an opening, a new service, a clear “book here.”</li>
</ul>
<p>A workable mix is roughly one sales post for every four of the others. If every post is an offer, people stop looking. If none are, you’ve built a nice hobby. We wrote out {L('/blog/social-media-content-ideas-for-small-business/', '60 specific post ideas for small businesses')}, grouped by these jobs, if you want a list to work from.</p>
<p>Two findings worth knowing. In {SRC['sprout']}, consumers named authenticity and relatability as the traits they value most in brands, and about a third said it’s embarrassing when brands jump on viral trends. So a real photo of your crew beats a meme you don’t quite understand. And on Instagram, {SRC['bufeng']} found carousels (posts with several swipeable images) earned the highest engagement as a share of reach, while Reels tend to reach more people who don’t follow you yet. Use both: Reels to be found, carousels to be saved.</p>
<!--fig:what-->
<p>Say you run a dental office in Pearland. A good week might be a 20-second video of a hygienist explaining why gums bleed (teach), a photo of the team in matching shirts for a school fundraiser (people), a smile makeover with the patient’s written permission (work), and “we have Saturday appointments in March” (sale). Nothing there needs a designer. Write in the voice you’d use with a patient in the chair; our post on {L('/blog/brand-voice-sound-like-you/', 'finding a brand voice that sounds like you')} helps if the captions keep coming out stiff.</p>"""),

            ("4. How long does social media marketing take to work?", f"""<p>Plan on three to six months before organic social media brings in steady business. That’s our experience across local accounts, not a platform statistic, and it varies a lot. A restaurant with great food photos can see movement in weeks. A CPA firm might take most of a year.</p>
<p>Why so slow? Because free reach is earned. The platforms show a new post to a small slice of your followers, watch how they react, and decide whether to show it to more. A new account has few followers and no track record, so the early posts reach almost nobody. That’s normal, and it’s where most owners quit.</p>
<!--fig:timeline-->
<p>Watch the right signals at each stage. In month one you’re looking for any sign of life: a few saves, a share, a comment from someone you don’t know. By month three you want messages and profile visits. Sales usually show up last, and often indirectly, when a new customer says “I’ve been following you for a while.”</p>
<p>If you need customers this month, organic social is the wrong tool. Ads, Google search and your existing customer list all work faster.</p>"""),

            ("5. Do I need to pay for ads, or can free posts work on their own?", f"""<p>Free posts can work on their own, slowly. Most small businesses grow faster with organic posting plus a small ad budget, because ads solve the “nobody sees my posts” problem on day one.</p>
<p>Some definitions. <b>Boosting</b> is the button under a Facebook or Instagram post that turns it into an ad with a few clicks. It’s easy and limited. A <b>campaign in Ads Manager</b> is the full version, where you choose the goal (calls, messages, website visits), the audience and the budget. For anything beyond a quick test, Ads Manager is worth learning, and our guide to {L('/blog/facebook-instagram-ads-local-businesses/', 'Facebook and Instagram ads for local businesses')} walks through it.</p>
<!--fig:paid-->
<p>Our usual advice: post organically for 60 to 90 days first. You’ll learn which posts people actually respond to. Then put ad money behind the winners, aimed at people within a few miles of you. A post that already got shares organically almost always makes a better ad than one written to be an ad.</p>
<p>One thing never to pay for: followers. Bought followers are fake accounts that never become customers, they drag down your engagement rate, and {SRC['ftcfake']} now bans buying fake indicators of social media influence, like followers or views, when you use them to look bigger for a commercial purpose. It took effect in October 2024.</p>"""),

            ("6. How much time does social media take each week?", f"""<p>For one platform at three posts a week, budget two to four hours a week once you have a routine. The first month takes longer while you figure out what to post and how the tools work.</p>
<p>The trick is batching. Instead of scrambling every morning for something to post, sit down once a week, write and schedule everything, and spend the rest of the week only taking photos and answering messages. {SRC['mbs']} is Meta’s free tool for this: it schedules posts, Stories and Reels to Facebook and Instagram from one place, and its inbox can send automatic replies to common questions like hours and location. Google lets you schedule Business Profile posts too, per {SRC['gbp']}.</p>
<!--fig:routine-->
<p>The thing that eats time is making content from nothing. The fix is to capture as you work. Ask your techs to snap a before and after on every job. Keep a note on your phone for customer questions. Film 10 seconds of the kitchen during prep. A Kingwood roofer who takes four photos a day has a month of posts by Friday.</p>
<p>Money, at the DIY level, can be close to zero: the apps are free, a phone camera is plenty, and a design tool like Canva has a free tier. Costs start when you hire help or add ads; see our breakdown of {L('/blog/social-media-management-cost-houston/', 'what social media management costs')} for real ranges.</p>"""),

            ("7. How do I know if social media is working for my business?", f"""<p>Stop judging by likes. A like is cheap and tells you almost nothing about sales. Track the actions that sit closer to money.</p>
<!--fig:funnel-->
<p>In rough order of value:</p>
<ul>
<li><b>Reach from non-followers.</b> Shows whether new people are seeing you at all. Both Instagram and Facebook show it in Insights.</li>
<li><b>Saves and shares.</b> A save means “I want this later.” A share means someone vouched for you to a friend. Both beat likes.</li>
<li><b>Profile visits and link taps.</b> People checking you out after a post.</li>
<li><b>Messages, calls and bookings.</b> The real goal. Count DMs that turn into appointments.</li>
<li><b>“How did you hear about us?”</b> Ask on every booking form and every phone call. Low-tech and still the most honest number you’ll get.</li>
</ul>
<p>For website traffic, add <b>UTM tags</b> to the links in your bio and posts. A UTM tag is a bit of text added to the end of a link (like <code>?utm_source=instagram</code>) that tells Google Analytics where a visitor came from. Without it, a lot of social traffic shows up as “direct” and you can’t tell it apart from people who typed your address.</p>
<p>Speed matters as much as any metric. In {SRC['sprout']}, 73% of consumers said they’ll buy from a competitor if a brand doesn’t respond on social. An unanswered DM asking “do you have openings Saturday?” is a lost sale, plain and simple. Our post on {L('/blog/measure-marketing-success-metrics/', 'measuring marketing success')} covers how to tie these numbers to revenue.</p>"""),

            ("8. Should I do social media myself or hire someone?", f"""<p>Do it yourself first if you can. Even three months of running your own account teaches you what your customers respond to, and that makes you a much better judge of anyone you hire later.</p>
<p>Hire help when one of these is true:</p>
<ul>
<li>You’ve missed more weeks than you’ve posted in the last three months.</li>
<li>You know what to post but can’t make it look good, and it’s hurting how people see you.</li>
<li>You’re adding ads, where mistakes cost real money every day.</li>
<li>The owner’s time is worth more on sales calls or in the shop than in Canva.</li>
</ul>
<p>The middle ground works well for a lot of Houston businesses: you or a staff member capture photos and video and answer messages, and an outside team handles planning, editing, captions and ads. Nobody outside your business can be on your job sites in Tomball or Sugar Land every day, so the raw material has to come from you either way. Our longer piece on {L('/blog/diy-vs-hiring-an-agency/', 'doing marketing yourself vs. hiring an agency')} has a fuller checklist, and our {L('/services/paid-social-advertising/', 'paid social team')} handles the ads side for businesses across Houston and The Woodlands.</p>
<p>If you’d rather not start from a blank page, tell us about your business and what you want social media to do for it, and a senior strategist will build you a custom plan. <a href="/contact/">Get in touch</a>.</p>"""),
        ],
        "faq": [
            ("What is the best social media platform for a small business?",
             "There isn’t one best platform for every business. Facebook reaches the most adults and works well for home services and family businesses. Instagram suits restaurants, salons, retail and fitness. LinkedIn fits B2B companies. Pick the platform your customers already use daily and that you can realistically create content for, then add a second one only once the first is running on a steady schedule."),
            ("Is Facebook still worth it for small businesses in 2026?",
             "For most local businesses, yes. Pew Research found 71% of U.S. adults use Facebook and about half visit at least once a day, roughly the same daily reach as YouTube. It is especially useful for reaching homeowners and parents through local groups, events and recommendations. Younger audiences use it less, so pair it with Instagram if you sell to people under 30."),
            ("How many hours a week should a small business spend on social media?",
             "For one platform at about three posts a week, plan on two to four hours a week once you have a routine. That covers planning, writing, scheduling and replying to messages. The first month usually takes longer. Batching your posts in one weekly session and scheduling them with a free tool like Meta Business Suite saves the most time."),
            ("Can I run social media for my business from my phone?",
             "Yes. A recent phone camera is good enough for nearly all small business content, and the Instagram, Facebook and Meta Business Suite apps let you post, schedule, read insights and reply to messages from your phone. A laptop helps for planning a month of posts and for running ads in Ads Manager, but plenty of successful local accounts are run entirely from a phone."),
            ("What is the difference between boosting a post and running an ad?",
             "Boosting turns one existing post into an ad with a few taps and limited options. Running an ad in Meta Ads Manager gives you full control over the goal, such as calls, messages or website leads, along with the audience, placements, budget and tracking. Boosting is fine for a quick test. For steady results, campaigns built in Ads Manager are usually cheaper per customer."),
        ],
        "figures": {
            "pew": {
                "type": "columns",
                "title": "Share of U.S. adults who use each platform",
                "sub": "Pew Research Center, survey Feb.-June 2025",
                "labels": ["YouTube", "Facebook", "Instagram", "TikTok", "WhatsApp", "Reddit"],
                "values": [84, 71, 50, 37, 32, 26],
                "highlight": [1, 2],
                "y_label": "Percent of adults",
                "note": "Source: Pew Research Center, Americans’ Social Media Use 2025",
                "alt": "Column chart of social media platform use by U.S. adults, used to pick platforms for small businesses in Houston and The Woodlands",
                "caption": f"Data from {SRC['pew']}. Facebook and Instagram are where most local businesses should start.",
            },
            "freq": {
                "type": "bars",
                "title": "More posts, more reach per post",
                "sub": "Instagram reach per post compared with posting 1-2 times a week",
                "items": [["1-2 posts a week", 100, "Baseline"], ["3-5 posts a week", 112, "+12%"], ["6-9 posts a week", 118, "+18%"], ["10+ posts a week", 124, "+24%"]],
                "highlight": [1],
                "note": "Source: Buffer, 2.1 million posts from about 102,000 accounts (2025)",
                "alt": "Bar chart of Instagram reach by posting frequency, a guide for how often small businesses in Houston and The Woodlands should post",
                "caption": f"From {SRC['bufreq']}. Three to five a week is the best return for the effort.",
            },
            "what": {
                "type": "stats",
                "title": "What the research says about content",
                "stats": [["6.9%", "engagement rate for Instagram carousels"], ["3.3%", "engagement rate for Instagram Reels"], ["1 in 3", "think brands jumping on trends is embarrassing"], ["~50%", "say original content makes brands stand out"]],
                "note": "Sources: Buffer 2026 engagement report (rate as share of reach), Sprout Social Index 2025",
                "alt": "Statistics on which social media content works for small businesses, relevant to Houston and The Woodlands owners",
                "caption": "Reels reach more new people; carousels get more interaction from the people they reach.",
            },
            "timeline": {
                "type": "steps",
                "title": "What the first six months usually look like",
                "sub": "Organic posting, three times a week, one platform",
                "steps": [["Month 1", "Low reach. A few likes from people you know. Learn the tools and find your rhythm."], ["Months 2-3", "Some posts start reaching strangers. Saves, shares and the first DMs from new people."], ["Months 4-6", "Steady messages and profile visits. Customers mention seeing you online."], ["Month 6 and on", "A library of proven posts to reuse, and clear winners worth putting ad money behind."]],
                "note": "Illustrative example based on our experience; results vary by business",
                "alt": "Timeline of how long social media marketing takes to work for a small business in Houston or The Woodlands",
                "caption": "Most accounts that quit, quit in month two.",
            },
            "paid": {
                "type": "compare",
                "title": "Organic only vs. organic plus ads",
                "left": {"title": "Organic posts only", "items": ["Free, apart from your time", "Reach builds slowly over months", "Hard to reach people who don’t follow you", "Great for learning what people like"]},
                "right": {"title": "Organic plus a small ad budget", "items": ["Reach the right ZIP codes from day one", "Put money behind posts that already worked", "Choose the goal: calls, messages, bookings", "Clear cost per customer to judge"]},
                "alt": "Comparison of organic social media posting versus adding paid ads for small businesses in Houston and The Woodlands",
                "caption": "Start organic to learn, then fund the winners.",
            },
            "routine": {
                "type": "checklist",
                "title": "A weekly social media routine",
                "sub": "About two to four hours for one platform",
                "items": ["Monday: write and schedule the week’s 3-5 posts in one sitting", "Every job or shift: snap photos and short clips as you work", "Daily: answer comments and DMs, ideally within a few hours", "Daily: post one or two quick Stories", "Friday: check Insights for saves, shares and messages", "Friday: note customer questions to turn into next week’s posts", "Monthly: update your Google Business Profile with a post and photos"],
                "alt": "Checklist of a weekly social media routine for small business owners in Houston and The Woodlands",
                "caption": "Batching is what makes this sustainable.",
            },
            "funnel": {
                "type": "funnel",
                "title": "How a post turns into a customer",
                "stages": [["Sees the post", "Reach"], ["Saves or shares it", "Interest"], ["Visits your profile", "Research"], ["Messages or calls", "Lead"], ["Books or buys", "Sale"]],
                "note": "Track the bottom three. Likes sit near the top.",
                "alt": "Funnel showing how a social media post becomes a customer for a small business in Houston and The Woodlands",
                "caption": "Each stage is smaller than the last. The goal is to move people down, not to pile up likes at the top.",
            },
        },
    },

    # ------------------------------------------------------------------ post 2: Instagram teardown + tips
    {
        "slug": "instagram-tips-for-small-business",
        "title": "Instagram Tips for Small Businesses: How to Grow Without Paying for Ads",
        "seo_title": "Instagram Tips for Small Business: Grow Without Ads",
        "desc": "A line-by-line Instagram profile teardown and growth tips for small businesses: bio, Highlights, Reels, captions, hashtags in 2026, collabs and DMs.",
        "category": "Social media",
        "icons": ["Instagram", "Meta", "Facebook"],
        "art": "b4",
        "hero": "phone",
        "hero_alt": "Illustration of a phone for Instagram tips for small businesses in Houston and The Woodlands",
        "related": ["facebook-vs-instagram-vs-tiktok-local-business", "micro-influencers-vs-big-names", "ugc-vs-influencers-creator-content"],
        "sections": [
            (None, f"""<p>Picture a nail salon in Kingwood. Its Instagram has 412 followers. The bio says “Welcome to our page!” The link goes to a booking site that asks you to create an account. The last post is a holiday graphic from eleven months ago, and there are three unanswered DMs asking about prices.</p>
<p>The work is beautiful. The salon is busy. Instagram just isn’t doing anything for it, because every part of the profile asks the visitor to do extra work.</p>
<p><b>The short answer:</b> to grow a small business Instagram without ads, make your profile explain who you are, where you are and how to book within five seconds. Then post three to five times a week, use Reels to reach new people and carousels to get saved, keep hashtags to a few specific ones, collaborate with nearby businesses, and answer every DM fast.</p>
<p>Below, we take that hypothetical salon apart line by line and fix it, then go through what Instagram itself has said about how posts get shown. Everything here is free. If you’re still deciding whether Instagram is the right app at all, start with our comparison of {L('/blog/facebook-vs-instagram-vs-tiktok-local-business/', 'Facebook, Instagram and TikTok for local businesses')}.</p>"""),

            ("The teardown: what a stranger sees in the first five seconds", f"""<p>Most people land on your profile from a Reel, a tag or a search. They glance at the top of the screen and decide whether to follow, tap through or leave. Here’s what’s up there and what to do with each part.</p>
<p><b>Profile photo.</b> Your logo if people know the logo, your face if you are the business (a trainer, a realtor, a stylist). It shows tiny, so skip any text in it.</p>
<p><b>Username.</b> As close to your business name as you can get, easy to say out loud. If <i>@kingwoodnails</i> is taken, <i>@kingwoodnailstudio</i> beats <i>@kw_nails_2019</i>.</p>
<p><b>Name field.</b> This is the bold line above the bio, and it doesn’t have to match your username. In our experience it’s one of the fields Instagram search reads, so use it for what people would type: “Nail Salon | Kingwood TX” instead of just the business name again.</p>
<p><b>Bio.</b> You get 150 characters, per {SRC['bio']}. More on writing it in the next section.</p>
<p><b>Links.</b> Instagram lets you add up to five links to your profile, per {SRC['links']}. The first one shows; the others sit behind a tap. Put your booking or ordering link first, and skip the link-in-bio pages that add one more step before someone can buy.</p>
<p><b>Contact buttons.</b> Switch to a professional account (Settings, then “Account type and tools”) and you can add Call, Email, Directions or a booking button. For a local business, the Call and Directions buttons are worth more than anything you write in the bio.</p>
<!--fig:audit-->"""),

            ("How to write an Instagram bio for a business", f"""<p>A bio has four jobs, in this order: say what you do, say where, give one reason to trust you, and tell people what to do next. Personality is welcome, but only after those four are done.</p>
<!--fig:bio-->
<p>A few more that follow the pattern:</p>
<ul>
<li><b>A taco truck:</b> “Brisket tacos + breakfast tacos. Tues-Sat at the Spring Farmers Market and around Katy. Where we are today 👇”</li>
<li><b>An HVAC company:</b> “AC repair + installs in The Woodlands, Conroe and Magnolia. Same-day service, family owned since 2006. Call or book below.”</li>
<li><b>A personal trainer:</b> “Strength coaching for busy parents 35+. Private studio in Cypress. 3 free sessions in January. DM ‘START’.”</li>
</ul>
<p>Mention the area by name. People in Houston search Instagram by neighborhood more than you’d think, and “Sugar Land” in a bio tells a scrolling stranger in an instant if you’re close enough to matter. Skip “Welcome to our page,” inspirational quotes and a list of every service you offer. The services go in Highlights.</p>"""),

            ("Highlights: the FAQ page nobody reads on your website", f"""<p>Highlights are the circles under your bio. They hold Stories you’ve saved so they stay on your profile after the 24 hours run out. Most businesses fill them with random event clips. Treat them as a mini website instead, answering the questions people would otherwise DM you about.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Highlight</th><th>What goes in it</th><th>Example for a local business</th></tr></thead>
<tbody>
<tr><td>Prices or Menu</td><td>Your actual prices, or ranges</td><td>“Gel full set from [your price]”</td></tr>
<tr><td>Reviews</td><td>Screenshots of real Google reviews and customer DMs (with permission)</td><td>Five-star review from a Cypress customer</td></tr>
<tr><td>Work</td><td>Before-and-afters, finished projects</td><td>A pool remodel in Tomball, start to finish</td></tr>
<tr><td>Team</td><td>Short intros of the people customers will meet</td><td>“This is Ana. She’s our color specialist.”</td></tr>
<tr><td>Book</td><td>How booking works, hours, cancellation policy, parking</td><td>“Park behind the building off FM 1960”</td></tr>
<tr><td>FAQ</td><td>The three questions you answer most</td><td>“Do you take walk-ins?”</td></tr>
</tbody></table></div>
<p>Five or six Highlights is plenty. Give them simple cover images in your brand colors so they read as a menu, and update Prices and Reviews every few months. Our {L('/services/creative-branding/', 'creative and branding team')} builds these cover sets for clients, but a free Canva template will do the job.</p>
<p>Below the Highlights sits your grid. Instagram switched profile grids from squares to taller rectangles in early 2025, per {SRC['grid']}, so older square graphics get cropped at the top and bottom. Keep text away from the edges. You can also pin your best posts to the top of the grid. Use that for the post that best explains what you do, your strongest review or a current offer.</p>"""),

            ("How Instagram decides who sees your posts", f"""<p>The “algorithm” is really a set of guesses about what each person wants to see. Instagram has been unusually open about it. {SRC['signals']}, said in January 2025 that the three signals that matter most for ranking are <b>watch time, likes and sends</b>. A send is when someone shares your post to a friend in a DM, and it’s the strongest vote you can get, because it means “you need to see this.”</p>
<p>{SRC['ranking']} also says it makes some Reels less visible on purpose, including low-resolution ones, watermarked ones and Reels that have already been posted on Instagram. That rules out two common shortcuts: downloading your TikTok with the logo still on it and reposting, and re-uploading the same Reel every month.</p>
<!--fig:signals-->
<p>What this means for a small business: make posts people want to send. A tip a homeowner in Spring would send to their spouse (“this is why our AC is freezing up”). A new menu item someone in The Woodlands would send to the friend they’re meeting Friday. A before-and-after that makes someone say “we need this.” Ask yourself before posting: who would forward this, and to whom?</p>"""),

            ("Reels without a production crew", f"""<p>Reels are short vertical videos, and they’re still the main way Instagram shows your business to people who don’t follow you. You don’t need a videographer. You need a phone, decent light and a clear first two seconds.</p>
<p>Instagram now lets U.S. creators publish Reels up to three minutes long, per {SRC['reels25']}. Just because you can doesn’t mean you should. For most local businesses, 10 to 30 seconds is enough to show one thing well. Watch time is a ranking signal, and a 15-second Reel people finish beats a 90-second one they leave halfway.</p>
<!--fig:reel-->
<p>Use <b>trial reels</b>. Turn on the “Trial” toggle before sharing and Instagram shows the Reel to non-followers first, without putting it on your grid. After about 24 hours you can see how it did, and you can share it to your followers manually or let Instagram do it automatically if it performs well in the first 72 hours, per {SRC['trial']}. It’s a free test lab: try two hooks for the same video and keep the winner.</p>
<p>If filming every week sounds like too much, that’s normal. Hire a local creator for a half-day shoot every quarter and you’ll have a season of clips; our post on {L('/blog/ugc-vs-influencers-creator-content/', 'UGC vs. influencers')} explains how that works, and {L('/blog/video-production-cost-houston/', 'video production costs in Houston')} covers the bigger shoots.</p>"""),

            ("Captions people read to the end", f"""<p>Only the first line or two of a caption shows before “more.” Put the point there. “Three signs your water heater is about to quit” gets the tap. “Happy Tuesday from the team!” does not.</p>
<p>Then keep it short and useful. A few habits that work:</p>
<ul>
<li><b>Write the way you talk.</b> If you wouldn’t say it to a customer at the counter, cut it.</li>
<li><b>Use words people search.</b> In our experience Instagram search picks up caption keywords, so “lash extensions in Katy” in a caption is more useful than ten hashtags.</li>
<li><b>One call to action per post.</b> “Book through the link in our bio,” “DM us ‘FREEZE’ for the checklist” or “Save this for August.” Not all three.</li>
<li><b>Give credit.</b> Tag the customer (with permission), the venue, the business next door that supplied the flowers.</li>
</ul>
<p>Asking people to send you a keyword by DM (“DM ‘MENU’”) works well for local businesses because it starts a private conversation, which is where bookings actually happen.</p>"""),

            ("Do hashtags still work on Instagram in 2026?", f"""<p>Barely, for reach. In 2025, Mosseri said outright that hashtags don’t increase reach, though they do help explain what a post is about. Then in December 2025 Instagram started limiting posts and Reels to five hashtags each, per {SRC['hashtags']}, saying a few targeted ones work better.</p>
<p>So use up to five, and make them specific. One or two for the place, one or two for the thing, maybe one branded tag you actually use. For a bakery in The Woodlands: <i>#thewoodlandstx #springtx #kingcake #houstonbakery</i>. Skip the giant generic ones like <i>#love</i> or <i>#smallbusiness</i>, where your post vanishes in seconds among millions of others.</p>
<p>Location tags (the “Add location” option when you post) are worth more than hashtags for most local businesses. Tag your actual address, or the neighborhood or venue where the work happened: “Hughes Landing,” “Memorial Park,” “Lake Conroe.”</p>"""),

            ("Carousels, photos or Reels?", f"""<p>All three, for different jobs. {SRC['bufeng']} measured engagement as a share of reach and found carousels came out on top, single images in the middle, and Reels lowest. That doesn’t mean Reels are bad. Reels reach far more non-followers, so a lower rate on a bigger audience still adds up.</p>
<!--fig:formats-->
<p>A simple split: Reels when you want new people to find you, carousels when you want to teach something or show a process (a 7-slide kitchen remodel, “5 things to ask your vet”), single photos for news and quick updates. You can also add music to photos and carousels so they can show up in the Reels tab, per {SRC['reels25']}.</p>"""),

            ("Collabs with the business next door", f"""<p>A collab post is one post that shows up on two accounts at once, with both names at the top. You create the post, tap “Tag people,” then “Invite collaborator,” and once the other account accepts, it appears on both profiles with shared likes and comments. For a small account, borrowing the audience of a neighbor is the fastest free growth there is.</p>
<p>The best partners serve the same customers without competing with you. A wedding florist and a venue near Lake Conroe. A coffee shop and the yoga studio two doors down in Spring. A realtor in Cypress and the home inspector she trusts. A pediatric dentist and a kids’ gym in Katy.</p>
<!--fig:map-->
<p>Local creators are the other kind of collab. A food account with 8,000 followers who actually live in Houston usually does more for a restaurant than one with 200,000 followers spread across the country; we explain why in {L('/blog/micro-influencers-vs-big-names/', 'micro-influencers vs. big names')}. If you give a creator anything of value (free food, a free service, money), they have to disclose it. {SRC['ftcdisc']} spells out how, and our summary of {L('/blog/ftc-rules-influencer-partnerships/', 'FTC rules for influencer partnerships')} covers what you’re responsible for as the business.</p>"""),

            ("DMs are where the money is", f"""<p>Every growth tip above ends here. A Reel gets seen, someone visits the profile, and they send a message: “How much for a full set?” “Do you do Saturdays?” “Can you come out to Magnolia?” Whatever happens next decides whether all that posting paid off.</p>
<!--fig:dm-->
<p>Answer within hours, not days. In {SRC['sprout']}, 73% of consumers said they’ll buy from a competitor if a brand doesn’t respond on social. Check the “Requests” folder too, because messages from people who don’t follow you often land there and get missed.</p>
<p>Set up saved replies and automatic answers so the common questions take five seconds. {SRC['mbs']} can send automated replies to frequent questions like hours and location, and it pulls Instagram, Facebook and WhatsApp messages into one inbox. Then always move the conversation toward a booking: a link, a phone number, two time slots to choose from. Our post on {L('/blog/speed-to-lead-response-time-follow-up-crm/', 'speed to lead')} explains why the first reply matters so much.</p>"""),

            ("How do I get more followers on Instagram for my business?", f"""<p>Get them from the people who already know you. Your existing customers are the easiest followers you’ll ever get, and they’re the right ones, because they live nearby and already buy from you.</p>
<ul>
<li>Put a QR code to your profile at the register, on receipts, on invoices and on the truck.</li>
<li>Ask at the moment people are happiest: “If you post it, tag us and we’ll share it.”</li>
<li>Link Instagram in your email signature and your email newsletter.</li>
<li>Reshare every customer tag to your Stories. It shows other customers that tagging gets noticed.</li>
<li>Comment on other local accounts, as your business, with something real to say.</li>
</ul>
<p>Never buy followers. They don’t buy anything, they make your engagement rate look terrible, and {SRC['ftcfake']} bans buying fake followers or views to look more influential for a commercial purpose. The same goes for fake reviews; see our post on {L('/blog/fake-reviews-rule-local-businesses/', 'the fake reviews rule')}.</p>
<p>How often to post? Three to five times a week, which our {L('/blog/social-media-marketing-for-small-business/', 'beginner’s guide to social media marketing')} covers with the data behind it. And if you get Instagram humming and want to speed it up with a small budget, that’s where our {L('/services/paid-social-advertising/', 'paid social team')} comes in.</p>
<p>Want a second set of eyes on your profile and a plan built around your goals? Tell us about your business and a senior strategist will put together a custom plan. <a href="/contact/">Get in touch</a>.</p>"""),
        ],
        "faq": [
            ("Should my small business use a business account or a creator account on Instagram?",
             "Both are professional accounts with access to Insights, scheduling and ads. A business account suits most local businesses because it adds contact options like call, email and directions buttons and connects cleanly with Meta Business Suite and Meta’s ad tools. Creator accounts are built for individuals and public figures. A personal trainer or stylist can go either way; a shop or service company should pick business."),
            ("What is the best time to post on Instagram for a local business?",
             "Check your own Insights instead of trusting a national chart. Instagram shows when your followers are most active by day and hour. For many local businesses that is early morning, lunch and evenings after work, but a Houston restaurant and a commercial contractor will have very different patterns. Post a little before your followers’ peak, then be around to reply to comments and messages for the first hour."),
            ("How many hashtags should I use on Instagram in 2026?",
             "Up to five, which is now Instagram’s limit per post and Reel. Instagram leaders have said hashtags do not increase reach much, but they still help describe what a post is about. Use one or two location tags such as your city or neighborhood, one or two for the product or service, and skip broad tags like #smallbusiness where posts disappear quickly. Adding a location tag usually helps local businesses more."),
            ("Is it okay to repost TikTok videos on Instagram?",
             "Yes, as long as you upload the original file without the TikTok watermark. Instagram says it makes watermarked, low-resolution and previously posted reels less visible, so a downloaded TikTok with the logo attached will reach fewer people. Save the clean video from your editing app before adding it to TikTok, then post it separately to Instagram with its own caption, cover image and location tag."),
            ("Why are my Instagram posts getting no views?",
             "New and small accounts start with very little reach, so low views in the first months are normal. Other common causes are posting rarely, reposting watermarked or recycled videos, weak first seconds on Reels and captions with no clear topic. Check Account Status in settings to make sure nothing is limiting recommendations, then try trial reels to test hooks with non-followers before sharing to your grid."),
        ],
        "figures": {
            "audit": {
                "type": "checklist",
                "title": "Five-minute Instagram profile audit",
                "sub": "Open your profile on your phone and check each one",
                "items": ["Professional account, with Call and Directions buttons on", "Username close to your business name", "Name field includes what you do and where", "Bio says what, where, why trust you and what to do next", "Booking or ordering link listed first", "5-6 Highlights covering prices, reviews, work and FAQ", "Best post pinned to the top of the grid", "Posted at least once in the last seven days", "No unanswered DMs, including the Requests folder"],
                "alt": "Checklist for auditing a small business Instagram profile, with examples from Houston and The Woodlands",
                "caption": "Fix these before you worry about content. Every new follower passes through this screen.",
            },
            "bio": {
                "type": "compare",
                "title": "One bio, before and after",
                "left": {"title": "Before", "items": ["Welcome to our page!", "Nails, lashes, brows, waxing, facials and more", "Follow for specials", "Link goes to a sign-up page"]},
                "right": {"title": "After", "items": ["Gel + acrylic nail studio in Kingwood, TX", "4.9 stars on Google, 300+ reviews", "Walk-ins Tues-Thurs. Book online below", "Link goes straight to open appointments"]},
                "note": "Illustrative example",
                "alt": "Before and after comparison of an Instagram bio for a small business in Kingwood, Houston, near The Woodlands",
                "caption": "What, where, proof, next step. Everything else is optional.",
            },
            "signals": {
                "type": "stats",
                "title": "Instagram by the numbers, 2025-2026",
                "stats": [["3", "top ranking signals: watch time, likes, sends"], ["3 min", "longest Reel U.S. creators can post"], ["5", "hashtags allowed per post or Reel"], ["5", "links allowed in your profile"]],
                "note": "Sources: Adam Mosseri via Social Media Today; Instagram creator blog; TechCrunch",
                "alt": "Key Instagram facts for small businesses in Houston and The Woodlands: ranking signals, Reel length, hashtag and link limits",
                "caption": "The limits changed a lot in 2025. Advice older than that is often out of date.",
            },
            "reel": {
                "type": "steps",
                "title": "A Reel in 20 minutes, on a phone",
                "sub": "For a small business with no editor",
                "steps": [["Pick one point", "One tip, one before-and-after or one product. Not three."], ["Write the hook", "The first line on screen says why to keep watching: “Don’t skip this before a freeze.”"], ["Film vertically in good light", "Near a window or outside in shade. Wipe the lens. Keep it under 30 seconds."], ["Add text and captions", "Most people watch muted. Put the key words on screen."], ["Post as a trial reel", "Let non-followers see it first, then share it to followers if it does well."]],
                "alt": "Five steps to make an Instagram Reel on a phone for a small business in Houston or The Woodlands",
                "caption": "The hook decides more than the editing does.",
            },
            "formats": {
                "type": "bars",
                "title": "Instagram engagement by post format",
                "sub": "Engagement rate as a share of reach, 2025 data",
                "items": [["Carousels", 6.90, "6.9%"], ["Single images", 4.44, "4.4%"], ["Reels", 3.31, "3.3%"]],
                "highlight": [0],
                "note": "Source: Buffer, State of Social Media Engagement 2026. Reels reach more non-followers.",
                "alt": "Bar chart of Instagram engagement rates by format for small business accounts in Houston and The Woodlands",
                "caption": f"From {SRC['bufeng']}. Use carousels to teach and Reels to be found.",
            },
            "map": {
                "type": "map",
                "title": "Collab partners are usually a few miles away",
                "sub": "Pair up with businesses that share your customers, not your services",
                "highlight": ["The Woodlands", "Spring", "Kingwood", "Katy", "Cypress", "Sugar Land", "Conroe"],
                "note": "Illustrative example",
                "alt": "Map of Greater Houston and The Woodlands showing where small businesses can find Instagram collab partners",
                "caption": "A florist and a venue near Lake Conroe, a coffee shop and a studio in Spring, a realtor and an inspector in Cypress.",
            },
            "dm": {
                "type": "funnel",
                "title": "From Reel to booked appointment",
                "stages": [["Watches a Reel", "Reach"], ["Visits your profile", "Check"], ["Sends a DM", "Lead"], ["Gets a fast answer", "Trust"], ["Books", "Sale"]],
                "note": "Illustrative example",
                "alt": "Funnel showing how an Instagram Reel turns into a booked appointment for a small business in Houston or The Woodlands",
                "caption": "The step businesses lose most often is the fast answer.",
            },
        },
    },

    # ------------------------------------------------------------------ post 3: idea bank
    {
        "slug": "social-media-content-ideas-for-small-business",
        "title": "60 Social Media Post Ideas for Small Businesses",
        "seo_title": "60 Social Media Post Ideas for Small Businesses (2026)",
        "desc": "60 social media post ideas for small businesses, grouped by goal, each with a real local example, plus a weekly posting mix you can copy for any platform.",
        "category": "Social media",
        "icons": ["Instagram", "Facebook", "Google Business Profile"],
        "art": "b6",
        "hero": "layout",
        "hero_alt": "Illustration of a content layout for 60 social media post ideas for small businesses in Houston and The Woodlands",
        "related": ["small-business-marketing-ideas-the-woodlands", "houston-marketing-calendar-2027", "facebook-vs-instagram-vs-tiktok-local-business"],
        "sections": [
            (None, f"""<p>Most small business accounts don’t die because posting is hard. They die around week three, when the obvious ideas are used up and the owner stares at a blank caption box at 9 p.m.</p>
<p>This page is for that moment. Sixty ideas, grouped by what each post is supposed to do, each with a one-line example from the kind of local business we see every day around Houston and The Woodlands.</p>
<p><b>The short answer:</b> good social media post ideas for a small business do one of six jobs: introduce your people, prove your work, teach something useful, sell clearly, show up in your community or start a conversation. Rotate through them each week, use real photos from your own business, and make about one post in five an offer.</p>
<!--fig:mix-->
<p>Steal freely. Swap in your own trade and your own town. If you haven’t chosen a platform yet, start with our {L('/blog/facebook-vs-instagram-vs-tiktok-local-business/', 'platform comparison for local businesses')}; every idea below works on Facebook and Instagram, and most work as a short TikTok or a Google Business Profile post too.</p>"""),

            ("How to use this list", f"""<p>Don’t start at idea one and work down. Pick from the group your account is short on. If your last ten posts were all offers, go to the people and teaching groups. If they were all pretty photos, you need a sales post.</p>
<p>A few rules that make any idea land better:</p>
<ul>
<li><b>Real beats polished.</b> In {SRC['sprout']}, consumers ranked authenticity and relatability as what they value most from brands. Your phone photo of the actual crew beats a stock image of smiling strangers.</li>
<li><b>One post, one point.</b> Each idea below is a single post. Resist cramming three in.</li>
<li><b>Reuse what worked.</b> A post that did well six months ago will do well again with a new photo and a fresh first line.</li>
<li><b>Get permission.</b> Ask before posting customers, their homes, their kids or their cars, and keep the yes in writing (a text is fine).</li>
</ul>
<p>It also helps to know what each group is for. Teaching and community posts get you in front of new people. People and proof posts make them trust you. Conversation posts start the back-and-forth, and sales posts close it. An account that only does one of those stalls.</p>
<!--fig:goals-->"""),

            ("Introduce the people (ideas 1-10)", f"""<p>Local customers want to know who will show up at their door or greet them at the counter. These are the posts that make a business feel like neighbors instead of a logo.</p>
<ol>
<li><b>Owner’s origin story.</b> “I started this company in my garage in Spring in 2014 with one truck and a borrowed ladder.”</li>
<li><b>Meet the team, one person a week.</b> “This is Marcus. He’s been fixing AC units in Conroe for 12 years and will tell you about his smoker if you ask.”</li>
<li><b>A day in the life.</b> A 30-second clip of a stylist’s day in The Woodlands, from 7 a.m. coffee to the last blowout.</li>
<li><b>Why we do it this way.</b> “We don’t charge a trip fee, and this is the reason.”</li>
<li><b>New hire welcome.</b> “Say hi to Priya, our newest hygienist. She’s from Sugar Land and loves a good kolache.”</li>
<li><b>Work anniversaries.</b> “Ten years with us today. Cake is in the break room.”</li>
<li><b>Staff picks.</b> “Our team’s favorite menu items, ranked by the people who eat here every day.”</li>
<li><b>The tools of the trade.</b> “What’s in a tech’s van, and why each thing is there.”</li>
<li><b>Behind the scenes before opening.</b> The prep line at 6 a.m., the shelves before the doors open.</li>
<li><b>Answering the phone.</b> Introduce the person who picks up when customers call, so the voice has a face.</li>
</ol>"""),

            ("Prove the work (ideas 11-20)", f"""<p>Proof posts do the most selling without sounding like selling. Nobody scrolls past a good before-and-after.</p>
<ol start="11">
<li><b>Before and after.</b> A muddy Katy backyard on the left, a finished patio on the right.</li>
<li><b>The process in a carousel.</b> Seven slides of a kitchen remodel in Kingwood, demo day to final photo.</li>
<li><b>Time-lapse.</b> A 15-second fence install in Cypress, start to finish.</li>
<li><b>Review spotlight.</b> A screenshot of a real Google review with a thank-you to the customer by first name (with permission).</li>
<li><b>The problem we found.</b> “This is what was clogging the drain in a Pearland home this morning.” Gross sells.</li>
<li><b>The finished product, beauty shot.</b> The plate, the cake, the car after detailing, shot in daylight.</li>
<li><b>Customer in action.</b> A member hitting a new deadlift record at the gym, with permission and their tag.</li>
<li><b>By the numbers.</b> “3,000 trees trimmed in Montgomery County this year.” Use only numbers you can back up.</li>
<li><b>Quality you can’t see.</b> The wiring behind the wall, the drainage under the turf, the stitch on the hem.</li>
<li><b>Awards and certifications.</b> A new license, a manufacturer certification, a “Best of” vote, with one line on why it matters to the customer.</li>
</ol>
<p>Reviews are the strongest proof you have; our guides to {L('/blog/complete-guide-google-reviews/', 'getting more Google reviews')} and {L('/blog/social-proof-reviews-testimonials/', 'using reviews and testimonials')} cover how to collect more of them.</p>"""),

            ("Teach something (ideas 21-30)", f"""<p>Teaching posts get saved and shared, which is how accounts reach people who don’t follow them yet. Give away the answer. The people who want it done for them will still call.</p>
<ol start="21">
<li><b>The question you get most.</b> “Yes, you can paint over oil-based trim. Here’s how.”</li>
<li><b>Myth vs. fact.</b> “Myth: closing vents in unused rooms saves energy. Fact: it can strain your system.”</li>
<li><b>Three signs you need us.</b> “Three signs your water heater is on its way out.”</li>
<li><b>How to choose.</b> “Laminate vs. luxury vinyl for a house with two dogs.”</li>
<li><b>Seasonal checklist.</b> “Before a freeze: drip faucets, cover hose bibs, open cabinet doors under sinks.”</li>
<li><b>Cost explainer.</b> “What makes one roof quote $9,000 and another $16,000.” Use your own real ranges.</li>
<li><b>Mistakes to avoid.</b> “Five things people do before a lash appointment that shorten their wear.”</li>
<li><b>Quick how-to video.</b> A 20-second clip on resetting a tripped GFCI outlet.</li>
<li><b>Glossary post.</b> “What ‘SEER2’ means on an AC quote, in one sentence.”</li>
<li><b>What to ask any provider.</b> “Questions to ask before you hire a pool builder, including us.”</li>
</ol>
<!--fig:repurpose-->"""),

            ("Sell clearly (ideas 31-40)", f"""<p>Every account needs posts that ask for the business. The trick is to make the offer specific and the next step obvious. A vague “check out our services!” does almost nothing.</p>
<ol start="31">
<li><b>Open slots this week.</b> “Two openings Thursday afternoon. First to DM gets them.”</li>
<li><b>New product or service.</b> “We now do dog nail trims on walk-in Wednesdays.”</li>
<li><b>Limited-time offer.</b> “[your price] AC tune-ups through April 30, before the first 95-degree week.”</li>
<li><b>Bundle.</b> “Brunch for four, coffee included, Saturdays only.”</li>
<li><b>Gift cards.</b> “Last-minute gift? Buy online, print at home, done.”</li>
<li><b>Membership or plan.</b> “What our maintenance plan includes, and what it saved one Spring homeowner last summer.” Only with a real, permitted example.</li>
<li><b>Booking walkthrough.</b> A screen recording showing how fast it is to book online.</li>
<li><b>Price transparency.</b> “Our three most popular services and what they cost.”</li>
<li><b>Waitlist or preorder.</b> “King cakes are back in January. Preorders open Monday.”</li>
<li><b>Referral ask.</b> “Send a friend, you both get [your offer].” Our {L('/blog/referral-program-service-business-houston/', 'referral program guide')} covers how to set one up.</li>
</ol>
<p>Offers also make good Google Business Profile posts, which come in three types (Updates, Offers and Events), per {SRC['gbp']}.</p>
<!--fig:effort-->"""),

            ("Show up in the community (ideas 41-50)", f"""<p>This is where a local business has an advantage no national chain can copy. You live here. Use it.</p>
<ol start="41">
<li><b>Rodeo season.</b> RODEOHOUSTON runs March 2-21, 2027, per {SRC['rodeo']}. Western wear day at the office, a rodeo-week special, a “what we’re seeing” post.</li>
<li><b>Back to school.</b> Texas’s sales tax holiday is Aug. 6-8, 2027, per {SRC['taxhol']}. A tutoring center or kids’ shoe store has an easy hook.</li>
<li><b>Storm prep.</b> Hurricane season runs June 1 to Nov. 30, per {SRC['noaa']}. Post what you’re doing to get ready and how customers can reach you if the power goes out.</li>
<li><b>Storm recovery.</b> After Hurricane Beryl knocked out power to about 2.26 million CenterPoint customers, per {SRC['beryl']}, the useful posts were plain ones: “We’re open, we have power, here’s our number.”</li>
<li><b>Big local events.</b> IRONMAN Texas is in The Woodlands on April 24, 2027, per {SRC['ironman']}. Post race-day hours and road closures before your customers ask.</li>
<li><b>Sponsorships.</b> The Little League team in Tomball wearing your logo, with a photo from the actual game. See our post on {L('/blog/local-sponsorships-youth-sports-the-woodlands-houston/', 'local sponsorships')}.</li>
<li><b>Neighbor shout-out.</b> “Our favorite lunch spot near the shop,” tagging them. They often share it back.</li>
<li><b>Heat-wave tips.</b> “It’ll be 100 again Thursday. Here’s how we keep our crews and your pets safe.”</li>
<li><b>Local history.</b> A photo of your block in 1985 and what was there before you.</li>
<li><b>Charity or volunteer day.</b> Your team at a food bank or a park cleanup, with no sales pitch attached.</li>
</ol>
<!--fig:map-->
<p>For the full list of dates worth planning around next year, see our {L('/blog/houston-marketing-calendar-2027/', '2027 Houston marketing calendar')}, and our {L('/blog/hurricane-season-marketing-playbook-houston-the-woodlands/', 'hurricane season playbook')} covers what to post before, during and after a storm.</p>"""),

            ("Start a conversation (ideas 51-60)", f"""<p>Comments and messages tell the platform that people care about your posts. They also tell you what your customers think, which is market research you don’t have to pay for.</p>
<ol start="51">
<li><b>This or that.</b> “Brisket or ribs?” Two photos, one question.</li>
<li><b>Name it.</b> “Help us name our new seasonal drink. Best name gets a free one.”</li>
<li><b>Poll in Stories.</b> “Should we open at 7 on Saturdays?” Then actually read the answers.</li>
<li><b>Ask for tips.</b> “Best hidden lunch spot in Humble? Go.”</li>
<li><b>Caption this.</b> A funny photo from the job site.</li>
<li><b>Customer question of the week.</b> “A customer asked us this yesterday,” then the answer. A real question, anonymized.</li>
<li><b>Tag a friend.</b> “Tag the friend who still hasn’t fixed their sprinklers.” Use sparingly.</li>
<li><b>Reshare customer posts.</b> Every tag you get, shared to Stories with a thank-you.</li>
<li><b>Ask me anything.</b> A Story question box: “Ask our head groomer anything this Friday.”</li>
<li><b>Thank-you post.</b> “We hit 500 Google reviews. Thank you, Cypress.” Specific, short, true.</li>
</ol>
<p>Then reply to every comment, at least for the first hour after posting. A post with ten comments and ten replies looks alive. Ten comments with no replies looks like nobody’s home.</p>"""),

            ("A weekly posting mix you can copy", f"""<p>Here’s a five-post week built from the groups above. Three posts a week? Use Monday, Wednesday and Friday. The exact days matter less than doing it every week.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Day</th><th>Goal</th><th>Pick from ideas</th><th>Best format</th><th>Example</th></tr></thead>
<tbody>
<tr><td>Monday</td><td>Prove the work</td><td>11-20</td><td>Carousel or photo</td><td>Weekend job before-and-after</td></tr>
<tr><td>Tuesday</td><td>Teach</td><td>21-30</td><td>Reel or carousel</td><td>“3 signs your AC is low on refrigerant”</td></tr>
<tr><td>Wednesday</td><td>People</td><td>1-10</td><td>Photo or short video</td><td>Meet the tech of the week</td></tr>
<tr><td>Thursday</td><td>Community or conversation</td><td>41-60</td><td>Photo, poll or Story</td><td>“Favorite taco spot in Spring?”</td></tr>
<tr><td>Friday</td><td>Sell</td><td>31-40</td><td>Photo or Reel</td><td>“Two openings Saturday. DM us.”</td></tr>
<tr><td>Daily</td><td>Stay visible</td><td>Any</td><td>Stories</td><td>Quick clips from the day</td></tr>
</tbody></table></div>
<p>Why five? {SRC['bufreq']} found that accounts posting three to five times a week got noticeably more reach per post than those posting once or twice, without the burnout of daily posting. If five is too many, three is a fine start.</p>
<!--fig:stats-->
<p>Batch the week in one sitting. Pull photos from the week’s jobs, write all the captions together and schedule them in {SRC['mbs']}, which is free. Our {L('/blog/social-media-marketing-for-small-business/', 'beginner’s guide to social media marketing')} covers the routine in more detail, and our {L('/blog/instagram-tips-for-small-business/', 'Instagram tips for small businesses')} go deeper on Reels, captions and hashtags.</p>"""),

            ("What should you avoid posting?", f"""<p>A short list, because these come up a lot:</p>
<ul>
<li><b>Stock photos of strangers.</b> People can tell. They make a local business look like a franchise template.</li>
<li><b>Forced trends.</b> In {SRC['sprout']}, about a third of consumers called brands jumping on viral trends embarrassing. If a trend fits you naturally, fine. If you have to explain the joke, skip it.</li>
<li><b>“Happy Monday” filler.</b> A post with no point teaches followers to scroll past you.</li>
<li><b>Politics and hot takes.</b> Unless that’s genuinely part of your brand, it costs you customers on both sides.</li>
<li><b>Customer photos without permission.</b> Especially kids, homes with visible addresses and anything medical.</li>
<li><b>Claims you can’t prove.</b> “Best in Houston” needs a source. “Voted Best of The Woodlands 2026” with the link does not.</li>
</ul>
<!--fig:check-->
<p>If you want more ideas beyond social, our list of {L('/blog/small-business-marketing-ideas-the-woodlands/', 'small business marketing ideas')} covers email, events, partnerships and more, and {L('/blog/email-marketing-basics/', 'email marketing basics')} shows how to send your best posts to the customers who already love you.</p>
<p>And if you’d like someone to turn this list into a plan that fits your business, tell us what you do and what you want more of, and a senior strategist will build a custom plan around it. <a href="/contact/">Get in touch</a>.</p>"""),
        ],
        "faq": [
            ("What should a small business post on social media every day?",
             "Most small businesses don’t need a full post every day. Three to five feed posts a week, plus a few quick Stories each day, is plenty. Rotate through showing your work, introducing your team, teaching something useful, community posts and clear offers. Daily feed posts make sense mainly for restaurants, bakeries and shops that have new products or specials to show every day."),
            ("How do I come up with social media content when nothing new is happening?",
             "Look at the questions customers ask, the jobs you finished this week and the people on your team. A common question becomes a teaching post, a finished job becomes a before-and-after, and a staff member becomes a meet-the-team post. You can also reuse posts that did well months ago with a new photo and first line, since most followers never saw the original."),
            ("Should a small business post memes or trends?",
             "Only when the trend fits your business naturally and you understand it. Sprout Social found about a third of consumers think it is embarrassing when brands jump on viral trends, and trends fade within days. Real photos, useful tips and local posts usually work better for a small business. If you do try a trend, post it quickly and make it about your actual work."),
            ("Is it okay to use stock photos on social media for my business?",
             "Sparingly. Stock photos work for a quote graphic or a background, but customers can tell when the people in a photo aren’t your team or your work, and it makes a local business feel generic. A recent phone photo of your actual shop, crew or product will almost always perform better and build more trust. Use stock images only where no real photo exists."),
            ("How do I get customers to engage with my posts?",
             "Ask a simple question people can answer in a few words, such as this-or-that choices, polls in Stories or a request for local tips. Reply to every comment, especially in the first hour. Reshare customer tags to your Stories so people see that tagging you gets noticed. Teaching posts also earn saves and shares, which matter more than likes for reaching new people."),
        ],
        "figures": {
            "mix": {
                "type": "columns",
                "title": "A balanced month of posts, by goal",
                "sub": "Rough share of posts in each group",
                "labels": ["Work", "Teach", "People", "Sell", "Community", "Talk"],
                "values": [25, 20, 15, 20, 10, 10],
                "highlight": [0, 3],
                "y_label": "Percent of posts",
                "note": "Illustrative example; adjust for your business",
                "alt": "Column chart of a balanced social media content mix for small businesses in Houston and The Woodlands",
                "caption": "Proof and sales posts carry the most weight. The rest earn the attention that makes them work.",
            },
            "repurpose": {
                "type": "steps",
                "title": "One finished job, five posts",
                "sub": "How to get a week of content from a single project",
                "steps": [["Before-and-after photo", "Monday’s proof post. Two photos, same angle."], ["Process carousel", "Five to seven photos from start to finish, one line each."], ["15-second Reel", "The best moment of the job, with text on screen."], ["Teaching post", "The problem you found and how to spot it at home."], ["Customer review", "Ask for a Google review, then share it with permission."]],
                "note": "Illustrative example",
                "alt": "Steps to turn one completed job into five social media posts for a small business in Houston or The Woodlands",
                "caption": "Take more photos on the job than you think you need. Angles you skip can’t be reshot.",
            },
            "effort": {
                "type": "bars",
                "title": "How long each kind of post takes",
                "sub": "Minutes to make one post once you have a routine",
                "items": [["Reshare a customer tag", 2, "2 min"], ["Poll or question Story", 5, "5 min"], ["Before-and-after photo", 10, "10 min"], ["Review spotlight", 10, "10 min"], ["Teaching carousel", 40, "40 min"], ["Short Reel with text", 30, "30 min"]],
                "highlight": [2],
                "note": "Illustrative example based on our experience",
                "alt": "Bar chart of time needed for different social media post types for small businesses in Houston and The Woodlands",
                "caption": "Mix quick posts with bigger ones so a busy week doesn’t stop you.",
            },
            "map": {
                "type": "map",
                "title": "Local hooks are everywhere",
                "sub": "IRONMAN in The Woodlands, rodeo in Houston, storms and heat everywhere",
                "highlight": ["The Woodlands", "Spring", "Conroe", "Katy", "Cypress", "Pearland", "Tomball", "Humble"],
                "note": "Illustrative example",
                "alt": "Map of Greater Houston and The Woodlands showing where local community post ideas come from for small businesses",
                "caption": "Name the town, the road and the event. Local details are what national brands can’t fake.",
            },
            "stats": {
                "type": "stats",
                "title": "Why the mix matters",
                "stats": [["3-5", "posts a week, Buffer’s sweet spot for Instagram"], ["6.9%", "carousel engagement, highest of any format"], ["73%", "will buy elsewhere if you don’t reply"], ["1 in 3", "find brands on trends embarrassing"]],
                "note": "Sources: Buffer 2025 and 2026 studies; Sprout Social Index 2025",
                "alt": "Statistics on social media posting frequency and content for small businesses in Houston and The Woodlands",
                "caption": "Post steadily, teach in carousels, answer people and skip trends that don’t fit.",
            },
            "check": {
                "type": "checklist",
                "title": "Before you hit post",
                "sub": "Ten seconds per post",
                "items": ["First line says why to keep reading", "Real photo or video from your business", "One point, one call to action", "Permission from anyone shown", "Location tagged", "No claims you can’t back up", "Someone is around to reply for the next hour"],
                "alt": "Checklist to review before posting on social media for small businesses in Houston and The Woodlands",
                "caption": "The last one is the one people skip.",
            },
            "goals": {
                "type": "funnel",
                "title": "What each group of ideas does",
                "stages": [["Teach and community", "Reach"], ["People and proof", "Trust"], ["Conversation", "Replies"], ["Sell", "Sales"]],
                "note": "Illustrative example",
                "alt": "Funnel showing how social media content ideas move customers from reach to sales for businesses in Houston and The Woodlands",
                "caption": "Skip the top and the sales posts have nobody to reach. Skip the bottom and nobody buys.",
            },
        },
    },
]
