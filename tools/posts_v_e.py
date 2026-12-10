"""Batch 22 (module v_e): three niche posts for Houston and The Woodlands businesses: pediatric practices, personal
trainers and tattoo studios.

Research, pediatric post: AAP Bright Futures periodicity schedule (prenatal visit, newborn, 3-5 days, 1, 2, 4, 6, 9,
12, 15, 18, 24 and 30 months); Texas HHS CHIP Perinatal page (unborn children covered up to 202% FPL, baby moves to
Medicaid or CHIP at birth, most CHIP Perinatal infants qualify for Medicaid, apply at YourTexasBenefits.com, 15
business days to process); Texas Family Resources page (Children's Medicaid and CHIP "low-cost or free"; Texas Health
Steps covers children with Medicaid from birth through age 20); AHA news on AHA v. Becerra (OCR tracking rule vacated
June 20, 2024; HHS dropped its appeal Aug. 29, 2024); HIPAA Journal on Texas HB 300 (marketing use of PHI needs
authorization; broad covered-entity definition; penalties up to $5,000 / $25,000 / $250,000 per violation); Google's
personalized advertising policy (health is a sensitive category: no customer match, no remarketing lists, no
lookalikes); Search Engine Land on Meta's tiered health and wellness data restrictions; FTC final rule on fake reviews
(announced August 2024, effective Oct. 21, 2024).

Research, personal trainer post: BLS Occupational Outlook Handbook (median pay $47,160 in May 2025, about 388,400 jobs,
15% self-employed, 7% growth 2025-35, certification usually required); The Woodlands Township Order No. 020-09 park
fees, amended Dec. 4, 2024 (Fitness Instructor Permit, Recreation Center indoor and parks, $200 per month); Township
park rules Order No. 019-09 (Section F(v) no selling services in Township facilities without permit; fines up to $500
per day); City of Houston HPARD rules (Rule 211.4 no paid business in parks without written consent; Rule 121.8 no
participation fee without Director's permission, plus 10% of gross); Memorial Park Conservancy group exercise permit
(exists; fees not quoted because the posted form is from 2021); Google Business Profile guidelines (service-area
businesses hide home address; individual practitioners; coworking/shared-space rules; no extra words in names); Meta
personal health and appearance ad standard (weight-loss before-and-after images non-compliant; no negative
self-perception); FTC Endorsement Guides FAQ (results must be typical or generally expected results disclosed).
Left out: whether Texas licenses personal trainers (couldn't find an official statement), Instagram/TikTok length
limits.

Research, tattoo post: Texas DSHS tattoo and body piercing licensing page (license required; permanent cosmetics count
as tattooing; minors only to cover an existing tattoo with a parent or guardian deciding it's in the child's best
interest; some cities stricter); 25 TAC 229.403 via Cornell LII ($900 two-year tattoo-only studio license; $450 for a
temporary location of up to seven days; licenses for one or two years; license displayed at temporary location); 25 TAC
229.406 (clients 18+, photo ID with date of birth, no one who appears intoxicated, records kept two years); DSHS license
verification page; Villain Arts Houston show page (Houston Tattoo Arts Festival, June 11-13, 2027, NRG Center, hours);
Click2Houston on the 2026 festival at Reliant Center (formerly NRG Center) (through Aug. 2, 2026); Meta Advertising Standards (cosmetic procedures
18+ targeting; personal health and appearance before-and-after rules); Google Business Profile bookings help page;
Square help on adding an Instagram Book Now button (one action button at a time); Google's prohibited and restricted
content policy for reviews; FTC fake reviews rule. We found no tattoo-specific rule in Google Ads policies or Meta's
Advertising Standards, so the post says that and treats flags as our experience. No Texas statute on tattoo deposits
was found, so deposit policy is framed as practice, not law.
"""

A = lambda url, name: f'<a href="{url}" target="_blank" rel="noopener">{name}</a>'  # noqa: E731

SRC = {
    # pediatric post
    "aap": A("https://www.aap.org/en/practice-management/care-delivery-approaches/periodicity-schedule/", "the AAP’s Bright Futures periodicity schedule"),
    "chipp": A("https://www.hhs.texas.gov/node/72936", "Texas HHS"),
    "famres": A("https://familyresources.texas.gov/index.php/health-wellness/childrens-health-care", "Texas Family Resources"),
    "aha": A("https://www.aha.org/news/headline/2024-08-29-hhs-will-not-appeal-aha-court-victory-online-tracking-case", "the American Hospital Association"),
    "hb300": A("https://www.hipaajournal.com/what-is-texas-hb-300/", "HIPAA Journal’s summary of Texas HB 300"),
    "gpers": A("https://support.google.com/adspolicy/answer/143465?hl=en", "Google’s personalized advertising policy"),
    "metahw": A("https://searchengineland.com/meta-ads-restrictions-health-wellness-campaigns-453094", "Search Engine Land"),
    "ftcrev": A("https://www.ftc.gov/news-events/news/press-releases/2024/08/federal-trade-commission-announces-final-rule-banning-fake-reviews-testimonials", "the FTC’s rule on fake reviews"),
    # trainer post
    "bls": A("https://www.bls.gov/ooh/personal-care-and-service/fitness-trainers-and-instructors.htm", "the Bureau of Labor Statistics"),
    "twfees": A("https://www.thewoodlandstownship-tx.gov/files/assets/main/v/1/parks-amp-recreation/documents/parks-amp-pathways/township-order-020-09-approved.pdf", "The Woodlands Township’s park fee order"),
    "twrules": A("https://www.thewoodlandstownship-tx.gov/files/assets/main/v/1/parks-amp-recreation/documents/parks-amp-pathways/park-rules-amended-order-no-019-09.pdf", "the Township’s park rules"),
    "hpard": A("https://311.houstontx.gov/parks/pdfs/HPARDRulesAndRegulations.pdf", "Houston Parks and Recreation’s rules"),
    "mpc": A("https://www.memorialparkconservancy.org/wp-content/uploads/2021/11/FitnessPermit2021.pdf", "Memorial Park Conservancy"),
    "gbpguide": A("https://support.google.com/business/answer/3038177?hl=en", "Google’s Business Profile guidelines"),
    "metaph": A("https://transparency.meta.com/policies/ad-standards/objectionable-content/personal-health-and-appearance", "Meta’s personal health and appearance standard"),
    "ftcend": A("https://www.ftc.gov/business-guidance/resources/ftcs-endorsement-guides-what-people-are-asking", "the FTC’s Endorsement Guides FAQ"),
    # tattoo post
    "dshs": A("https://www.dshs.texas.gov/tattoo-piercing/licensing.aspx", "Texas DSHS"),
    "tac403": A("https://law.cornell.edu/regulations/texas/25-Tex-Admin-Code-SS-229-403", "25 TAC §229.403"),
    "tac406": A("https://law.cornell.edu/regulations/texas/25-Tex-Admin-Code-SS-229-406", "25 TAC §229.406"),
    "dshsver": A("https://www.dshs.texas.gov/tattoo-body-piercing-studios/license-verification-tattoo-body-piercing-studios", "DSHS license verification page"),
    "villain": A("https://villainarts.com/shows/houston-tx/", "Villain Arts"),
    "k2": A("https://www.click2houston.com/news/local/2026/08/01/houston-tattoo-convention-brings-centuries-of-ink-history-to-nrg-center/", "Click2Houston"),
    "metaads": A("https://transparency.meta.com/policies/ad-standards/", "Meta’s Advertising Standards"),
    "metacos": A("https://transparency.meta.com/policies/ad-standards/content-specific-restrictions/cosmetic-procedures-and-wellness", "Meta’s cosmetic procedures standard"),
    "gbook": A("https://support.google.com/business/answer/7475773?hl=en", "Google’s bookings help page"),
    "square": A("https://squareup.com/help/us/en/article/7389-receive-appointment-bookings-through-instagram-and-facebook", "Square’s help page"),
    "grev": A("https://support.google.com/contributionpolicy/answer/7400114?hl=en", "Google’s review content policy"),
}

L = lambda href, text: f'<a href="{href}">{text}</a>'  # noqa: E731

