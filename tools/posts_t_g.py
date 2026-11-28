"""Refresh batch (wave 2), module g: three existing website posts rewritten in depth for Houston and The Woodlands
owners, each with its own search intent so they don't compete.

  signs-your-website-needs-a-redesign    "does my website need a redesign?" (decision scorecard: redesign vs repair)
  what-makes-a-homepage-convert          "what makes a homepage convert?" (scroll-by-scroll anatomy of one page)
  10-website-mistakes-costing-customers  "website mistakes costing customers" (ranked triage: check and fix each)

Research: web.dev on Core Web Vitals (LCP 2.5 s, INP 200 ms, CLS 0.1 at the 75th percentile; INP stable in 2024);
Google Search Central on mobile-first indexing ("Only the content shown on the mobile site is used for indexing");
Google's Chrome security blog (Always Use Secure Connections on by default in Chrome 154, October 2026, warning before
first visit to a public HTTP site); php.net supported versions (8.1 past end of life, 8.2 security support ends
31 Dec 2026); Search Engine Land on Google Business Profile websites (shut down March 5, 2024, redirects ended
June 10, 2024); Nielsen Norman Group eyetracking (57% of viewing time above the fold, 74% in the first two screenfuls,
2018); Pew Research Center Jan 2026 short read (91% of U.S. adults own a smartphone, 16% smartphone-dependent, survey
Feb-Jun 2025); W3C WCAG 2.2 SC 2.5.8 (24 by 24 CSS px target, Level AA) and SC 1.4.3 (4.5:1 contrast); Google
Workspace email sender FAQ (bulk sender rules Feb 2024, stepped-up enforcement from November 2025); Google Analytics
help on the Universal Analytics shutdown (stopped processing July 1, 2023; properties removed week of July 1, 2024);
Texas Tribune on Hurricane Beryl (about 2.26 million CenterPoint outages at peak); Federal Register, FTC Trade
Regulation Rule on the Use of Consumer Reviews and Testimonials (Aug 22, 2024); Google's LocalBusiness structured data
docs; PageSpeed Insights. Think with Google's load-time bounce stats were not reachable, so they were left out.
"""

A = lambda url, name: f'<a href="{url}" target="_blank" rel="noopener">{name}</a>'  # noqa: E731

SRC = {
    "cwv": A("https://web.dev/articles/vitals", "Google’s web.dev guide to Core Web Vitals"),
    "mfi": A("https://developers.google.com/search/docs/crawling-indexing/mobile/mobile-sites-mobile-first-indexing", "Google’s mobile-first indexing documentation"),
    "chrome": A("https://blog.google/security/https-by-defau/", "Google’s Chrome security team"),
    "php": A("https://www.php.net/supported-versions.php", "php.net’s supported versions table"),
    "gbpsites": A("https://searchengineland.com/google-business-profile-websites-are-now-redirected-to-google-maps-438154", "Search Engine Land"),
    "nng": A("https://www.nngroup.com/articles/scrolling-and-attention/", "Nielsen Norman Group’s eyetracking research"),
    "pew": A("https://www.pewresearch.org/short-reads/2026/01/08/internet-use-smartphone-ownership-digital-divides-in-u-s/", "Pew Research Center"),
    "target": A("https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html", "WCAG 2.2’s target size rule"),
    "contrast": A("https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html", "WCAG’s contrast minimum"),
    "gmail": A("https://support.google.com/a/answer/14229414", "Google’s email sender FAQ"),
    "ua": A("https://support.google.com/analytics/answer/11583528", "Google Analytics help"),
    "beryl": A("https://www.texastribune.org/2024/07/08/hurricane-beryl-texas-damage-updates-rain/", "the Texas Tribune"),
    "ftc": A("https://www.federalregister.gov/documents/2024/08/22/2024-18519/trade-regulation-rule-on-the-use-of-consumer-reviews-and-testimonials", "FTC rule on consumer reviews and testimonials"),
    "schema": A("https://developers.google.com/search/docs/appearance/structured-data/local-business", "Google’s LocalBusiness structured data guide"),
    "psi": A("https://pagespeed.web.dev/", "PageSpeed Insights"),
}

REDESIGN = "/blog/signs-your-website-needs-a-redesign/"
HOMEPAGE = "/blog/what-makes-a-homepage-convert/"
MISTAKES = "/blog/10-website-mistakes-costing-customers/"
L = lambda href, text: f'<a href="{href}">{text}</a>'  # noqa: E731