POSTS = [
    # ------------------------------------------------------------------ post 1: pediatric practice
    {
        "slug": "pediatric-practice-marketing-houston",
        "title": "Pediatric Practice Marketing in Houston and The Woodlands",
        "seo_title": "Pediatric Practice Marketing in Houston & The Woodlands",
        "desc": "How Houston and The Woodlands pediatric practices win new families: prenatal visits, OB referrals, after-hours info, Medicaid/CHIP, HIPAA-safe ads, reviews.",
        "category": "Healthcare",
        "icons": ["Google Business Profile", "Google Ads", "Meta"],
        "art": "b5",
        "hero": "medical",
        "hero_alt": "Illustration of a medical office for pediatric practice marketing in Houston and The Woodlands",
        "related": ["hipaa-compliant-marketing-healthcare-houston", "medical-practice-marketing-houston", "urgent-care-clinic-marketing-houston"],
        "sections": [
            (None, f"""<p>Picture a first-time parent in Spring, 34 weeks along, sitting on the couch with a phone and a list from the delivery hospital that says “choose a pediatrician before you deliver.” She types “pediatrician near me accepting new patients,” opens three Google profiles, and reads reviews until midnight. Your practice gets one shot at that search, and it happens months before the baby has a single appointment.</p>
<p><b>The short answer:</b> pediatric practice marketing in Houston and The Woodlands works best when it reaches parents before the baby arrives. That means a prenatal or meet-the-doctor visit page, a Google Business Profile with accurate insurance and after-hours details, steady referral relationships with OB offices and delivery hospitals, HIPAA-safe ad tracking, and a constant trickle of new reviews.</p>
<p>A pediatric patient is also unusually valuable. Families tend to stay for years, and the younger sibling usually follows. So the job is to win the first decision well, then make it easy to stay. This guide is organized around how parents actually decide, from the third trimester to the 2 a.m. fever.</p>
<!--fig:visits-->"""),

            ("How do new parents in Houston choose a pediatrician?", f"""<p>In roughly this order, from what we see in healthcare search accounts: they ask their OB or friends for names, they search Google to check those names (and find a few more), they filter hard on insurance and location, they read reviews, and then they call or book a prenatal visit with one or two practices.</p>
<!--fig:journey-->
<p>Two things about that path matter for your marketing. First, most of it happens without you. The parent compares your Business Profile, your website and your reviews against two or three others, and you never know you lost. Second, the filters are practical. A parent in Magnolia isn’t driving to the Medical Center for a 2-week weight check, and a parent on CHIP isn’t booking a practice whose website never says which plans it takes.</p>
<p>The prenatal visit is your best tool here. {SRC['aap']} lists a prenatal visit as the first column on the schedule, before the newborn exam. If your practice offers one (in person, virtual or a group open house), give it its own page, its own booking link and its own button on your Business Profile. A parent who has met your doctor is far less likely to pick someone else from a list in the hospital.</p>"""),

            ("The searches that matter, and the ones to block", f"""<p>Pediatric search volume around Houston is spread across dozens of phrases. Most of them carry one of four intents: a new parent shopping, a family moving to the area, a parent who needs a sick visit today, or someone who isn’t a patient at all.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Search type</th><th>Examples</th><th>What the page should answer</th></tr></thead>
<tbody>
<tr><td>New parent</td><td>“pediatrician accepting new patients the woodlands,” “newborn pediatrician katy,” “pediatrician prenatal visit spring tx”</td><td>Accepting newborns? Prenatal visit? Which hospitals do you round at?</td></tr>
<tr><td>New to the area</td><td>“pediatrician near bridgeland,” “pediatrician cypress tx,” “pediatrician conroe texas”</td><td>Location, hours, insurance, how fast you can see a new patient</td></tr>
<tr><td>Sick today</td><td>“same day sick visit pediatrician,” “pediatrician open saturday,” “pediatric after hours near me”</td><td>Same-day slots, weekend hours, nurse line, when to go to the ER instead</td></tr>
<tr><td>Coverage filter</td><td>“pediatrician that accepts medicaid near me,” “pediatrician chip houston”</td><td>The exact plans you accept, in plain words</td></tr>
<tr><td>Not a patient</td><td>“pediatrician salary texas,” “pediatric residency houston,” “pediatric nurse jobs”</td><td>Nothing. Block these in ads.</td></tr>
</tbody></table></div>
<p>For Google Ads, start with phrase and exact match on the first four groups, and add negative keywords from day one: <i>jobs, salary, residency, fellowship, careers, nurse, CME, assistant, school, veterinarian, pediatric dentist</i> (unless you are one) and <i>pediatric surgeon</i>. We also exclude searches for big hospital system names unless the practice is affiliated, because those clicks rarely book.</p>
<p>Sample ad copy for the new-parent group:</p>
<p><i>Headline: Pediatrician in The Woodlands | Now Accepting Newborns | Book a Prenatal Visit<br>Description: Meet our doctors before your due date. Same-day sick visits, Saturday hours and a 24/7 nurse line. Most major plans accepted.</i></p>
<p>Only say “Saturday hours” or “24/7 nurse line” if both are true every week. Parents test those claims at the worst possible moment.</p>"""),

            ("Hospital and OB referral relationships still drive the first visit", f"""<p>Search gets you found. A recommendation from the OB who delivered the baby often decides it. Practices that do well in The Woodlands, Kingwood and Katy usually have a short list of OB offices, midwives, doulas and lactation consultants who know them by name.</p>
<p>Keep it simple and human. Drop off a stack of “new parent” cards with your prenatal visit link and a QR code. Offer to speak at a delivery hospital’s childbirth or newborn-care class if the hospital runs them and allows it. Send a short thank-you note when a referral books (without patient details; more on that below). And make sure the newborn nursery staff at the hospitals where your doctors round can find your phone number fast.</p>
<p>Track it. Add a “How did you hear about us?” question to new-patient intake with a dropdown that lists your top referral sources by name. In six months you’ll know which three offices send most of your newborns, and you can spend your drop-off time there.</p>
<!--fig:map-->
<p>Geography matters more than usual in pediatrics. The fastest-growing family areas around Houston sit along the Grand Parkway: Cypress and Bridgeland, Katy and Fulshear, Conroe and Magnolia north of The Woodlands. Our post on {L('/blog/houston-growth-corridors-new-customers-2027/', 'Houston’s growth corridors')} covers where new rooftops are going in, and the guide to {L('/blog/new-mover-marketing-the-woodlands-houston/', 'new mover marketing')} explains how to reach families in their first months at a new address, when they’re choosing every doctor at once.</p>"""),

            ("After-hours and sick visits: say exactly what you offer", f"""<p>Plenty of Houston families find their pediatrician because of a fever on a Friday night. They search, see an urgent care, see your practice, and pick the one that clearly says it can help. If you have same-day sick slots, weekend hours or a nurse triage line, put them everywhere: your homepage, your Business Profile description, your ads and your hold message.</p>
<p>Your Business Profile hours need care. Set regular hours exactly as you staff them, then use special hours for every holiday, including the ones a busy office forgets, like the Friday after Thanksgiving. If the office closes for a hurricane or a freeze, update the profile that morning. A parent who drives to a dark office during a storm week doesn’t forget.</p>
<p>Write a short “Where to go” page: call us for these, use our after-hours line for these, go to the ER for these. It helps families, it cuts unnecessary calls, and it tends to rank for exactly the late-night questions parents type. If you run a walk-in or extended-hours clinic, our {L('/blog/urgent-care-clinic-marketing-houston/', 'urgent care marketing guide')} covers wait-time messaging that carries over well.</p>"""),

            ("Does your Houston pediatric practice accept Medicaid or CHIP? Say so clearly", f"""<p>A big share of Texas kids are covered by Children’s Medicaid or CHIP, which Texas describes as low-cost or free coverage for children who qualify, per {SRC['famres']}. Texas Health Steps covers checkups for children with Medicaid from birth through age 20. If your practice accepts those plans, that’s a reason to choose you, and you should say it in plain words.</p>
<p>New parents often meet the system before birth. CHIP Perinatal covers unborn children of pregnant women who don’t qualify for Medicaid, with household income up to 202% of the federal poverty level, and after birth the baby moves to Medicaid or CHIP depending on family income, per {SRC['chipp']}. Most of those infants end up on Medicaid. So a parent who needs a pediatrician that takes their baby’s plan is searching for it before delivery, the same as everyone else.</p>
<p>What an insurance page should show:</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Put this on the page</th><th>Why it matters</th></tr></thead>
<tbody>
<tr><td>Each Medicaid and CHIP health plan you’re credentialed with, by name</td><td>Parents choose a plan, not “Medicaid.” Generic wording reads like a no.</td></tr>
<tr><td>Commercial plans you’re in network with, by name</td><td>Same reason. “Most major plans” is fine in an ad, weak on the page.</td></tr>
<tr><td>Whether each doctor is taking new patients on each plan</td><td>Saves your front desk a dozen calls a week.</td></tr>
<tr><td>A date it was last updated</td><td>Plans change; a dated list earns trust.</td></tr>
<tr><td>Spanish version, if your staff can serve Spanish-speaking families</td><td>A large share of Houston families search in Spanish.</td></tr>
</tbody></table></div>
<p>Keep plan names current; panels open and close, and an out-of-date list sends a family to the front desk only to hear no. If Spanish-language families are part of your patient base, our guide to {L('/blog/hispanic-marketing-houston-spanish-ads-seo/', 'Spanish-language ads and SEO in Houston')} covers how to do it properly rather than running the site through a translator.</p>"""),

            ("HIPAA-safe tracking: what a pediatric site can and can’t send to ad platforms", f"""<p>Pediatric websites collect sensitive information by design: a child’s name, a symptom, a parent’s phone number. Tracking pixels and analytics tags can pick that up if nobody configures them carefully. This is where we see more risk than anywhere else in healthcare marketing.</p>
<p>The federal picture shifted in 2024. A court in the Northern District of Texas vacated the part of the HHS Office for Civil Rights tracking bulletin that treated an IP address on certain public pages as protected health information, and HHS dropped its appeal on Aug. 29, 2024, per {SRC['aha']}. That did not make tracking on patient portals, appointment request forms or symptom pages safe. Those still carry real risk, and Texas adds its own layer: HB 300 requires authorization to use protected health information for marketing and defines covered entities broadly, with penalties that can reach $250,000 per violation for intentional misuse for financial gain, per {SRC['hb300']}.</p>
<!--fig:tracking-->
<p>The ad platforms have tightened too. Health is a sensitive category under {SRC['gpers']}, which means no remarketing lists, no customer match and no lookalike audiences for health-related ads. Meta has rolled out tiered data restrictions for health and wellness advertisers that can limit what website events you can send or optimize for, per {SRC['metahw']}. In practice, a pediatric practice should plan campaigns around location, search intent and broad parent audiences, and count conversions with privacy-safe methods.</p>
<!--fig:setup-->
<p>Our full write-up on {L('/blog/hipaa-compliant-marketing-healthcare-houston/', 'HIPAA-compliant marketing for Houston healthcare practices')} covers business associate agreements, server-side tagging and what to ask your website vendor. If you only do one thing this month, open your appointment request form, submit a test, and check which third-party scripts fire on the thank-you page. Then fix it with your vendor and your compliance lead.</p>"""),

            ("Reviews: how to ask, and how to reply without confirming a patient", f"""<p>Parents read pediatric reviews closely, and they look for specific things: did the doctor listen, how long was the wait, how did the staff treat a crying toddler, can you get a sick visit fast. Ask every family, consistently, with a short text after the visit that links straight to your Google review form. The newborn and 2-month visits are good moments; parents are grateful and still forming opinions.</p>
<p>Don’t pay for reviews, don’t offer a discount for a 5-star rating and don’t gate requests to only happy families. Google prohibits incentivized and fake engagement, and {SRC['ftcrev']} bans buying reviews that express a particular sentiment and suppressing negative ones. Our post on {L('/blog/fake-reviews-rule-local-businesses/', 'the FTC fake reviews rule')} covers what that means in practice.</p>
<p>Replies are where pediatric practices slip. Never confirm that the reviewer is a patient, and never mention a visit, a child’s name or a diagnosis, even to defend the practice. A safe reply to a complaint looks like this:</p>
<p><i>“Thank you for sharing this. We take feedback about wait times seriously, and we’d like to hear more. Please call our office manager at [your number] so we can talk directly.”</i></p>
<p>For a full system for requests, replies and removals, see our {L('/blog/complete-guide-google-reviews/', 'complete guide to Google reviews')}.</p>"""),

            ("What should a pediatric practice spend on marketing?", f"""<p>There’s no published benchmark worth quoting for pediatric ad budgets in Houston, so treat these as ranges from accounts we’ve worked on, not rules. A single-location practice adding a new doctor usually needs somewhere around $1,500 to $5,000 a month in Google Ads to fill a new panel in a competitive suburb, plus Business Profile work and reviews, which cost time more than money. Meta and Instagram ads aimed at expecting parents can add reach, within the health data limits above.</p>
<!--fig:budget-->
<!--fig:funnel-->
<p>The right number depends on how many open slots you have. If your doctors are full with a waiting list, spend on retention and reviews and stop buying clicks. If a new physician starts in March, start ads in January, because the parents who will fill that schedule are in their second trimester now. Our guide to {L('/blog/medical-practice-marketing-houston/', 'medical practice marketing in Houston')} covers budgeting across specialties.</p>"""),

            ("A first 90 days for a Houston pediatric practice", f"""<p><b>Days 1-30:</b> Audit your Business Profile (categories, hours, special hours, photos of the office and waiting room, a booking link). Build or fix the insurance page and a prenatal visit page. Check every form for tracking scripts. Set up call tracking that doesn’t record clinical details. Our post on {L('/blog/call-tracking-which-ads-make-phone-ring/', 'call tracking')} explains the options.</p>
<p><b>Days 31-60:</b> Launch search ads on new-parent and sick-visit terms with the negative list above. Start review requests after every well visit. Visit your top five OB and midwife offices with cards.</p>
<p><b>Days 61-90:</b> Check the referral-source report. Cut ad groups that bring calls you can’t serve (wrong plan, wrong area). Add a Spanish page if your staff supports it. Publish two helpful articles parents search for, like a “Where to go when your child is sick” page and a newborn first-week guide.</p>
<p>Mistakes we see most often: an insurance page last updated years ago, hours on Google that don’t match the phones, a prenatal visit buried three clicks deep, Meta pixels firing on the appointment form, and replies to reviews that confirm the family is a patient.</p>
<p>Our {L('/services/search-marketing/', 'search marketing team')} runs Google Ads and local SEO for practices around Houston and The Woodlands with privacy built into the setup. If you’d like a senior strategist to look at your practice, your open panels and your goals and build a plan around them, <a href="/contact/">get in touch</a>.</p>"""),
        ],
        "faq": [
            ("When should expecting parents choose a pediatrician in Texas?",
             "Most delivery hospitals ask parents to name a pediatrician before the birth, and the AAP schedule starts with a prenatal visit. In practice, parents start looking in the second or third trimester. For a practice, that means ads, Business Profile updates and OB referral outreach should be aimed at expecting parents months before a new doctor’s schedule needs to fill, not after the first newborns arrive."),
            ("How can a pediatric practice get more new patients in The Woodlands?",
             "Make the decision easy for parents who are comparing a few names. Offer a prenatal or meet-the-doctor visit with its own booking link, show exactly which insurance plans you accept, keep Google hours and holiday hours accurate, and ask every family for a review. Then build relationships with nearby OB offices and midwives, and run search ads on new-parent and same-day sick visit terms in your area."),
            ("Can pediatricians use Facebook pixels and Google remarketing?",
             "Carefully, and often not at all on sensitive pages. Google treats health as a sensitive category, so remarketing lists, customer match and lookalikes aren’t available for health ads. Meta restricts data from health and wellness advertisers. Pixels should never fire on appointment forms, portals or symptom pages. Work with your compliance lead and use privacy-safe conversion tracking that doesn’t send patient information to ad platforms."),
            ("Should a pediatric office list Medicaid and CHIP plans on its website?",
             "Yes, if you accept them. Parents choose a specific health plan, so list each Medicaid and CHIP plan you’re credentialed with by name, and say whether each doctor is taking new patients on it. A generic line like “we accept Medicaid” reads as uncertain. Put a last-updated date on the page and review it whenever panels open or close, so families don’t call and hear no."),
            ("How should a pediatrician respond to a negative Google review?",
             "Reply politely, briefly and without confirming that the reviewer is a patient. Don’t mention a visit, a child, a diagnosis or anything from the chart, even to correct the record. Thank them, say you take the concern seriously, and invite them to call the office manager directly. Then fix the underlying issue if there is one. Future parents read the reply as much as the review."),
        ],
        "figures": {
            "visits": {
                "type": "stats",
                "title": "Why a pediatric patient is worth winning early",
                "stats": [["1st", "visit on the AAP schedule is prenatal"], ["10", "office well visits from 3-5 days through 24 months"], ["0-20", "ages Texas Health Steps covers for kids on Medicaid"], ["202%", "of FPL: CHIP Perinatal income limit"]],
                "note": "Sources: AAP Bright Futures, Texas Family Resources, Texas HHS",
                "alt": "Stats on well-child visits and Texas Medicaid and CHIP coverage for pediatric practice marketing in Houston and The Woodlands",
                "caption": "The relationship starts before birth and runs for years, which is why the first choice matters so much.",
            },
            "journey": {
                "type": "steps",
                "title": "How a new parent picks a pediatrician",
                "sub": "The usual path, from the third trimester to the first visit",
                "steps": [["Ask around", "OB, friends, neighborhood Facebook groups"], ["Search the names", "Google profiles, websites, a few new options"], ["Filter", "Insurance, distance, hours, accepting newborns"], ["Read reviews", "Wait times, bedside manner, sick-visit access"], ["Book or call", "Prenatal visit or meet-the-doctor"]],
                "alt": "Steps new parents in Houston and The Woodlands take to choose a pediatric practice",
                "caption": "Most of this happens on Google without you in the room.",
            },
            "map": {
                "type": "map",
                "title": "Where young families are moving",
                "sub": "Growth along the Grand Parkway, from Katy to Conroe",
                "highlight": ["The Woodlands", "Conroe", "Magnolia", "Spring", "Cypress", "Katy", "Fulshear", "Tomball", "Kingwood"],
                "alt": "Map of Houston and The Woodlands suburbs where pediatric practices can reach new families",
                "caption": "Parents rarely drive far for a newborn weight check. Target the towns around your office.",
            },
            "tracking": {
                "type": "checklist",
                "title": "HIPAA-safe tracking checklist",
                "sub": "For a pediatric practice website",
                "items": ["No ad pixels on appointment forms or thank-you pages", "No tracking inside the patient portal", "Symptom and condition pages reviewed with compliance", "Form tools covered by a business associate agreement", "Call tracking set not to record clinical details", "Conversions counted without sending patient data", "Consent banner configured, not just installed", "Quarterly test of which scripts fire where"],
                "alt": "Checklist of HIPAA-safe website tracking for pediatric practices in Houston and The Woodlands",
                "caption": "Not legal advice. Review your setup with your compliance lead or attorney.",
            },
            "setup": {
                "type": "compare",
                "title": "Two ways to track a pediatric site",
                "left": {"title": "Risky default setup", "items": ["Meta pixel on every page", "Form fields sent to analytics", "Remarketing to past visitors", "Customer list uploaded to ads", "Nobody checks after launch"]},
                "right": {"title": "Privacy-first setup", "items": ["Pixels kept off sensitive pages", "Conversions counted, no PHI sent", "Location and search intent targeting", "BAAs in place with vendors", "Quarterly script audit"]},
                "alt": "Comparison of risky and privacy-first tracking for pediatric practice marketing in Houston and The Woodlands",
                "caption": f"Platform rules from {SRC['gpers']} and {SRC['metahw']}.",
            },
            "budget": {
                "type": "bars",
                "title": "Where a new-doctor launch budget goes",
                "sub": "Share of a monthly budget for a single Houston-area practice",
                "items": [["Google search ads", 55, "55%"], ["Meta and Instagram, expecting parents", 20, "20%"], ["Business Profile and reviews", 10, "10%"], ["OB outreach materials", 5, "5%"], ["Landing pages and tracking", 10, "10%"]],
                "highlight": [0],
                "note": "Illustrative example",
                "alt": "Bar chart of an illustrative marketing budget split for a pediatric practice in Houston and The Woodlands",
                "caption": "A starting split, not a rule. Shift money toward whatever books newborns.",
            },
            "funnel": {
                "type": "funnel",
                "title": "From due date to loyal family",
                "stages": [["Expecting parent searches", "Trimester 2-3"], ["Prenatal visit booked", "Before delivery"], ["Newborn and 2-week visits", "Weeks 1-2"], ["Well visits and sick visits", "Years 0-5"], ["Siblings and referrals", "Ongoing"]],
                "note": "Illustrative example",
                "alt": "Funnel showing how pediatric practices in Houston and The Woodlands turn expecting parents into long-term families",
                "caption": "Win the prenatal visit and most of the funnel takes care of itself.",
            },
        },
    },

    # ------------------------------------------------------------------ post 2: personal trainers
    {
        "slug": "personal-trainer-marketing-the-woodlands",
        "title": "Personal Trainer Marketing in The Woodlands and Houston: Fill Your Calendar Without a Big Gym",
        "seo_title": "Personal Trainer Marketing in The Woodlands & Houston",
        "desc": "How independent and studio personal trainers in The Woodlands and Houston fill their calendars: park permits, Google profile, Instagram, packages, referrals.",
        "category": "Fitness",
        "icons": ["Instagram", "TikTok", "Google Business Profile"],
        "art": "b6",
        "hero": "fitness",
        "hero_alt": "Illustration of fitness equipment for personal trainer marketing in The Woodlands and Houston",
        "related": ["gym-fitness-studio-marketing-the-woodlands-houston", "referral-program-service-business-houston", "tiktok-ads-local-business-houston"],
        "sections": [
            (None, f"""<p>Our verdict, up front: most independent trainers in The Woodlands and Houston don’t have a follower problem. They have a calendar problem, and it’s usually solved by eight to fifteen good clients, not eight thousand followers.</p>
<p><b>The short answer:</b> to market a personal training business in The Woodlands or Houston, pick a narrow client type, set up a Google Business Profile that follows the rules for trainers, post short Instagram and TikTok videos that show how you coach, sell packages instead of single sessions, and build a referral loop with your current clients. Get the right permit before you train anyone in a public park.</p>
<p>This post is for the trainer working solo, renting space in a private studio or running a two-person shop. If you own a gym with memberships and a front desk, our {L('/blog/gym-fitness-studio-marketing-the-woodlands-houston/', 'gym and fitness studio marketing guide')} is the better read. The economics there are different, and so is the playbook.</p>
<!--fig:bls-->"""),

            ("Why independent trainer marketing is its own thing", f"""<p>A gym sells access. You sell a person: your eye for a bad squat, your patience with a 62-year-old client’s shoulder, your text on Tuesday morning asking if they ate breakfast. That makes your marketing smaller and more personal, and in some ways easier.</p>
<p>The numbers support staying focused. {SRC['bls']} counts about 388,400 fitness trainer and instructor jobs nationally, with a median pay of $47,160 in May 2025, and 15% of the field is self-employed. Employment is projected to grow 7% from 2025 to 2035. More trainers means more competition for the same clients in Spring, Conroe and The Woodlands, and a generalist “I help everyone get fit” pitch gets lost.</p>
<!--fig:versus-->
<p>So step one is a niche you can say in one breath. A few that work well around here: pre- and postnatal moms in Creekside Park, golfers who want to keep playing at 60, high school athletes in the off-season, busy energy-industry professionals who train at 5:30 a.m., and adults coming off physical therapy. A niche makes every later step cheaper, from the words in your Google profile to who you film.</p>"""),

            ("Can you train clients in a park in The Woodlands or Houston?", f"""<p>Yes, but usually not for free, and not without paperwork. This is the rule trainers skip most often, and it can end in a fine.</p>
<p><b>The Woodlands:</b> The Woodlands Township lists a Fitness Instructor Permit for Recreation Center indoor space and parks at $200 per month in {SRC['twfees']} (most recently amended Dec. 4, 2024). {SRC['twrules']} make it unlawful to sell or offer to sell services in a Township facility without a permit or contract, and a violation can bring a fine of up to $500, with each day counted separately. Training paying clients on the Waterway, at Northshore Park or on a pathway near your house falls in that zone. Call the Township’s parks department before you post a boot camp flyer.</p>
<p><b>Houston:</b> {SRC['hpard']} bar running a paid business in a city park without the Director’s written consent (Rule 211.4) and say no one may charge a participation fee for an activity on park grounds without the Director’s permission (Rule 121.8). Where a fee is allowed, the city adds a user fee of 10% of gross revenue. Memorial Park is run with {SRC['mpc']}, which has issued its own group exercise permits; check current terms with them.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Where you train</th><th>What to check first</th></tr></thead>
<tbody>
<tr><td>Township parks and pathways, The Woodlands</td><td>Fitness Instructor Permit ($200/month per the fee order); park rules on selling services</td></tr>
<tr><td>City of Houston parks</td><td>Written permission from HPARD; 10% gross user fee where fees are allowed</td></tr>
<tr><td>Memorial Park</td><td>Memorial Park Conservancy’s group exercise permit</td></tr>
<tr><td>Client homes and condo gyms</td><td>Your liability insurance; HOA or building rules for outside trainers</td></tr>
<tr><td>Rented studio space</td><td>Your sublease terms, and whether you can list the address on Google</td></tr>
</tbody></table></div>
<p>Rules change, and county parks, MUD parks and HOA amenity centers in Cypress, Katy and Spring have their own. Get the answer in writing. Then mention the permit in your marketing. “Permitted Township fitness instructor” is a small trust signal most competitors can’t use.</p>"""),

            ("Google Business Profile for personal trainers: the rules that trip people up", f"""<p>A Business Profile is how you show up when someone searches “personal trainer near me” or “in home personal trainer spring tx.” For a solo trainer it’s often the highest-return hour you’ll spend all year. But trainers break the rules here more than most, usually by accident.</p>
<p>Per {SRC['gbpguide']}, a business needs in-person contact with customers to qualify. If you train clients at their homes or in parks, you’re a service-area business: list your service area (The Woodlands, Spring, Shenandoah, Conroe and so on) and clear your home address from the profile. If you rent space in a private studio, you can only list that address if the setup meets Google’s rules for shared locations: clear signage, customers received during your posted hours, and you or your staff actually there. And your business name has to be your real-world name. “Jess Moreno Fitness” is fine. “Jess Moreno Fitness | Best Personal Trainer The Woodlands” risks a suspension.</p>
<!--fig:gbp-->
<p>Two details trainers miss. Pick “Personal trainer” as your primary category, and add secondary categories only if they’re true. And upload a short video and real photos of you coaching (with the client’s permission), because profile photos are the first thing a stranger judges. Our post on {L('/blog/google-business-profile-number-one-asset/', 'why your Business Profile is your top local asset')} covers the rest, and the guide to {L('/blog/the-woodlands-spring-conroe-address-local-seo/', 'The Woodlands, Spring and Conroe addresses in local SEO')} explains why your listed city matters.</p>"""),

            ("Instagram and TikTok: content that books sessions", f"""<p>Short video is where most local clients first meet a trainer now. The trap is filming for other trainers: complicated programming, gym-bro humor, physiques. The person who hires you in The Woodlands is usually a 45-year-old who’s nervous about walking into a gym.</p>
<p>Film for that person. Three or four posts a week is plenty if each one does a job.</p>
<!--fig:week-->
<p>Some formats that tend to work for local trainers:</p>
<ul>
<li><b>The form fix.</b> “If your lower back hurts after deadlifts, check this.” Fifteen seconds, one cue.</li>
<li><b>The real client moment.</b> A client hitting a first pull-up, with written permission to post. Keep it about strength and confidence, not body size.</li>
<li><b>The local spot.</b> A quick workout at your studio, or a walk-and-talk on a permitted route. Local landmarks help people place you.</li>
<li><b>The answer.</b> Reply on video to a question a client asked you this week.</li>
<li><b>The founder clip.</b> Why you coach the clients you coach, in 30 seconds.</li>
</ul>
<p>If you run paid ads, Meta’s rules get stricter than organic. {SRC['metaph']} says ads can’t imply or try to create negative self-perception, and its examples flag before-and-after weight loss images as non-compliant. Build ads around what clients gain (strength, energy, a pain-free golf swing) rather than what they lose. And if you post client results, {SRC['ftcend']} says results in testimonials should reflect what people generally get, or you need to clearly say what typical results are. Our posts on {L('/blog/tiktok-ads-local-business-houston/', 'TikTok ads for local businesses')} and {L('/blog/facebook-instagram-ads-local-businesses/', 'Facebook and Instagram ads')} cover targeting and budgets.</p>"""),

            ("Should a personal trainer run Google Ads?", f"""<p>Sometimes. Search ads work when people are already looking: “personal trainer the woodlands,” “female personal trainer near me,” “in home personal trainer katy,” “senior fitness trainer spring tx.” Volume for those terms is modest, so costs stay manageable if you keep it tight, often a few hundred dollars a month for one trainer in our experience.</p>
<p>The negative keyword list matters more than the bids, because trainer searches are full of people who want to become one. Block from day one: <i>certification, certified, course, jobs, hiring, salary, NASM, ACE, school, free, online, app, workout plan, program pdf</i>. Add <i>online</i> only if you don’t sell remote coaching.</p>
<p>Sample ad:</p>
<p><i>Headline: Private Personal Trainer in The Woodlands | Strength Training for Adults 40+<br>Description: One-on-one coaching in a private studio off Woodlands Parkway. Book a 30-minute intro session and get a plan for your first month.</i></p>
<p>Send the click to a page about that one offer, with your face, two client quotes and a booking calendar. Not your homepage. Our guide to {L('/blog/landing-pages-101/', 'landing pages')} shows what that page needs.</p>"""),

            ("Packages, pricing and the referral loop", f"""<p>Single sessions are the hardest way to run a training business. Clients cancel freely, revenue swings week to week, and you sell yourself again every Monday. Packages fix most of that, and they make every marketing dollar go further because one sale is worth a month or more.</p>
<!--fig:packages-->
<p>A simple ladder: a paid intro session or assessment at [your price], a four-week starter package, then a monthly plan with a set number of sessions and a cancellation window. Small-group sessions (two to four people) can sit beside one-on-one for clients who want a lower price and you want a better hourly rate. Put the cancellation policy in writing and in the booking flow, so no one sees it for the first time when they’re charged.</p>
<p>Then build the loop. Your best clients know other people like them: the golfer knows six golfers, the new mom has a group chat. Ask at the right moment (right after a milestone, not on day three) and give them something easy to pass along, like a link to a free intro session for a friend. Reward the referrer with something you can afford, like an extra session. Our full guide to {L('/blog/referral-program-service-business-houston/', 'referral programs for service businesses')} covers the mechanics, and if you collect phone numbers for reminders, read {L('/blog/sms-marketing-small-business-texas-rules/', 'the Texas rules for marketing texts')} before you send a promo.</p>
<!--fig:loop-->
<p>Reviews close the loop. Ask every client after their fourth week for a Google review, by text, with a direct link. A trainer with 40 detailed reviews beats a trainer with 4 almost every time in the map results around The Woodlands.</p>
<!--fig:map-->"""),

            ("What to track when you’re a one-person business", f"""<p>You don’t need a dashboard. You need a spreadsheet with one row per new client and five columns: where they first heard of you, the date they inquired, the date of their intro session, whether they bought a package, and how much they’ve paid you so far.</p>
<p>After three months that sheet tells you more than any analytics tool. If Google reviews and referrals brought seven of your last ten clients, that’s where your hours go. If Instagram brought plenty of DMs but nobody who bought a package, change what you post or who you post for. If paid search brought two clients at a cost you’re happy with, keep it running and leave it alone.</p>
<p>Three numbers are worth watching monthly: how many intro sessions you booked, what share of them turned into a package, and how many clients you lost. A trainer who closes six of ten intro sessions needs far fewer leads than one who closes two. Most trainers we talk to would get more from improving that intro session (a clear assessment, a written plan, a specific package offer at the end) than from any new ad.</p>
<p>And answer fast. A lead who messages three trainers on a Sunday evening usually books with the first one who replies with a real answer and a time.</p>"""),

            ("A first 90 days for an independent trainer", f"""<p><b>Days 1-30:</b> Pick your niche and write it in one sentence. Confirm where you can legally train and get any permits. Set up or clean up your Business Profile as a service-area or studio listing. Write your package ladder and cancellation policy.</p>
<p><b>Days 31-60:</b> Post three or four short videos a week for your niche. Ask every current client for a review. Launch a small search campaign with a long negative list if your area has search volume. Build one landing page for your intro offer.</p>
<p><b>Days 61-90:</b> Start the referral ask after milestones. Look at where your new clients came from and double the one that worked. Test one paid social ad built around a gain, not a body.</p>
<p>The mistakes we see most: training in a park without a permit, a business name stuffed with keywords, a home address showing on Google, before-and-after ads that get rejected, and selling single sessions to clients who would have bought a package.</p>
<p>Our {L('/services/paid-social-advertising/', 'paid social team')} builds Instagram, Facebook and TikTok campaigns for businesses around Houston and The Woodlands, and you can see how creators fit in our post on {L('/blog/ugc-vs-influencers-creator-content/', 'UGC and creator content')}. If you want a senior strategist to look at your business and your goals and build a plan to fill your calendar, <a href="/contact/">get in touch</a>.</p>"""),
        ],
        "faq": [
            ("Do personal trainers need a permit to train in parks in The Woodlands?",
             "Generally, yes. The Woodlands Township’s park fee order lists a Fitness Instructor Permit for parks and Recreation Center indoor space at $200 per month, and its park rules prohibit selling services in Township facilities without a permit. Violations can bring fines of up to $500 per day. Call the Township parks department before training paying clients on the Waterway, pathways or in parks, and get the answer in writing."),
            ("Can a personal trainer have a Google Business Profile without a gym?",
             "Yes, if you meet clients in person. Trainers who go to clients’ homes or train outdoors should set up a service-area profile, list the towns they serve and hide their home address. Trainers who rent private studio space can list it only if there’s signage and they’re there to receive clients during posted hours. Use your real business name with no added keywords."),
            ("How do personal trainers get clients fast in Houston?",
             "Start with people who already trust you: past clients, friends and current clients’ referrals, with a clear intro offer. At the same time, fix your Google Business Profile, ask every client for a review and post short videos that show how you coach a specific type of client. Paid search can add leads quickly if you block job and certification searches with negative keywords."),
            ("What should personal trainers post on Instagram to get local clients?",
             "Post for the person who would hire you, not for other trainers. Short form-fix clips, real client moments shared with permission, answers to common questions, quick workouts at your studio and a short video about who you coach all work well. Keep client content about strength and confidence. In paid ads, avoid before-and-after weight loss images, which Meta lists as non-compliant."),
            ("Should personal trainers sell packages or single sessions?",
             "Packages, in most cases. They smooth out your revenue, reduce cancellations and make each new client worth more, which makes marketing pay back faster. A common ladder is a paid intro session, a four-week starter package and a monthly plan with a set number of sessions. Put your cancellation policy in writing and show it during booking so clients see it before they pay."),
        ],
        "figures": {
            "bls": {
                "type": "stats",
                "title": "The personal training field in numbers",
                "stats": [["$47,160", "median pay for fitness trainers, May 2025"], ["388,400", "fitness trainer and instructor jobs in the U.S."], ["15%", "of the field is self-employed"], ["7%", "projected job growth, 2025 to 2035"]],
                "note": "Source: Bureau of Labor Statistics, Occupational Outlook Handbook",
                "alt": "Statistics on fitness trainers relevant to personal trainer marketing in The Woodlands and Houston",
                "caption": f"From {SRC['bls']}. More trainers means a sharper niche pays off.",
            },
            "versus": {
                "type": "compare",
                "title": "Gym marketing vs. trainer marketing",
                "left": {"title": "A gym with memberships", "items": ["Sells access to equipment", "Needs hundreds of members", "Big ad budgets, promos", "Front desk handles leads", "Brand is the building"]},
                "right": {"title": "An independent trainer", "items": ["Sells your coaching", "Needs 8 to 15 good clients", "Reviews and referrals first", "You answer every lead", "Brand is you"]},
                "alt": "Comparison of gym marketing and independent personal trainer marketing in The Woodlands and Houston",
                "caption": "Different math, different playbook.",
            },
            "gbp": {
                "type": "checklist",
                "title": "Business Profile setup for trainers",
                "sub": "Based on Google’s guidelines",
                "items": ["Primary category: Personal trainer", "Real business name, no keywords added", "Service area set; home address hidden", "Studio address only if it meets shared-space rules", "Hours you actually answer and train", "Photos and a short video of you coaching", "Booking link to your intro offer", "Review link saved for texting clients"],
                "alt": "Checklist for a personal trainer Google Business Profile in The Woodlands and Houston",
                "caption": f"Rules from {SRC['gbpguide']}.",
            },
            "week": {
                "type": "steps",
                "title": "A week of trainer content",
                "sub": "Four posts, each with a job",
                "steps": [["Monday", "Form fix: one cue for one common mistake"], ["Wednesday", "Client moment, shared with written permission"], ["Friday", "Answer a question a client asked this week"], ["Sunday", "Who you coach and how to book an intro"]],
                "alt": "Weekly Instagram and TikTok content plan for personal trainers in The Woodlands and Houston",
                "caption": "Batch-film on one afternoon. Post through the week.",
            },
            "packages": {
                "type": "bars",
                "title": "Monthly revenue per client, by offer",
                "sub": "Same trainer, same hourly rate",
                "items": [["Pay-per-session, frequent cancels", 30, "Low"], ["Single sessions, regular", 55, "Medium"], ["Small group, 3 people", 80, "High"], ["Monthly package, 8 sessions", 90, "Highest"]],
                "highlight": [3],
                "note": "Illustrative example",
                "alt": "Bar chart of illustrative monthly revenue per client for personal training offers in The Woodlands and Houston",
                "caption": "Packages cut cancellations, which matters more than the price per session.",
            },
            "loop": {
                "type": "funnel",
                "title": "The trainer referral loop",
                "stages": [["Client hits a milestone", "Week 4-8"], ["You ask for a referral", "Same week"], ["Friend books intro", "Free or paid"], ["Friend buys a package", "Month 1"], ["New client refers", "Repeat"]],
                "note": "Illustrative example",
                "alt": "Funnel of a referral loop for independent personal trainers in The Woodlands and Houston",
                "caption": "Ask after a win, not on day three.",
            },
            "map": {
                "type": "map",
                "title": "A realistic service area",
                "sub": "In-home and studio trainers usually stay within a short drive",
                "highlight": ["The Woodlands", "Shenandoah", "Spring", "Conroe", "Tomball", "Magnolia"],
                "alt": "Map of a personal trainer service area around The Woodlands, Spring, Conroe and Tomball near Houston",
                "caption": "Traffic on I-45 and the Grand Parkway decides how far you can drive between clients.",
            },
        },
    },

    # ------------------------------------------------------------------ post 3: tattoo studios
    {
        "slug": "tattoo-studio-marketing-houston",
        "title": "Tattoo Studio Marketing in Houston: Bookings, Portfolios and the Rules",
        "seo_title": "Tattoo Studio Marketing in Houston: Bookings & Rules",
        "desc": "Tattoo studio marketing in Houston and The Woodlands: Texas DSHS licensing and minor rules, ad policies, Instagram portfolios, deposits, reviews, conventions.",
        "category": "Local Business",
        "icons": ["Instagram", "Google Business Profile", "Meta"],
        "art": "b1",
        "hero": "beauty",
        "hero_alt": "Illustration for tattoo studio marketing in Houston and The Woodlands",
        "related": ["hair-salon-barbershop-marketing-the-woodlands-houston", "photographer-marketing-houston-the-woodlands", "complete-guide-google-reviews"],
        "sections": [
            (None, f"""<p>$900. That’s what Texas charges for a two-year tattoo-only studio license, per {SRC['tac403']}. It’s also a decent place to start talking about marketing, because the shops that grow in Houston tend to treat the rules and the marketing as the same job: show clients you’re licensed, clean and serious, then make booking easy.</p>
<p><b>The short answer:</b> tattoo studio marketing in Houston works best with a licensed, verifiable studio, an Instagram portfolio organized by style and artist, a Google Business Profile with real photos and a booking link, a clear deposit policy, steady Google reviews, and a convention plan. Paid ads can help, but skin-heavy creative trips automated review on Meta and Google often.</p>
<p>This post goes rule by rule first, because getting those wrong costs more than any ad. Then the marketing.</p>
<!--fig:numbers-->"""),

            ("What license does a tattoo studio need in Texas?", f"""<p>A studio license from the Texas Department of State Health Services. {SRC['dshs']} requires a tattoo license for any business that makes an indelible mark by inserting pigment under the skin or by scarring, and that includes permanent cosmetics like microblading and lip blush. Body piercing has its own license.</p>
<p>The fees, per {SRC['tac403']}: $900 for a two-year tattoo-only studio license, and $450 for a temporary location license good for a set period of no more than seven days. Licenses can be issued for one or two years, and a temporary location license has to be displayed where people can see it. DSHS inspectors check studio cleanliness, sterilization records, infection-prevention practices and client records. DSHS also notes that some Texas cities have local ordinances stricter than the state’s, so check yours.</p>
<p>The marketing angle: clients can look you up on the {SRC['dshsver']}. Put your license number on your website footer and your booking page, and post a photo of the framed license in the shop on Google. Most shops don’t, and a nervous first-timer notices.</p>
<!--fig:compliance-->"""),

            ("Can a minor get a tattoo in Texas?", f"""<p>Only in a narrow case. Per {SRC['dshs']}, a minor may get a tattoo only to cover an existing tattoo, and only when a parent or guardian decides it’s in the child’s best interest, with the artist meeting the state rule’s requirements. Otherwise, under {SRC['tac406']}, a client must be at least 18 and show a valid government-issued photo ID with a printed date of birth. No one who appears to be under the influence of alcohol or drugs may be tattooed, and studio records must be kept for at least two years.</p>
<p>That shapes marketing in three ways. Target ads to 18 and over, every time. Don’t run promotions aimed at high school or prom crowds, even jokingly. And put “18+ with valid photo ID” on your booking page and in your confirmation text, so you don’t turn away a client who drove in from Katy without their license.</p>"""),

            ("Do Google and Meta allow tattoo ads?", f"""<p>Yes, in general. We couldn’t find a rule in Google Ads policies or {SRC['metaads']} that bans tattoo studio ads as a category. What gets tattoo ads rejected, in accounts we’ve run and seen, is the creative: lots of exposed skin near the chest, hips or thighs reads as adult content to automated review, and cover-up or laser “transformations” look like the before-and-after images that Meta’s personal health and appearance rules flag.</p>
<p>Permanent makeup studios should be extra careful. Meta’s {SRC['metacos']} says ads for cosmetic procedures must target people 18 or older. Microblading and lip blush are arguably cosmetic procedures, so target adults and keep the creative focused on the finished result, not a “fix your flaws” message.</p>
<!--fig:creative-->
<p>If an ad account gets restricted anyway, don’t keep resubmitting the same creative. Request a review, change what triggered it and read our guide to {L('/blog/meta-ad-account-disabled-restricted-fix/', 'fixing a disabled or restricted Meta ad account')}. Repeated rejections can hurt the whole account.</p>
<p>On Google search, keywords matter more than images. Good ones: “tattoo shop near me,” “fine line tattoo houston,” “cover up tattoo artist houston,” “black and grey realism tattoo,” “walk in tattoo the woodlands.” Negative keywords to add on day one: <i>ideas, designs, meaning, drawing, stencil, temporary, henna, kit, machine, apprenticeship, jobs, school, removal</i> (unless you offer it), <i>free</i> and <i>small tattoo ideas</i>.</p>"""),

            ("Instagram is your portfolio. Organize it like one", f"""<p>Most clients pick a tattoo artist, not a tattoo shop. They scroll an artist’s grid until they see their style, then DM or book. So the studio account and each artist account need different jobs.</p>
<p>The studio account shows range, cleanliness and the people: artists’ work, the space, flash days, guest artists and healed results. Each artist account is a focused portfolio in one or two styles. Use Highlights as a menu (Fine Line, Black and Grey, Color, Cover-Ups, Healed, Flash, Booking Info) and pin three posts that show the artist’s best work at a glance.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Post type</th><th>Why it works</th><th>How often</th></tr></thead>
<tbody>
<tr><td>Finished piece, clean photo or short video</td><td>The core of the portfolio</td><td>Every finished piece worth showing</td></tr>
<tr><td>Healed photo, 4-8 weeks later</td><td>Proves the work holds up; few shops post it</td><td>Weekly</td></tr>
<tr><td>Process clip, stencil to finish</td><td>Shows skill and the studio setup</td><td>Weekly</td></tr>
<tr><td>Flash sheet or flash day announcement</td><td>Drives quick bookings</td><td>Monthly or before events</td></tr>
<tr><td>Books open / availability post</td><td>Tells followers when to act</td><td>When books open</td></tr>
</tbody></table></div>
<p>Use Collab posts so a piece shows on both the artist’s and the studio’s grid. Ask clients before posting, and tag them only if they agree. And add a booking button: Instagram business profiles can show one action button, and booking platforms like Square can add a Book Now button, per {SRC['square']}. Pick one booking path and use it everywhere.</p>
<!--fig:funnel-->"""),

            ("Google Business Profile and local search for Houston tattoo shops", f"""<p>When someone searches “tattoo shop near me” from the Heights or Spring, Google’s map results decide who gets the first look. Your Business Profile should have the primary category “Tattoo shop,” accurate hours (including walk-in hours, if you take them), and dozens of real photos: the front of the building, the stations, the sterilization area, the artists and the work.</p>
<p>Connect booking. You can add a booking link to your profile, or connect a supported scheduling provider through the Bookings section, per {SRC['gbook']}. Some providers charge for bookings that come through Google, so check before you switch it on.</p>
<!--fig:map-->
<p>If your shop is in Montrose, EaDo or the Heights, you’re competing in some of the densest tattoo search areas in Houston. In The Woodlands, Spring, Conroe or Katy, there are fewer shops, and a well-kept profile with recent reviews can own the map results for a whole suburb. Our guide to {L('/blog/rank-in-google-map-pack-houston/', 'ranking in Google’s map pack in Houston')} covers the ranking factors.</p>"""),

            ("Booking deposits: a policy that protects the calendar", f"""<p>No-shows cost a tattoo artist a full day sometimes, because a large piece blocks hours that can’t be resold on short notice. A deposit fixes most of it. We didn’t find a Texas statute specific to tattoo deposits, so treat this as a business policy, write it clearly and have your attorney look at it.</p>
<!--fig:booking-->
<p>A policy that tends to work: a non-refundable deposit taken at booking, applied to the final price, with one free reschedule if the client gives a set amount of notice (48 or 72 hours is common). Lost if they no-show or cancel late. Show the policy on the booking page before payment and repeat it in the confirmation text. Collect it through your booking software, not a cash app screenshot, so you have a record.</p>
<!--fig:noshow-->
<p>Reminders help as much as the deposit. A text two days before and one the morning of, with the address, parking notes and the “bring ID” line, prevents most of the confused no-shows. If you text clients, read our post on {L('/blog/sms-marketing-small-business-texas-rules/', 'Texas SMS marketing rules')} so reminders and promos follow the right consent rules. And answer DMs and form inquiries fast; our post on {L('/blog/speed-to-lead-response-time-follow-up-crm/', 'speed to lead')} shows why the first shop to reply often wins the booking.</p>"""),

            ("Reviews: ask after healing, reply like a pro", f"""<p>The best moment to ask for a review isn’t when the client stands up from the chair, sore and wrapped in film. It’s when they send a healed photo, or when your aftercare check-in text goes out a few weeks later. They’re proud of it then, and the review talks about how it healed, which matters to the next client.</p>
<p>Don’t trade discounts for 5-star reviews and don’t post reviews from staff or friends. {SRC['grev']} prohibits fake and incentivized engagement, and {SRC['ftcrev']} bans buying reviews for a particular sentiment and suppressing negative ones. Our post on {L('/blog/fake-reviews-rule-local-businesses/', 'the FTC fake reviews rule')} goes deeper.</p>
<p>Reply to every review. For a complaint, stay calm, stay brief, never argue about the art in public and offer a touch-up conversation offline. For praise, mention the artist by name. Our {L('/blog/complete-guide-google-reviews/', 'complete guide to Google reviews')} has templates.</p>"""),

            ("Tattoo conventions in Houston: how to make a booth pay", f"""<p>Houston’s biggest public tattoo show is the Villain Arts Houston Tattoo Arts Festival. The next one is June 11 to 13, 2027, at Reliant Center (formerly NRG Center), running Friday 2 p.m. to 11 p.m., Saturday 11 a.m. to 11 p.m. and Sunday 11 a.m. to 8 p.m., per {SRC['villain']}. The 2026 edition ran at Reliant Center (formerly NRG Center) through Aug. 2, per {SRC['k2']}.</p>
<p>A booth is expensive in time and money, so plan it like a campaign. Before the show, announce which artists will be there and open convention booking slots with deposits. Post a flash sheet made for the event. At the booth, put a QR code to a waitlist or booking page, not just your Instagram handle, and get phone numbers or emails with permission. After the show, send a “books are open” message within a week, while people still remember you.</p>
<p>Licensing at events: the DSHS temporary location license covers up to seven days for $450, per {SRC['tac403']}. Ask the show organizer how licensing works for the event before you commit. For guest spots and pop-ups outside a convention, the temporary license is your problem, not the host’s, unless you’re working under their studio license. Our post on {L('/blog/how-to-sell-more-event-tickets-houston/', 'selling event tickets in Houston')} has ideas you can borrow if you ever run your own flash day.</p>"""),

            ("What to measure, and what to ignore", f"""<p>Likes and follower counts are easy to watch and almost useless for planning. The number that pays rent is deposits, and the useful question is where each deposit came from.</p>
<p>Add a required “How did you find us?” field to your booking form with real options: Instagram (artist account), Instagram (studio account), Google search or Maps, a friend, a convention, walk-in, other. Look at it monthly by artist. You’ll usually find that one or two channels do most of the work, and that each artist’s mix is different. A fine-line artist in The Woodlands might book mostly from Google Maps; a realism artist in Montrose might book mostly from Instagram and conventions.</p>
<p>Then watch three numbers: inquiries per week, the share of inquiries that turn into a deposit, and no-shows. If inquiries are high but deposits are low, the problem is usually response time, unclear pricing or a booking process with too many steps. If inquiries are low, it’s visibility: the portfolio, the Business Profile or the ads. If no-shows are high, it’s the deposit policy and reminders.</p>
<p>For walk-in shops, count walk-ins by day and hour for a month. It tells you when to staff up, when to post a “walk-ins welcome today” story, and when a flash special would fill a slow Tuesday afternoon.</p>"""),

            ("A first 90 days for a Houston tattoo studio", f"""<p><b>Days 1-30:</b> Put your DSHS license number on the website and booking page. Rebuild Instagram Highlights as a menu. Clean up your Business Profile: category, hours, 30 or more real photos, booking link. Write the deposit and reschedule policy.</p>
<p><b>Days 31-60:</b> Start healed-photo review requests. Post healed work weekly. Launch a small Google search campaign on style-plus-city terms with the negative list above. Test one Meta ad built on process video, targeted 18+.</p>
<p><b>Days 61-90:</b> Plan the next convention or flash day as a campaign. Check which channel booked deposits, not just which got likes. Cut the rest.</p>
<p>Mistakes we see most often: no license number anywhere online, deposits taken by screenshot with no written policy, ads full of skin that get rejected, a studio Instagram that mixes everyone’s work with no way to find an artist, and review requests sent before the tattoo heals.</p>
<p>Our {L('/services/paid-social-advertising/', 'paid social team')} runs Instagram and Facebook campaigns for businesses around Houston and The Woodlands, and our {L('/services/creative-branding/', 'creative team')} shoots and edits content. If you want a senior strategist to look at your studio and your goals and build a plan for more booked chairs, <a href="/contact/">get in touch</a>.</p>"""),
        ],
        "faq": [
            ("How much is a tattoo studio license in Texas?",
             "Under the Texas Administrative Code, a tattoo-only studio license costs $900 for a two-year license, and a temporary location license costs $450 for a set period of no more than seven days. Licenses are issued by the Texas Department of State Health Services, which also inspects studios. Some cities have their own stricter rules, so check local ordinances before you sign a lease or plan a pop-up."),
            ("Can a 17-year-old get a tattoo in Texas with parental consent?",
             "Only in a narrow case. Texas DSHS says a minor may get a tattoo only to cover an existing tattoo, and only when a parent or guardian decides it is in the child’s best interest, with the artist following the state rule’s requirements. Otherwise, clients must be 18 or older and show a valid government-issued photo ID with their date of birth. Studios should target all ads to adults."),
            ("Why do my tattoo ads keep getting rejected on Instagram?",
             "Usually because of the creative, not the business. Automated review often flags images with a lot of exposed skin as adult content, and side-by-side cover-up or removal images can look like the before-and-after content Meta restricts. Use process videos, close crops of the finished piece and artist-focused clips instead. Request a review rather than resubmitting the same ad, since repeated rejections can affect the whole account."),
            ("Should tattoo shops charge a deposit?",
             "Most do, and it’s the simplest fix for no-shows. A common policy is a non-refundable deposit applied to the final price, with one reschedule allowed if the client gives 48 or 72 hours of notice. Show the policy before payment, repeat it in the confirmation text and collect deposits through booking software so you have a record. Have an attorney review the wording."),
            ("When is the Houston tattoo convention in 2027?",
             "The Villain Arts Houston Tattoo Arts Festival is scheduled for June 11 to 13, 2027, at Reliant Center (formerly NRG Center). Hours are Friday 2 p.m. to 11 p.m., Saturday 11 a.m. to 11 p.m. and Sunday 11 a.m. to 8 p.m., according to the organizer. Studios planning a booth should open convention booking slots with deposits a few weeks ahead and collect contacts at the booth."),
        ],
        "figures": {
            "numbers": {
                "type": "stats",
                "title": "Texas tattoo rules by the numbers",
                "stats": [["$900", "two-year tattoo-only studio license"], ["$450", "temporary location license, up to 7 days"], ["18+", "minimum age, with narrow cover-up exception"], ["2 yrs", "how long client records must be kept"]],
                "note": "Sources: 25 TAC 229.403 and 229.406, Texas DSHS",
                "alt": "Texas tattoo studio licensing numbers that matter for tattoo studio marketing in Houston and The Woodlands",
                "caption": f"From {SRC['tac403']} and {SRC['tac406']}.",
            },
            "compliance": {
                "type": "checklist",
                "title": "Show clients you’re licensed",
                "sub": "Trust signals most Houston shops skip",
                "items": ["DSHS license number in the website footer", "License number on the booking page", "Photo of the framed license on Google", "Photos of the sterilization area", "18+ and photo ID rule on booking page", "Aftercare instructions page", "Written deposit and reschedule policy", "Local ordinance checked for your city"],
                "alt": "Checklist of licensing and trust signals for tattoo studio marketing in Houston and The Woodlands",
                "caption": f"Clients can check your license on the {SRC['dshsver']}.",
            },
            "creative": {
                "type": "compare",
                "title": "Tattoo ad creative that gets approved",
                "left": {"title": "Often flagged", "items": ["Lots of skin near chest or hips", "Side-by-side cover-up before/after", "“Fix your bad tattoo” copy", "Open age targeting", "Same ad resubmitted after rejection"]},
                "right": {"title": "Usually approved", "items": ["Close crop of the finished piece", "Process video, stencil to finish", "Artist talking about the style", "Targeted 18 and older", "Review requested, creative changed"]},
                "note": "Based on our experience; platform policies change",
                "alt": "Comparison of tattoo studio ad creative that gets flagged and approved on Meta for Houston shops",
                "caption": "Policies don’t name tattoos. Automated review still reacts to skin and transformations.",
            },
            "map": {
                "type": "map",
                "title": "Where Houston’s tattoo competition is",
                "sub": "Dense in the inner loop, thinner in the suburbs",
                "highlight": ["Heights", "Houston", "The Woodlands", "Spring", "Katy", "Pearland", "Humble", "Conroe"],
                "alt": "Map of tattoo studio markets across Houston, the Heights and The Woodlands suburbs",
                "caption": "Suburban shops can own the map results for a whole town with a well-kept profile.",
            },
            "booking": {
                "type": "steps",
                "title": "A booking flow that cuts no-shows",
                "sub": "From the first DM to the appointment",
                "steps": [["Inquiry", "DM or form with idea, placement, size, references"], ["Quote", "Artist replies with estimate and available dates"], ["Deposit", "Policy shown, deposit paid in booking software"], ["Reminders", "Text 2 days before and morning of, with ID note"], ["Session", "ID checked, consent signed, records kept"], ["Aftercare", "Check-in text, healed photo, review request"]],
                "alt": "Tattoo studio booking process with deposits and reminders for shops in Houston and The Woodlands",
                "caption": "Each step removes a reason to not show up.",
            },
            "noshow": {
                "type": "bars",
                "title": "No-show rate by booking setup",
                "sub": "Share of appointments missed",
                "items": [["No deposit, no reminders", 20, "20%"], ["Deposit only", 8, "8%"], ["Reminders only", 12, "12%"], ["Deposit plus two reminders", 4, "4%"]],
                "highlight": [3],
                "note": "Illustrative example",
                "alt": "Bar chart of illustrative tattoo appointment no-show rates with and without deposits for Houston studios",
                "caption": "The combination does more than either one alone.",
            },
            "funnel": {
                "type": "funnel",
                "title": "From scroll to booked chair",
                "stages": [["Sees a piece on Instagram", "Discovery"], ["Checks the artist’s grid", "Style fit"], ["Reads Google reviews", "Trust"], ["Sends inquiry", "Intent"], ["Pays deposit", "Booked"]],
                "note": "Illustrative example",
                "alt": "Funnel showing how tattoo clients in Houston and The Woodlands move from Instagram to a booked appointment",
                "caption": "Measure deposits, not likes.",
            },
        },
    },
]