POSTS = [
    # ------------------------------------------------------------------ post 1: redesign scorecard
    {
        "slug": "signs-your-website-needs-a-redesign",
        "date": "2026-05-21",
        "modified": "2026-11-28",
        "title": "Signs Your Website Needs a Redesign: A 12-Point Scorecard for Houston and The Woodlands Businesses",
        "seo_title": "Signs Your Website Needs a Redesign: 12-Point Scorecard",
        "desc": "Does your website need a redesign or just a repair? A 12-point scorecard for Houston and The Woodlands businesses, with tests, costs and what to keep.",
        "category": "Web design",
        "icons": ["Google", "Search Console", "Google Analytics"],
        "art": "b2",
        "hero": "browser",
        "hero_alt": "Illustration of a browser window for a website redesign scorecard for Houston and The Woodlands businesses",
        "related": ["how-much-does-a-website-cost-the-woodlands", "website-redesign-without-losing-seo-rankings", "website-maintenance-cost-houston"],
        "sections": [
            (None, f"""<p>Three or more failures on the scorecard below means you need a redesign. One or two usually means you need a repair, and a good repair costs a fraction of a rebuild.</p>
<p>That’s the whole verdict. The rest of this page is how to score your own site honestly, from a phone, in about fifteen minutes, without a sales rep in the room.</p>
<p><b>Short answer:</b> your website needs a redesign when its problems are structural: it fails Google’s Core Web Vitals on mobile, you can’t edit it yourself, it runs on software that no longer gets security updates, it doesn’t have a page for each service and town you want to rank in, or it no longer describes what your business actually sells. Cosmetic complaints alone rarely justify one.</p>
<p>We build and rebuild sites for businesses across The Woodlands, Spring, Conroe and the rest of Greater Houston, so we have an obvious bias toward new websites. Keep that in mind. It’s also why we’d rather tell you when a $600 fix will do.</p>"""),

            ("How do I know if my website needs a redesign?", f"""<p>Score it. A feeling that the site “looks old” is real information, but it’s the weakest signal on the list, and it’s the one owners and web designers both overweight.</p>
<p>Each of the twelve checks below is pass or fail. Give yourself a point for each fail. Some fails count double because they can’t be patched: if you can’t edit your own site, or the platform underneath it is out of support, every other fix gets harder and more expensive.</p>
<!--fig:scorecard-->
<p>How to read the score:</p>
<ul>
<li><b>0 to 2 points:</b> repair what failed. Don’t let anyone talk you into a rebuild.</li>
<li><b>3 to 5 points:</b> get two quotes, one for a refresh and one for a redesign, and compare them against what the fails are costing you.</li>
<li><b>6 or more:</b> the site is working against you. Patching it is throwing good money after bad.</li>
</ul>
<p>If you’re mostly failing on mistakes like broken forms, a phone number you can’t tap or stale hours, read our {L(MISTAKES, '10 website mistakes that cost customers')} first. Those are fixes, and plenty of them take an afternoon.</p>"""),

            ("The 15-minute test, done from a phone in a parking lot", f"""<p>Don’t judge your website from the big monitor in your office. That’s the one screen your customers aren’t using. {SRC['pew']} puts smartphone ownership at 91% of U.S. adults, and 16% of adults are “smartphone dependent,” with no home broadband at all.</p>
<p>So take your phone outside, turn off Wi-Fi, and run this in order:</p>
<!--fig:test-->
<p>A few notes on what you’re looking for.</p>
<p><b>The search.</b> Type the way a customer would, like “ac repair Spring TX” or “family dentist The Woodlands,” not your business name. If you don’t appear in the map results or the first page, that’s a fail on check 7, and it may be a Google Business Profile issue more than a website issue. Our guide to {L('/blog/rank-in-google-map-pack-houston/', 'ranking in the Google map pack')} covers the profile side.</p>
<p><b>The speed test.</b> Paste your homepage into {SRC['psi']} and look at the top section, the one labeled with real-user data. That’s what Google measures. The lab score below it (the big number from 0 to 100) bounces around from run to run, and sales emails love to quote it.</p>
<p><b>The form.</b> Fill it out like a customer and time how long until the email lands, and where it lands. If it goes to spam or never shows up, stop reading this and go fix that today.</p>
<p><b>Search Console.</b> If nobody has ever set up Google Search Console for your domain, that alone tells you something about how the current site was built and handed over.</p>"""),

            ("Twelve signs, grouped by what each one costs you", f"""<p>The checks fall into four groups. The first group costs you customers this week. The last group costs you slowly, which is why owners live with it for years.</p>
<h3>Signs that lose customers who already found you</h3>
<p><b>1. It fails Core Web Vitals on mobile.</b> Google’s thresholds for a “good” page are a Largest Contentful Paint of 2.5 seconds or less, an Interaction to Next Paint of 200 milliseconds or less, and a Cumulative Layout Shift of 0.1 or less, measured at the 75th percentile of real visits, per {SRC['cwv']}. INP replaced the older First Input Delay metric in 2024, and a lot of sites that passed before don’t pass now.</p>
<!--fig:vitals-->
<p>One failing page can be fixed with image compression and a lighter plugin or two. A site where every template fails, usually because of a page builder that loads a megabyte of scripts on every page, is a rebuild. Our post on {L('/blog/how-fast-should-your-website-load/', 'how fast your website should load')} goes into the fixes.</p>
<p><b>2. It’s hard to use on a phone.</b> Pinching to zoom, menus that cover the screen, buttons too small to hit with a thumb. {SRC['target']} sets a minimum of 24 by 24 CSS pixels for tap targets, and we’d go bigger for the phone button. Check whether the phone number is a tappable link, too. If the mobile layout was bolted onto a desktop design years ago, it usually shows.</p>
<p><b>3. Chrome shows a warning before your site loads.</b> If your site still runs on plain HTTP, this one became urgent in October 2026. {SRC['chrome']} says Chrome 154 turns on “Always Use Secure Connections” by default, which means Chrome asks the visitor’s permission before the first visit to a public site without HTTPS. That’s a warning screen between your ad click and your homepage. A certificate is a fix, not a redesign, unless the old site can’t run on HTTPS without breaking.</p>
<h3>Signs that keep you invisible</h3>
<p><b>4. The mobile version has less content than the desktop version.</b> Older “mobile sites” and some themes hide text on small screens. {SRC['mfi']} is blunt: “Only the content shown on the mobile site is used for indexing.” Whatever your phone layout hides, Google treats as missing.</p>
<p><b>5. One “Services” page lists everything.</b> If you do water heaters, drain cleaning and repiping, and all three share one page with a bulleted list, you’re asking one page to rank for three different searches. It won’t. Each service you want to be found for needs its own page.</p>
<p><b>6. The site never names the towns you serve.</b> A business in The Woodlands that also wants work in Spring, Conroe, Magnolia and Tomball needs those places on the site in a way that helps a real person. See our {L('/blog/power-of-local-landing-pages/', 'guide to local landing pages')} for how to do this without spammy city-swap pages.</p>
<p><b>7. You don’t show up for your main service plus your town.</b> This is the outcome of the previous three, and of a thin Google Business Profile. If {L('/blog/why-isnt-my-website-showing-up-on-google/', 'your website isn’t showing up on Google')} at all, start there before you rebuild anything.</p>
<h3>Signs the site has stopped being yours</h3>
<p><b>8. You can’t change your own hours, prices or photos.</b> If a holiday-hours update means emailing a developer and waiting a week, that’s a double-point fail. Your site will drift out of date, because nobody pays $95 an hour to fix a typo.</p>
<p><b>9. You don’t control the domain, hosting or logins.</b> Also double. If the domain is registered in your old designer’s name, fix that before anything else. We wrote a whole post on {L('/blog/get-website-domain-back-from-web-designer/', 'getting your domain back from a web designer')}.</p>
<p><b>10. The software is out of support.</b> Many small-business WordPress sites still run on old PHP versions. Per {SRC['php']}, PHP 8.1 and earlier no longer get security fixes, and PHP 8.2’s security support ends December 31, 2026. A site that breaks when the host upgrades PHP is a site living on borrowed time. And if your “website” was one of the free sites built inside Google Business Profile, it’s already gone: those shut down March 5, 2024, and the redirects to Maps stopped June 10, 2024, according to {SRC['gbpsites']}.</p>
<h3>Signs it no longer matches the business</h3>
<p><b>11. It describes the company you were five years ago.</b> New services aren’t on it. Old ones you quit still are. The team page shows two people who left. The photos are stock images of a family in a kitchen that is clearly not in Texas.</p>
<p><b>12. You’d rather text a prospect than send them the link.</b> It’s an honest test. If you hesitate before sharing your own website with a $40,000 prospect, they’ll feel the same hesitation when they see it.</p>
<div class="bp-tbl"><table>
<thead><tr><th>Sign</th><th>How to check in five minutes</th><th>Usually means</th></tr></thead>
<tbody>
<tr><td>Fails Core Web Vitals</td><td>PageSpeed Insights, real-user section, mobile tab</td><td>Repair if one page; redesign if every template fails</td></tr>
<tr><td>Hard to use on a phone</td><td>Phone, Wi-Fi off, try to call and fill the form one-handed</td><td>Repair if small; redesign if the layout is desktop-first</td></tr>
<tr><td>HTTP warning in Chrome</td><td>Look for “Not secure” in the address bar</td><td>Repair (certificate and redirects)</td></tr>
<tr><td>Less content on mobile</td><td>Compare a page on phone vs. desktop</td><td>Redesign if the theme hides content by design</td></tr>
<tr><td>One page for all services</td><td>Count your service pages against your services</td><td>Refresh (add pages) or redesign if structure can’t grow</td></tr>
<tr><td>No town names</td><td>Search your site for the towns you serve</td><td>Refresh</td></tr>
<tr><td>Not ranking for service + town</td><td>Search like a customer, off your own Wi-Fi</td><td>Depends on the other checks</td></tr>
<tr><td>Can’t edit it yourself</td><td>Try to change your hours</td><td>Redesign</td></tr>
<tr><td>Don’t own domain or logins</td><td>Look up your domain’s registrar account</td><td>Fix ownership first, then decide</td></tr>
<tr><td>Out-of-support software</td><td>Ask your host which PHP and CMS versions you run</td><td>Repair if it updates cleanly; redesign if it breaks</td></tr>
<tr><td>Describes the old business</td><td>Read every page out loud</td><td>Refresh</td></tr>
<tr><td>Embarrassed to share it</td><td>Be honest</td><td>Redesign, usually</td></tr>
</tbody></table></div>"""),

            ("Redesign, refresh or repair: which one do you actually need?", f"""<p>These three words get used loosely, and the confusion costs owners money. A repair fixes something broken. A refresh keeps the site’s structure and platform but updates the content, photos, pages and look. A redesign rebuilds the structure, usually on a new platform.</p>
<!--fig:refresh-->
<p>A refresh is the right call more often than agencies admit. If your platform is modern and editable, the site is fast, and the main problem is that the content is thin and the photos are from 2019, you need a writer, a photographer and a few new pages. You don’t need a new site.</p>
<p>A redesign earns its cost when the problems are in the foundation. A theme that can’t pass Core Web Vitals, a builder only one developer knows how to use, or a site map that can’t grow into service and area pages: you can’t paint over those.</p>
<p>Here’s a rough sense of effort for typical fixes, so you can tell when a quote for a “redesign” is really a stack of small repairs.</p>
<!--fig:effort-->
<p>Add up the repair hours for your fails. If the total gets close to the price of a rebuild, rebuild, because you’ll end up with a site you can actually maintain.</p>"""),

            ("Signs that don’t mean you need a redesign", f"""<p>Some reasons owners give for redesigning are worth pushing back on.</p>
<p><b>You’re bored of it.</b> You look at your website far more than any customer does. Customers see it once or twice before they call. Boredom isn’t a business case.</p>
<p><b>A competitor just redesigned.</b> Theirs may be prettier and slower. Run their site through the same fifteen-minute test before you panic.</p>
<p><b>Traffic dipped for a month.</b> Houston businesses have strong seasons. AC companies fall off a cliff in November, roofers spike after hail and hurricanes, and pool builders go quiet in January. Compare this month to the same month last year, not to last month.</p>
<p><b>An automated report gave you a scary score.</b> Those emails with “87 critical SEO errors” are lead generation for the sender. Most of the “errors” are noise. The checks on this page are the ones that move calls.</p>
<p><b>You’re not on page one for “Houston plumber.”</b> Nobody in Conroe searches that, and a single-truck plumber in Montgomery County won’t outrank directory sites and the biggest shops for it. Rank for the services and towns you actually serve.</p>"""),

            ("What does a website redesign cost in Houston and The Woodlands in 2026?", f"""<p>Most small-business rebuilds in The Woodlands and Houston land between $3,000 and $15,000 in 2026, with ecommerce and custom features pushing past $20,000. A refresh on a platform you keep typically costs a fraction of that, depending on how many pages are being added or rewritten.</p>
<p>Our {L('/blog/how-much-does-a-website-cost-the-woodlands/', 'website cost guide for The Woodlands')} breaks those numbers down line by line, and {L('/blog/website-maintenance-cost-houston/', 'what website maintenance costs in Houston')} covers the yearly side that most quotes leave out.</p>
<p>Two things we’d budget for that owners forget. First, photography: a half day with a local photographer at your shop, office or job sites beats any stock library, and it does more for trust than any design trend. Second, copy. If the words on the new site are the words from the old site, you bought a new frame for the same picture. Our post on {L('/blog/website-copy-that-sells/', 'website copy that sells')} is a decent place to start writing.</p>
<p>And if you’re thinking about doing it yourself, read {L('/blog/wordpress-vs-wix-vs-squarespace-vs-webflow-small-business/', 'our platform comparison')} before you pick one. Moving platforms twice is the most expensive way to build a website.</p>"""),

            ("How to redesign without losing the Google rankings you already have", f"""<p>The scariest redesign outcome is a new site that looks great and gets half the calls, because every old page that ranked now returns a 404. It happens a lot. Here’s an illustrative picture of how it plays out over a year.</p>
<!--fig:relaunch-->
<p>The protection is boring and specific:</p>
<ol>
<li>Export every URL from the old site and from Search Console’s pages report before anything changes.</li>
<li>Map each old URL to its new home and set up 301 redirects. Every one, including old blog posts and PDF menus.</li>
<li>Keep the page titles and headings that already rank, unless you have a reason to change them.</li>
<li>Copy over your conversion tracking (GA4 events for calls and forms) and test it on the new site before launch day.</li>
<li>Update the website link in your Google Business Profile and any ad campaigns.</li>
<li>Submit the new sitemap in Search Console and watch the pages report weekly for the first two months.</li>
</ol>
<p>Our full checklist lives in {L('/blog/website-redesign-without-losing-seo-rankings/', 'how to redesign a website without losing SEO rankings')}. Don’t launch on a Friday, and don’t launch during your busy season. A Woodlands HVAC company relaunching in June is asking for trouble.</p>"""),

            ("A redesign brief you can hand to any web designer", f"""<p>The best way to get comparable quotes is to give every designer the same one-page brief. Ours would cover:</p>
<ul>
<li>Your scorecard results from this page, with the fails circled.</li>
<li>The one action you want visitors to take (call, book, request a quote) and the second-best action.</li>
<li>Every service you want a page for, ranked by profit, and every town you want to be found in.</li>
<li>Who needs to edit the site after launch, and what they need to change most often.</li>
<li>Your domain registrar, host and logins, confirmed in your name.</li>
<li>What tracking must work on day one: tap-to-call clicks, form submissions, booked appointments.</li>
<li>A deadline that avoids your busy season.</li>
</ul>
<p>Then judge proposals on the questions they ask you. A designer who asks about your best customers and your slow months is more useful than one who opens with color palettes. And when you get to the homepage, our {L(HOMEPAGE, 'scroll-by-scroll guide to a homepage that converts')} is the page to hand them.</p>
<p>If you’d like a senior strategist to look at your scorecard and say if it calls for a repair, a refresh or a rebuild, <a href="/contact/">get in touch</a>. Tell us about the business and what you want the site to do, and we’ll build a plan around that.</p>"""),
        ],
        "faq": [
            ("How often should a small business redesign its website?",
             "There’s no fixed schedule, though many small-business sites need a full rebuild every four to six years because platforms, phones and Google’s standards move. A better trigger is the scorecard: rebuild when the problems are structural, like failing Core Web Vitals on every template, software out of support, or a site you can’t edit. In between, refresh content and photos every year or so."),
            ("How long does a website redesign take for a small business in Houston?",
             "A typical small-business redesign takes six to twelve weeks from kickoff to launch, and the biggest variable is usually the owner’s time for content, photos and approvals rather than the build itself. Sites with many service and area pages, ecommerce or custom integrations take longer. Plan the launch for your slow season, since Houston businesses with summer or storm peaks shouldn’t relaunch in the middle of them."),
            ("Will redesigning my website hurt my SEO?",
             "It can if old URLs disappear without redirects, page titles change for no reason, or content gets cut. Handled properly, a redesign usually helps. Export every old URL, map each one to a new page with a 301 redirect, keep the headings that already rank, move your tracking over, update your Google Business Profile link, and watch Search Console closely for the first two months after launch."),
            ("Can I redesign my business website myself on Wix or Squarespace?",
             "Yes, if the business gets most customers from referrals and you have time to write good copy and take real photos. Builder templates handle speed, mobile layout and security reasonably well now. Where DIY sites usually fall short is structure: one page per service and town, redirects from the old site, and conversion tracking. If search is a main source of leads, get help with those parts."),
            ("What is the difference between a website refresh and a redesign?",
             "A refresh keeps your current platform and structure and updates what’s on it: copy, photos, colors, a few new service or town pages. A redesign rebuilds the structure, usually on a new platform, with a new site map and templates. A refresh suits a site that’s fast and editable but stale. A redesign suits a site whose foundation is slow, locked down or out of support."),
        ],
        "figures": {
            "scorecard": {
                "type": "checklist",
                "title": "The 12-point website redesign scorecard",
                "sub": "One point per fail. Items 8 and 9 count double.",
                "items": ["Passes Core Web Vitals on mobile", "Easy to call and fill the form one-handed", "Loads on HTTPS with no Chrome warning", "Mobile shows the same content as desktop", "One page per service you sell", "Names the towns you serve", "Ranks for your service plus town", "You can edit hours, prices and photos (x2)", "Domain and logins are in your name (x2)", "Software is in support and updates cleanly"],
                "alt": "Checklist scorecard of signs a business website needs a redesign for Houston and The Woodlands owners",
                "caption": "Checks 11 and 12 (does it describe today’s business, would you proudly share it) are judgment calls. Score them honestly.",
            },
            "test": {
                "type": "steps",
                "title": "The 15-minute website test",
                "sub": "Done on your phone, Wi-Fi off, the way a customer in Spring or Conroe would",
                "steps": [["Search like a customer", "Your main service plus your town, not your business name."], ["Open your site", "Count the seconds until you could call or read the headline."], ["Try to call", "Is the number tappable and the right one?"], ["Send the form", "Time it, and check where the email lands."], ["Run the speed test", "PageSpeed Insights, real-user data, mobile."], ["Check Search Console", "Is it set up, and are pages indexed?"]],
                "alt": "Six steps to test whether a small business website in Houston or The Woodlands needs a redesign",
                "caption": "Write down each pass or fail as you go. That list is your scorecard.",
            },
            "vitals": {
                "type": "stats",
                "title": "Google’s bar for a “good” page",
                "stats": [["2.5 s", "Largest Contentful Paint or less"], ["200 ms", "Interaction to Next Paint or less"], ["0.1", "Cumulative Layout Shift or less"], ["75th", "Percentile of real visits measured"]],
                "note": "Source: web.dev, Core Web Vitals",
                "alt": "Core Web Vitals thresholds used to judge whether a Houston business website needs a redesign",
                "caption": "Check the real-user section of PageSpeed Insights, mobile tab. The 0 to 100 lab score is a different thing.",
            },
            "refresh": {
                "type": "compare",
                "title": "Refresh or full redesign?",
                "left": {"title": "A refresh is enough when", "items": ["Platform is modern and you can edit it", "Mobile pages pass Core Web Vitals", "Domain and logins are yours", "Problem is stale copy and photos", "You need a few new pages"]},
                "right": {"title": "A redesign pays off when", "items": ["Every template fails speed tests", "Only one developer can make changes", "Software is out of support", "Structure can’t grow service and town pages", "Mobile hides content from Google"]},
                "alt": "Comparison of a website refresh versus a full redesign for small businesses in Houston and The Woodlands",
                "caption": "Most sites with three or more structural fails belong on the right.",
            },
            "effort": {
                "type": "bars",
                "title": "Typical effort for common website fixes",
                "sub": "Hours of skilled work, rough midpoints",
                "items": [["Update hours, phone, team page", 1, "1 hr"], ["Install SSL and fix redirects", 3, "2-4 hrs"], ["Compress images, trim plugins", 6, "4-8 hrs"], ["Add one service or town page", 6, "4-8 hrs"], ["Rebuild mobile navigation", 20, "15-25 hrs"], ["Move to a new theme or platform", 60, "40-80+ hrs"]],
                "highlight": [5],
                "note": "Illustrative example. Real hours depend on the site and who built it.",
                "alt": "Bar chart of hours needed for common website fixes versus a redesign for Houston and The Woodlands businesses",
                "caption": "If your list of repairs adds up to the bottom bar, you’re pricing a redesign anyway.",
            },
            "relaunch": {
                "type": "columns",
                "title": "Organic leads after a careless relaunch",
                "sub": "Monthly leads from Google search, relaunch in month 4, no redirects",
                "labels": ["M1", "M2", "M3", "M4", "M5", "M6", "M7", "M8", "M9", "M10"],
                "values": [70, 72, 68, 40, 35, 38, 45, 52, 58, 64],
                "highlight": [3, 4],
                "y_label": "Leads",
                "note": "Illustrative example. With redirects mapped, the dip is usually small and short.",
                "alt": "Column chart of organic leads dropping after a website redesign without redirects for a Houston business",
                "caption": "Recovering lost rankings can take most of a year. Redirects take an afternoon.",
            },
        },
    },

    # ------------------------------------------------------------------ post 2: homepage anatomy
    {
        "slug": "what-makes-a-homepage-convert",
        "date": "2025-07-17",
        "modified": "2026-11-28",
        "title": "What Makes a Homepage Convert? A Scroll-by-Scroll Guide for Houston and The Woodlands Businesses",
        "seo_title": "What Makes a Homepage Convert? Scroll-by-Scroll Guide",
        "desc": "What makes a homepage convert: the first phone screen, seven blocks in order, proof, forms and service areas, with examples for Houston and The Woodlands.",
        "category": "Web design",
        "icons": ["Google Analytics", "Google Business Profile", "Google"],
        "art": "b4",
        "hero": "layout",
        "hero_alt": "Illustration of a homepage layout that converts for businesses in Houston and The Woodlands",
        "related": ["landing-pages-101", "website-copy-that-sells", "social-proof-reviews-testimonials"],
        "sections": [
            (None, f"""<p>Your homepage gets about one phone screen to do its job. On most iPhones that’s roughly 390 pixels wide. Everything a visitor needs to decide whether to stay has to fit in that rectangle, above a thumb.</p>
<p>Most homepages we see in Houston spend that screen on a stock photo, a logo, and a headline like “Excellence in Every Detail.” Then they wonder why the contact page gets so few visits.</p>
<p><b>Short answer:</b> a homepage converts when a visitor on a phone can tell from the first screen what you do, where you do it and how to reach you, then finds proof and one obvious next step as they scroll. For a local business in Houston or The Woodlands, that means a specific headline, the towns you serve, a tappable phone number, real reviews and a short form.</p>
<p>This guide goes down the page one block at a time. It’s about the homepage only. If you’re still deciding whether the whole site needs rebuilding, start with our {L(REDESIGN, 'website redesign scorecard')}.</p>"""),

            ("What makes a homepage convert?", f"""<p>Clarity, mostly. The highest-converting homepages we’ve worked on are rarely the most designed ones. They answer three questions in order, fast: am I in the right place, can I trust these people, and what do I do now?</p>
<p>Two pieces of research shape how we lay a homepage out.</p>
<!--fig:attention-->
<p>{SRC['nng']} found that people spent about 57% of their page-viewing time above the fold and 74% in the first two screenfuls. People do scroll. They just give the top of the page most of their attention, so the first screen has to carry the message on its own.</p>
<p>And the screen is a phone. {SRC['pew']} reports 91% of U.S. adults own a smartphone. On the service-business sites we manage, mobile is usually the majority of homepage visits, and it’s even more lopsided on nights and weekends, when a water heater fails or the AC quits. Design the phone version first and let the desktop version spread out from it. Our post on {L('/blog/mobile-first-design-houston-service-businesses/', 'mobile-first design for Houston service businesses')} covers the layout details.</p>"""),

            ("The first screen: four things or it fails", f"""<p>Before anyone scrolls, the first screen on a phone needs to show four things. Miss one and you lose a chunk of visitors who would have called.</p>
<!--fig:firstscreen-->
<p><b>A headline that says what you do.</b> Plain words, the ones a customer would type. Clever slogans make the visitor do the work.</p>
<!--fig:headlines-->
<p><b>Where you work.</b> A subhead that names your area does two jobs: it tells a visitor in Kingwood they’re in the right place, and it confirms to a visitor in Pearland that you don’t serve them, which saves you a wasted call. “Serving The Woodlands, Spring, Conroe and Magnolia” is enough.</p>
<p><b>One primary button, plus the phone number.</b> For most service businesses the primary action is “Call” or “Get a quote,” and the phone number should be a tap-to-call link. Make it big. {SRC['target']} sets a 24 by 24 pixel minimum for tap targets; we’d make your call button several times that.</p>
<p><b>A proof line.</b> One line of evidence right under the button: your Google rating and review count, years in business, or a license number. Short and specific.</p>
<p>What can go: autoplay video that delays the page, a rotating slider (visitors rarely wait for slide three), and a full-screen photo that pushes the headline below the fold. Background photos are fine if the text over them passes {SRC['contrast']} of 4.5 to 1. White text on a sunny photo of a Houston roofline usually doesn’t.</p>"""),

            ("Scroll-by-scroll: the seven blocks of a homepage that converts", f"""<p>Below the first screen, the order matters more than the design. This is the sequence we use for most local service businesses, from a dental office near Market Street to a roofer in Cypress.</p>
<!--fig:blocks-->
<h3>1. The first screen</h3>
<p>Covered above. Headline, area, call button, proof line.</p>
<h3>2. Services, as doors</h3>
<p>Show your main services as cards or a short list, each linking to its own page. Four to eight is usually right. This block does more for SEO than any other on the homepage, because it sends visitors and Google to pages that can each rank for one service. If you only have one “Services” page, that’s a bigger problem than the homepage; our guide to {L('/blog/power-of-local-landing-pages/', 'local landing pages')} explains why.</p>
<h3>3. Proof</h3>
<p>Real reviews with first names and towns, a few project photos, logos of known clients if you’re allowed to use them. Put it here, right after services, because that’s where doubt shows up. More on what kind of proof works in a minute.</p>
<h3>4. How it works</h3>
<p>Three or four steps from first call to finished job. “Call or book online. We confirm a two-hour window. Upfront price before we start. Work guaranteed for a year.” This block quietly answers the objections nobody asks out loud, like whether you’ll show up and whether the price will change.</p>
<h3>5. Service area</h3>
<p>The towns you serve, with links to area pages if you have them. A simple map helps here.</p>
<h3>6. A short story about you</h3>
<p>Two or three sentences and a real photo of the owner or team. Local businesses win on being local. “Family-owned in Tomball since 2011” beats a paragraph about passion and quality.</p>
<h3>7. The ask, again</h3>
<p>A closing block that repeats the primary action with a short form and the phone number. Many visitors scroll to the bottom before deciding. Give them something to do when they get there.</p>
<div class="bp-tbl"><table>
<thead><tr><th>Block</th><th>Its job</th><th>Example for a Houston-area business</th><th>Common mistake</th></tr></thead>
<tbody>
<tr><td>First screen</td><td>Right place, how to act</td><td>“AC repair in The Woodlands and Spring. Same-day service.” + Call button</td><td>Slogan headline over a stock photo</td></tr>
<tr><td>Services</td><td>Route visitors to the right page</td><td>Six cards: AC repair, heating, installs, duct cleaning, maintenance plans, indoor air</td><td>Unlinked bullet list</td></tr>
<tr><td>Proof</td><td>Answer “can I trust them?”</td><td>Three Google reviews with towns, 4.8 stars from 312 reviews</td><td>Anonymous quotes, or none</td></tr>
<tr><td>How it works</td><td>Remove fear of the unknown</td><td>Book, confirm window, upfront price, warranty</td><td>Skipped entirely</td></tr>
<tr><td>Service area</td><td>Confirm “do you come to me?”</td><td>Map plus links to Conroe, Magnolia, Tomball pages</td><td>Only the street address</td></tr>
<tr><td>About</td><td>Make it human and local</td><td>Owner photo, one line on history</td><td>Three paragraphs of “our mission”</td></tr>
<tr><td>Closing ask</td><td>Catch the scroll-to-the-bottom crowd</td><td>Four-field form + phone number</td><td>Footer with no call to action</td></tr>
</tbody></table></div>
<p>The example numbers in that table are placeholders. Use yours, and keep them current, since a review count that hasn’t changed since 2023 looks worse than no count at all.</p>"""),

            ("How many calls to action should a homepage have?", f"""<p>One primary action, repeated, and one secondary action for people who aren’t ready.</p>
<p>For a plumber, the primary is “Call now” and the secondary might be “Book online.” For a med spa, the primary is “Book a consultation” and the secondary is “See pricing.” For a commercial contractor, the primary is “Request a bid” and calls matter less.</p>
<p>What kills conversions is five buttons of equal weight in the first screen: call, email, book, chat, “learn more.” Visitors hesitate, then leave. Decide which action is worth the most to you and make every other option visibly smaller.</p>
<p>Repeat the primary action three or four times down the page, usually after services, after proof and at the bottom. A sticky call bar at the bottom of the phone screen works well for emergency trades. It’s overkill for an interior designer.</p>"""),

            ("Should a local business homepage list the areas it serves?", f"""<p>Yes. It helps visitors and it helps Google understand where you work.</p>
<!--fig:area-->
<p>Keep it honest. List the towns you actually take jobs in, matching the service area on your Google Business Profile. If you’re based in The Woodlands and you happily drive to Spring, Conroe, Magnolia, Tomball and Montgomery, list those. Don’t list Sugar Land and Pearland just to catch searches you’ll turn down.</p>
<p>A storefront business, like a restaurant or a dental office, should show its address, hours and a map near the bottom, and mark them up with {SRC['schema']} so the details are easy for Google to read. A service-area business without a public address can skip the street address and lean on town names instead. Our post on {L('/blog/the-woodlands-spring-conroe-address-local-seo/', 'The Woodlands, Spring and Conroe addresses and local SEO')} explains the mailing-address mess north of Houston and how to handle it.</p>"""),

            ("Proof that converts in Houston (and proof that doesn’t)", f"""<p>Proof is where most homepages are weakest. The usual version is three quotes with no last names, signed “Happy Customer.” Nobody believes those.</p>
<p>Proof that works is specific and checkable:</p>
<ul>
<li>Your Google rating and review count, linked to your profile so visitors can check it.</li>
<li>Two or three real reviews with first name, last initial and town (“Maria G., Kingwood”).</li>
<li>Photos from your own jobs. A before-and-after of a slab leak repair in a Katy kitchen does more than any stock image.</li>
<li>License numbers for licensed trades in Texas, which customers can look up with the state.</li>
<li>Known client logos, with permission.</li>
</ul>
<p>Keep it clean. The {SRC['ftc']} bans fake reviews and testimonials, including ones from people who never used your business, and it bans suppressing negative reviews. Cherry-picking your best real reviews for the homepage is fine. Writing them yourself is not. Our post on {L('/blog/social-proof-reviews-testimonials/', 'social proof, reviews and testimonials')} covers how to collect the good ones, and {L('/blog/complete-guide-google-reviews/', 'the complete guide to Google reviews')} covers getting more of them.</p>"""),

            ("Homepage forms: how short is short enough?", f"""<p>For a local service business, four fields usually does it: name, phone, email and a box for “what do you need?” Add a dropdown for service type if it helps your team route the lead. Every field after that should have to justify itself.</p>
<p>Skip the CAPTCHA puzzle if you can and use invisible spam protection instead. Say what happens next right under the button: “We call back within one business hour.” Then do it. A form that converts and a team that calls back the next afternoon have still lost the job, which is why we wrote a whole post on {L('/blog/speed-to-lead-response-time-follow-up-crm/', 'speed to lead')}.</p>
<p>And test where the form goes. A surprising number of homepage forms send to an old employee’s inbox or straight to spam. That’s mistake number one in our {L(MISTAKES, 'list of website mistakes costing customers')}.</p>"""),

            ("What to measure after you change your homepage", f"""<p>Don’t judge a homepage by looks or by how long people stay on it. Judge it by how many visitors take the action you care about. Here’s an illustrative month for a local service business:</p>
<!--fig:funnel-->
<p>Set up these events in GA4 before you change anything, so you have a baseline:</p>
<ul>
<li>Clicks on the tap-to-call link.</li>
<li>Form submissions (the thank-you page view or the form submit event).</li>
<li>Clicks from the homepage into each service page.</li>
<li>Scroll depth, to see whether people reach your proof block.</li>
</ul>
<p>Our guide to {L('/blog/track-form-submissions-phone-calls-ga4-google-ads/', 'tracking forms and phone calls in GA4')} walks through the setup.</p>
<p>Change one thing at a time and give it at least a few weeks. Houston seasonality will fool you otherwise. If you change your headline in late May and calls jump, that might be your headline, or it might be the first 95-degree week. Compare against the same period last year when you can.</p>
<p>Here’s a pattern we see on scroll-depth reports, shown with illustrative numbers. It’s why the proof block belongs high on the page.</p>
<!--fig:scroll-->"""),

            ("Should ads go to the homepage or a landing page?", f"""<p>Usually a landing page. If someone searched “water heater replacement Conroe” and clicked your ad, sending them to a homepage that talks about everything you do makes them hunt. A page about water heater replacement in Conroe, with the same call button and proof, converts better. Our {L('/blog/landing-pages-101/', 'landing pages 101')} post covers how to build those.</p>
<p>The homepage is for people who already know your name: referrals, people who saw your truck on Research Forest, people who searched your business after seeing your Google profile. That’s a lot of visitors, and they’re usually warm. Don’t make them work.</p>
<p>If you want a senior strategist to go through your homepage block by block and tell you what to change first, <a href="/contact/">get in touch</a>. Tell us about the business and your goals and we’ll put together a plan that fits.</p>"""),
        ],
        "faq": [
            ("What should be on the homepage of a small business website?",
             "A clear headline saying what you do, the towns or area you serve, a tap-to-call phone number and one primary button in the first phone screen. Below that: links to each service page, real reviews and photos, a short how-it-works section, your service area, a line about who you are, and a short form at the bottom. Keep hours and contact details current and consistent with your Google Business Profile."),
            ("How long should a homepage be for a local service business?",
             "Long enough to cover the seven blocks: first screen, services, proof, how it works, service area, a short about section and a closing call to action. On a phone that’s often eight to twelve screens of scrolling, and that’s fine. Length isn’t the problem. Waffle is. Each block should be short, and the most important information belongs in the first two screens, where most attention goes."),
            ("Should I put prices on my business homepage?",
             "If your prices are predictable, a starting price or a range on the homepage tends to filter out bad-fit leads and build trust. Service businesses with variable jobs can show a diagnostic or trip fee, financing options, or typical ranges instead. Avoid fake precision. If you show a price, keep it current, because a homepage price that’s two years old creates an argument on the first call."),
            ("Do homepage sliders and carousels hurt conversions?",
             "Usually they do more harm than good. Most visitors never see slides beyond the first one, the extra images slow the page on mobile, and automatic rotation can move content while someone is trying to read or tap. A single, clear first screen with one message and one button almost always works better. If you have several messages, put them in the services block below."),
            ("What is a good conversion rate for a small business homepage in Houston?",
             "There isn’t a reliable universal number, because homepage traffic mixes job seekers, existing customers and vendors with real prospects. Measure your own baseline first: calls plus form submissions divided by homepage visits, tracked in GA4 over a few months. Then improve it one change at a time, and compare against the same season last year, since Houston demand swings with heat, storms and holidays."),
        ],
        "figures": {
            "attention": {
                "type": "stats",
                "title": "Why the first phone screen carries the load",
                "stats": [["57%", "Viewing time above the fold"], ["74%", "Viewing time in first two screens"], ["91%", "U.S. adults with a smartphone"], ["16%", "Adults with phone-only internet"]],
                "note": "Sources: Nielsen Norman Group (2018); Pew Research Center (survey Feb-Jun 2025)",
                "alt": "Statistics on above-the-fold attention and smartphone use for homepage design in Houston and The Woodlands",
                "caption": "People scroll, but they give the top of the page most of their attention, mostly on phones.",
            },
            "firstscreen": {
                "type": "checklist",
                "title": "The first phone screen checklist",
                "sub": "Everything here should be visible before the visitor scrolls",
                "items": ["Headline in plain words: what you do", "The towns or area you serve", "One primary button (call, book or quote)", "Tap-to-call phone number", "A proof line: rating, years, or license", "Readable text over any photo", "No autoplay video or slider", "Loads fast on cellular data"],
                "alt": "Checklist for the first mobile screen of a homepage that converts for Houston and The Woodlands businesses",
                "caption": "Test it on your own phone with Wi-Fi off, standing outside.",
            },
            "headlines": {
                "type": "compare",
                "title": "Homepage headlines: vague vs. specific",
                "left": {"title": "Vague (makes visitors work)", "items": ["Excellence in every detail", "Your trusted partner", "Solutions for modern living", "Quality you can count on", "Welcome to our website"]},
                "right": {"title": "Specific (converts)", "items": ["AC repair in The Woodlands and Spring", "Family dentist near Market Street", "Roof replacement after storms, Cypress to Katy", "Pool builder for Montgomery County", "Same-day plumbing in Kingwood and Humble"]},
                "alt": "Comparison of vague and specific homepage headlines for local businesses in Houston and The Woodlands",
                "caption": "If the headline would fit any company in any city, rewrite it.",
            },
            "blocks": {
                "type": "steps",
                "title": "Seven homepage blocks, in order",
                "sub": "The sequence we use for most local service businesses",
                "steps": [["First screen", "What, where, call button, proof line."], ["Services", "Cards that link to each service page."], ["Proof", "Real reviews, photos, rating."], ["How it works", "Three or four steps, no surprises."], ["Service area + about", "Towns you serve, who you are."], ["Closing ask", "Short form and phone number."]],
                "alt": "Steps showing the order of homepage sections that convert for businesses in Houston and The Woodlands",
                "caption": "Service area and about can share a block on smaller sites.",
            },
            "area": {
                "type": "map",
                "title": "Name the towns you actually serve",
                "sub": "Example service area for a business based in The Woodlands",
                "highlight": ["The Woodlands", "Spring", "Conroe", "Magnolia", "Tomball", "Montgomery", "Shenandoah"],
                "note": "Illustrative example. Match the towns to your Google Business Profile service area.",
                "alt": "Map of an example homepage service area around The Woodlands, Spring, Conroe and Magnolia near Houston",
                "caption": "Listing towns you won’t drive to brings in calls you’ll have to turn down.",
            },
            "funnel": {
                "type": "funnel",
                "title": "One month of homepage visitors",
                "stages": [["Homepage visits", "2,000"], ["Scroll past first screen", "1,300"], ["Click a service or proof", "520"], ["Call or form submit", "70"], ["Booked job", "28"]],
                "note": "Illustrative example",
                "alt": "Funnel of homepage visitors to calls and booked jobs for a local service business in Houston",
                "caption": "Track each step in GA4 so you know which one to fix first.",
            },
            "scroll": {
                "type": "columns",
                "title": "How far homepage visitors scroll",
                "sub": "Share of visitors who reach each block",
                "labels": ["Screen 1", "Services", "Proof", "How it works", "Area", "About", "Form"],
                "values": [100, 68, 52, 40, 33, 28, 24],
                "highlight": [0, 2],
                "y_label": "% of visitors",
                "note": "Illustrative example. Check your own scroll-depth report.",
                "alt": "Column chart of homepage scroll depth by section for a business website in The Woodlands",
                "caption": "Fewer than a quarter reach the bottom form here, so the first screen and proof do most of the selling.",
            },
        },
    },

    # ------------------------------------------------------------------ post 3: mistakes triage
    {
        "slug": "10-website-mistakes-costing-customers",
        "date": "2025-07-10",
        "modified": "2026-11-28",
        "title": "10 Website Mistakes Costing Houston Small Businesses Customers (and How to Check Each One)",
        "seo_title": "10 Website Mistakes That Cost Small Businesses Customers",
        "desc": "Ten website mistakes costing Houston and The Woodlands small businesses customers in 2026, ranked by damage, with a 5-minute check and fix for each.",
        "category": "Web design",
        "icons": ["Google", "Google Analytics", "Google Business Profile"],
        "art": "b6",
        "hero": "tools",
        "hero_alt": "Illustration of tools for fixing website mistakes that cost small businesses in Houston and The Woodlands customers",
        "related": ["turn-your-website-into-a-lead-machine", "google-ads-not-converting-clicks-no-calls", "track-form-submissions-phone-calls-ga4-google-ads"],
        "sections": [
            (None, f"""<p>Most website mistakes that cost a small business customers are invisible from the office. The site looks fine on the desktop where it was approved. The problems live on a phone, in a spam folder, in a Chrome warning, or in a Google search you never run.</p>
<p><b>Short answer:</b> the website mistakes costing Houston small businesses the most customers in 2026 are contact forms that never arrive, phone numbers that can’t be tapped, slow mobile pages, missing HTTPS, stale hours and details, no clear next step, thin service and town pages, weak proof, broken tracking and out-of-date software. Most take minutes to check.</p>
<p>This page is a triage list, ranked roughly by how much money each mistake leaks. Each one has a quick check you can run yourself and the usual fix. Pull your site up on your phone and go down the list.</p>
<p>If you fail most of them, you may be past fixing; our {L(REDESIGN, 'redesign scorecard')} will tell you.</p>"""),

            ("What are the most common website mistakes small businesses make?", f"""<p>Here’s the ranking, from the mistakes that lose customers who were ready to buy down to the ones that quietly limit growth.</p>
<!--fig:ranked-->
<p>The top of the list is weighted toward the moment someone has already decided to contact you. Those visitors cost you the most to lose: you paid for the click or earned the ranking, and they were ready. Mistakes lower on the list hurt too, just more slowly.</p>
<div class="bp-tbl"><table>
<thead><tr><th>#</th><th>Mistake</th><th>Five-minute check</th><th>Typical fix time</th></tr></thead>
<tbody>
<tr><td>1</td><td>Form emails never arrive</td><td>Submit your own form, check inbox and spam</td><td>1-3 hours</td></tr>
<tr><td>2</td><td>Phone number can’t be tapped, or is wrong</td><td>Tap it on your phone from every page</td><td>Under an hour</td></tr>
<tr><td>3</td><td>Slow on mobile</td><td>PageSpeed Insights, mobile, real-user data</td><td>A day to a rebuild</td></tr>
<tr><td>4</td><td>No HTTPS, or mixed content</td><td>Look for “Not secure” in Chrome</td><td>1-4 hours</td></tr>
<tr><td>5</td><td>Stale hours, prices or people</td><td>Read the site against your GBP and price sheet</td><td>An hour</td></tr>
<tr><td>6</td><td>No clear next step</td><td>Can you tell what to do within five seconds?</td><td>A few hours</td></tr>
<tr><td>7</td><td>One page for every service and town</td><td>Count service and area pages</td><td>Ongoing</td></tr>
<tr><td>8</td><td>Weak or fake-looking proof</td><td>Are reviews real, recent and named?</td><td>An afternoon</td></tr>
<tr><td>9</td><td>Tracking that doesn’t work</td><td>Check GA4 for call and form events</td><td>2-4 hours</td></tr>
<tr><td>10</td><td>Out-of-date software</td><td>Ask your host for PHP and plugin versions</td><td>Hours to a rebuild</td></tr>
</tbody></table></div>
<p>Fix times are our rough experience on typical small-business sites, not quotes.</p>"""),

            ("Mistakes 1 to 3: losing people who already decided to call", f"""<h3>1. The contact form sends to nowhere</h3>
<p>This is the most expensive mistake on the list, because it’s silent. The form says “Thanks, we’ll be in touch,” the visitor waits, and the email went to an old employee’s inbox, a full mailbox, or spam.</p>
<p>Email delivery got stricter. {SRC['gmail']} says Gmail began requiring bulk senders to authenticate mail in February 2024 and started ramping up enforcement on non-compliant traffic in November 2025, including temporary and permanent rejections. Your website’s form isn’t a bulk sender, but forms that send from something like “wordpress@yoursite.com” through a cheap shared server, with no SPF or DKIM records for the domain, are exactly the kind of mail filters get suspicious of.</p>
<!--fig:formtest-->
<p><b>Fix:</b> send form notifications through an authenticated email service (an SMTP plugin connected to your Google Workspace or Microsoft 365 account, or a transactional email service), set up SPF and DKIM for your domain, and send each lead to two people. Also save every submission in the website’s database or your CRM, so a lost email isn’t a lost lead.</p>
<h3>2. The phone number can’t be tapped, or it’s the wrong number</h3>
<p>On a phone, a number that isn’t a tap-to-call link means the visitor has to memorize it, switch apps and dial. Some won’t. Check every page, including the header, footer and contact page. Phone numbers inside images can’t be tapped at all.</p>
<p>The other version of this mistake is a mismatch: one number in the header, a different one in the footer, a third on your Google Business Profile, and an old one from before you switched carriers. Customers call whichever one they see, and some of those go nowhere.</p>
<!--fig:phones-->
<p>Call tracking is worth doing, and it doesn’t have to wreck your local SEO. Our guide to {L('/blog/call-tracking-which-ads-make-phone-ring/', 'call tracking')} covers the setup that keeps your main number consistent.</p>
<h3>3. It’s slow on a phone</h3>
<p>Google’s “good” thresholds are a Largest Contentful Paint of 2.5 seconds or less, an Interaction to Next Paint of 200 milliseconds or less, and a Cumulative Layout Shift of 0.1 or less, measured on real visits, per {SRC['cwv']}. Run your homepage and your most visited service page through {SRC['psi']} and look at the mobile tab’s real-user section.</p>
<p>The usual culprits on small-business sites: uncompressed photos straight off a phone (5 MB each), a page builder loading scripts on every page, chat widgets, review widgets and three different tracking tags. Our post on {L('/blog/how-fast-should-your-website-load/', 'how fast your website should load')} covers the fixes in order of payoff.</p>"""),

            ("Mistakes 4 to 6: the trust killers", f"""<h3>4. No HTTPS, which now means a warning screen</h3>
<p>For years, an HTTP site just got a small “Not secure” label in the address bar. That changed. {SRC['chrome']} says Chrome 154, released in October 2026, turns on “Always Use Secure Connections” by default, so Chrome asks the user’s permission before the first visit to a public site without HTTPS. The warning says attackers could see or change information on the page. Few people click through that to book a plumber.</p>
<p><b>Check:</b> load your site in Chrome and look at the address bar. Then click through a few inner pages and your contact form. A site can have a certificate and still load images or scripts over HTTP (“mixed content”), which can trigger warnings on those pages.</p>
<p><b>Fix:</b> most hosts include free certificates. Install one, redirect every HTTP address to HTTPS, and update internal links. It’s usually a couple of hours.</p>
<h3>5. Stale hours, prices, people and promotions</h3>
<p>The footer still says © 2021. The holiday hours from last December are still up. The team page shows a hygienist who left. The “summer special” banner is running in November.</p>
<p>Each of these tells a visitor nobody’s minding the store, and some of them cause real problems. Hours on your site that disagree with your Google Business Profile send people to a locked door.</p>
<p>Houston adds a twist: storms. When Hurricane Beryl hit in July 2024, CenterPoint faced about 2.26 million outages at the peak, per {SRC['beryl']}. Businesses that put a simple banner on their site (“We’re open, phones are working, generators on site” or “Closed until power returns”) answered the question every customer had. Our {L('/blog/hurricane-season-marketing-playbook-houston-the-woodlands/', 'hurricane season marketing playbook')} covers what to have ready.</p>
<p><b>Fix:</b> put a recurring reminder on the calendar on the first of each month. Read the homepage, contact page and footer against your Google Business Profile. Fifteen minutes.</p>
<h3>6. No clear next step</h3>
<p>Give a stranger your site on their phone and ask them what you want them to do. If they need more than five seconds, or they say “contact you, I guess,” you have this problem.</p>
<p>The fix is one primary action per page (call, book or request a quote), visible in the first screen and repeated down the page. Our {L(HOMEPAGE, 'scroll-by-scroll guide to a homepage that converts')} lays out the order block by block, and {L('/blog/turn-your-website-into-a-lead-machine/', 'turning your website into a lead machine')} applies the same idea to the rest of the site.</p>"""),

            ("Mistakes 7 and 8: why Google and customers pass you over", f"""<h3>7. One page trying to rank for every service and every town</h3>
<p>A single “Services” page with a list of twelve things you do can’t rank for twelve different searches. Neither can a contact page that says “serving Greater Houston.” People search for a specific service in a specific place, like “drain cleaning Humble” or “pediatric dentist Cypress,” and Google tends to show the page that matches.</p>
<!--fig:towns-->
<p><b>Check:</b> list the services that make you the most money and the towns you want work in. Count how many have their own page. For most small-business sites we review, the answer is “almost none.”</p>
<p><b>Fix:</b> build pages for your top services first, then for the towns that matter, each with something genuinely local on it: projects there, drive times, neighborhood details. Avoid copying one page and swapping the town name. Our {L('/blog/power-of-local-landing-pages/', 'guide to local landing pages')} and the {L('/blog/local-seo-checklist-the-woodlands/', 'local SEO checklist for The Woodlands')} go into detail.</p>
<h3>8. Proof that’s thin, old or fake-looking</h3>
<p>Three anonymous testimonials from 2019 are almost worse than none. Visitors want to see real people, recent dates and specifics.</p>
<p>Keep it honest, too. The {SRC['ftc']} prohibits fake reviews and testimonials, including reviews from people who didn’t actually have an experience with the business, and it bars using threats or false accusations to suppress negative reviews. Picking your best real reviews for the homepage is fine. Writing a few yourself isn’t. Our post on the {L('/blog/fake-reviews-rule-local-businesses/', 'FTC fake reviews rule for local businesses')} spells out what that means day to day.</p>
<p><b>Fix:</b> pull five recent Google reviews with first names and towns, add photos from real jobs, show your rating and review count with a link to your profile, and update the selection every quarter.</p>"""),

            ("Mistakes 9 and 10: the ones you can’t see until it’s too late", f"""<h3>9. Tracking that doesn’t track</h3>
<p>If you can’t say how many calls and form leads your website produced last month, you can’t tell whether any change helped. You also can’t tell whether your Google Ads are working, which is how businesses end up {L('/blog/google-ads-not-converting-clicks-no-calls/', 'paying for clicks that never call')}.</p>
<p>A common one: the site still has only the old Universal Analytics tag. {SRC['ua']} says standard Universal Analytics properties stopped processing data on July 1, 2023, and the properties themselves were removed the week of July 1, 2024. A site with only that tag has been collecting nothing for years.</p>
<p><b>Check:</b> open GA4, go to Reports, then Engagement, then Events. You want to see events for tap-to-call clicks and form submissions, marked as key events. If you see only page views, the setup isn’t finished. Our guide to {L('/blog/track-form-submissions-phone-calls-ga4-google-ads/', 'tracking form submissions and phone calls in GA4 and Google Ads')} walks through it.</p>
<h3>10. Software nobody has updated</h3>
<p>Old WordPress plugins and themes are how small-business sites get hacked. A hacked site can redirect visitors to spam, get flagged with a browser warning, or quietly add junk pages that Google indexes under your name.</p>
<p>The server matters too. Per {SRC['php']}, PHP 8.1 and older no longer get security updates, and PHP 8.2’s security support ends December 31, 2026. When hosts retire old PHP versions, sites built on abandoned plugins tend to break.</p>
<!--fig:deadlines-->
<p><b>Check:</b> log in and look for pending updates. Ask your host which PHP version the site runs. If nobody has logged in for a year, assume there’s work to do.</p>
<p><b>Fix:</b> back up, update in a staging copy, test the forms and phone links, then push live. Or pay someone monthly to do it; our post on {L('/blog/website-maintenance-cost-houston/', 'website maintenance costs in Houston')} covers what that should cost.</p>"""),

            ("How often should you check your website for these mistakes?", f"""<p>Run the full list once a quarter, and run the first two checks every month. Form and phone problems tend to appear after something else changes, like a new email provider, a plugin update, a new hire or a carrier switch. Nobody connects the change to the drop in leads for weeks.</p>
<!--fig:monthly-->
<p>Put it on someone’s calendar by name. In our experience, website checks that belong to “everyone” belong to no one.</p>
<p>A couple of warnings before you start fixing. Don’t change ten things in one week, or you won’t know which fix helped. And watch for seasonality: a Houston pool company that fixes its form in March will see leads jump regardless, because it’s March.</p>
<p>If the list turned up more than you want to handle, a senior strategist on our team can sort out what to fix first and what can wait. <a href="/contact/">Get in touch</a> and tell us about your business and goals, and we’ll put together a plan.</p>"""),
        ],
        "faq": [
            ("Why am I getting website traffic but no calls or leads?",
             "The usual causes are a contact form whose emails never arrive, a phone number that can’t be tapped on mobile, a slow mobile page, or traffic landing on pages without a clear next step. Sometimes the traffic itself is wrong, like visitors from outside your service area or job seekers. Check that calls and forms are tracked in GA4 first, then test the form and phone link yourself."),
            ("Why are my website contact form submissions going to spam?",
             "Most often the form sends email from your web server using an address like wordpress@ your domain without SPF or DKIM authentication, which mail filters distrust, and Gmail has tightened enforcement since November 2025. Route form notifications through an authenticated sending service tied to your business email, add SPF and DKIM records for your domain, and store every submission in a database or CRM as backup."),
            ("Does an HTTP website without SSL hurt a small business in 2026?",
             "Yes, more than before. Since Chrome 154 in October 2026, Chrome turns on Always Use Secure Connections by default and shows a warning screen before a visitor’s first trip to a public site without HTTPS. That warning sits between your ads or search listing and your page, and many people turn back. Most hosts offer free certificates, so the fix usually takes a couple of hours."),
            ("How often should a small business check its website for problems?",
             "Test your contact form and tap-to-call links every month, and run a fuller review of speed, content, hours, proof, tracking and software updates every quarter. Also test right after any change to your email provider, phone carrier, hosting, plugins or staff, since those changes often break forms or numbers quietly. Assign the job to one named person so it actually happens."),
            ("Should my website phone number match my Google Business Profile in Houston?",
             "Your main business number should be consistent across your website, Google Business Profile and directories. If you use call tracking on the website, use dynamic number insertion so the tracking number swaps in for visitors while the real number stays in the page code, and if you put a tracking number on your Business Profile, make it the primary number and list your main line as an additional number."),
        ],
        "figures": {
            "ranked": {
                "type": "bars",
                "title": "Website mistakes ranked by how much they leak",
                "sub": "Relative damage to leads on a typical local service site",
                "items": [["1. Form emails never arrive", 100, "Severe"], ["2. Phone not tappable or wrong", 90, "Severe"], ["3. Slow on mobile", 75, "High"], ["4. No HTTPS warning", 70, "High"], ["5. Stale hours and info", 55, "Medium"], ["6. No clear next step", 55, "Medium"], ["7. No service or town pages", 50, "Slow leak"], ["8. Weak proof", 45, "Slow leak"], ["9. Broken tracking", 35, "Hidden"], ["10. Old software", 30, "Hidden, risky"]],
                "highlight": [0, 1],
                "note": "Illustrative example based on our experience, not a measured study.",
                "alt": "Bar chart ranking website mistakes that cost small businesses customers in Houston and The Woodlands",
                "caption": "The top two lose people who already decided to contact you, which makes them the most expensive.",
            },
            "formtest": {
                "type": "steps",
                "title": "Test your contact form the right way",
                "sub": "Takes five minutes; do it monthly",
                "steps": [["Use a phone", "Wi-Fi off, like a customer would."], ["Submit a real-looking lead", "Personal Gmail address, your cell number."], ["Time the email", "It should land in a minute or two."], ["Check spam and promotions", "On every inbox that should get it."], ["Check the backup", "Is the entry saved in the site or CRM?"]],
                "alt": "Five steps to test a small business website contact form in Houston and The Woodlands",
                "caption": "If any step fails, treat it as an emergency. Every day it stays broken is lost leads.",
            },
            "phones": {
                "type": "compare",
                "title": "Phone numbers on your website",
                "left": {"title": "Costs you calls", "items": ["Number in an image, not tappable", "Different numbers in header and footer", "Tracking number hard-coded everywhere", "Old number still on the contact page", "No number at all on mobile"]},
                "right": {"title": "Keeps calls coming", "items": ["Tap-to-call link on every page", "One main number, matching your GBP", "Dynamic swap for tracking numbers", "Checked after every carrier change", "Big call button on mobile"]},
                "alt": "Comparison of phone number mistakes and fixes on small business websites in Houston and The Woodlands",
                "caption": "Dial every number on your site at least once a quarter.",
            },
            "deadlines": {
                "type": "stats",
                "title": "Website deadlines that already passed or are close",
                "stats": [["2023", "Universal Analytics stopped collecting (July 1)"], ["Nov ’25", "Gmail steps up sender enforcement"], ["Oct ’26", "Chrome 154 warns on HTTP sites"], ["Dec 31", "PHP 8.2 security support ends, 2026"]],
                "note": "Sources: Google Analytics help, Google Workspace, Google Chrome blog, php.net",
                "alt": "Key 2023 to 2026 website deadlines for small business websites in Houston and The Woodlands",
                "caption": "Each one turns a site that seemed fine into a site that quietly stopped working.",
            },
            "towns": {
                "type": "map",
                "title": "Searches happen town by town",
                "sub": "A Woodlands-only site misses customers searching in nearby towns",
                "highlight": ["The Woodlands", "Spring", "Conroe", "Tomball", "Kingwood", "Humble", "Cypress"],
                "note": "Illustrative example. Build pages only for towns you actually serve.",
                "alt": "Map of towns near The Woodlands and Houston where a small business needs its own local pages",
                "caption": "Someone searching in Kingwood rarely clicks a page that only mentions The Woodlands.",
            },
            "monthly": {
                "type": "checklist",
                "title": "The monthly 10-minute website check",
                "sub": "Assign it to one person by name",
                "items": ["Submit the contact form, confirm delivery", "Tap every phone number on mobile", "Hours match Google Business Profile", "No expired promotions or old dates", "Address bar shows HTTPS on all pages", "GA4 shows calls and form events this month", "No pending plugin or theme updates", "Homepage loads quickly on cellular"],
                "alt": "Monthly website checklist to catch mistakes that cost small businesses customers in Houston and The Woodlands",
                "caption": "Ten minutes a month is cheaper than finding out from a customer.",
            },
        },
    },
]
