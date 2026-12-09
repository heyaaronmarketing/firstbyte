"""Batch 21 (module u_e): three growth posts for Houston and The Woodlands service businesses: a referral program
how-to, a maintenance plan and membership playbook for home service companies, and a verdict-plus-setup guide to
website chat, AI chatbots and missed-call text-back.

Research, referral post: TREC FAQ on paying unlicensed persons for referrals (no cash or cash-convertible cards;
merchandise gifts of $50 or less retail are not valuable consideration under Rule 535.20(a); a referral drawing for a
cruise is not allowed and may be an illegal lottery; rebates to a party allowed under Rule 535.147(d) with consent);
Texas Occupations Code 1101.651 (capitol.texas.gov); Texas Occupations Code 102.001 via Texas.Public.Law (offering or
accepting remuneration for securing patients for a state-licensed provider is a Class A misdemeanor, regardless of
payer); McGuireWoods on OIG's 2016 nominal value policy ($15 per item, $75 per patient per year, never cash or cash
equivalents) for Medicare and Medicaid beneficiaries; CFPB Regulation X 1024.14(b) (no fee, kickback or thing of
value for referring settlement-service business); Patriot Software on the OBBBA 1099-NEC/MISC threshold ($2,000 for
payments in tax year 2026, inflation-indexed from 2027); Schmitt, Skiera and Van den Bulte, "Referral Programs and
Customer Value," Journal of Marketing 2011 (German bank, about 10,000 customers, EUR 25 reward, referred customers
about 16% higher six-year value, about 18% less likely to churn); Nielsen 2021 Trust in Advertising U.S. sell sheet
(recommendations from people they know, 89%, most trusted channel); Nextdoor's Sept. 10, 2026 Fave Awards release
(Faves come from verified neighbors who hired the business; recommendations nearly 30% of content; 110 million
verified neighbors; 6.6 million claimed Business Pages); Google Maps prohibited content policy (no incentives in
exchange for any review); FTC Endorsement Guides FAQ (incentives can't be conditioned on positive reviews and must be
disclosed). We could not find a TDLR rule on customer referral rewards for HVAC, electrical or other TDLR trades, so
the post says that plainly instead of guessing; insurance and legal referral rules were left out.

Research, maintenance plan post: ABC13 on Abacus Plumbing's roughly 20,000 service calls on Feb. 19, 2021 versus a
normal 500 to 700; ENERGY STAR maintenance checklist (check cooling in spring, heating in fall; contractors get busy
once summer and winter come); Texas Occupations Code 1304.004 via Texas.Public.Law (Chapter 1304 does not apply to
"an agreement that provides only for scheduled maintenance for a limited period"); TDLR service contract provider
FAQ (separately stated price, repair/replace/maintain; $250 application; renewals $250/$500/$1,000 by contract
volume); TDLR's 2021 notice that home warranties (residential service companies) moved from TREC to TDLR on
Sept. 1, 2021; Texas Department of Agriculture structural pest control business licensing page; Gibson Dunn (Feb.
2026) on the Eighth Circuit vacating the click-to-cancel rule in July 2025, the FTC's March 11, 2026 negative option
ANPRM and continuing ROSCA enforcement (clear disclosure, express informed consent, simple cancellation); HB 509,
90th Legislature (introduced; subscription contracts, 90-to-15-day renewal notice for 12-month-plus terms, cancel the
way you signed up, effective Sept. 1, 2027 if passed). Plan prices are "[your price]" or labeled illustrative; we
found no reliable published Houston benchmark for membership pricing or renewal rates.

Research, chat post: Lead Response Management Study (Oldroyd/InsideSales.com, 2007) and Oldroyd, McElheran and
Elkington, "The Short Life of Online Sales Leads" (HBR 2011) via BYU ScholarsArchive, SmartCompany and MediaPost
(37% responded within an hour, 42-hour average, 23% never responded); Pied Piper's 2026 home services study via Green
Industry Pros (3,211 inquiries, no follow-up 72% of the time); Google Business Profile help (chat discontinued July
31, 2024); Intercom pricing page (Essential $19, Advanced $85, Expert $132 per seat per month billed annually; Fin
$0.99 per outcome); Tidio pricing page (Starter $33/mo billed annually, 50 conversations; Growth from $63/mo; Plus
from $300/mo); LiveChat pricing page (Essential $19 yearly/$25 monthly per user; Growth $79/$99); Texas Attorney
General on the TDPSA (effective July 1, 2024; SBA-defined small businesses generally exempt except selling sensitive
data requires consent); Holland & Knight on TRAIGA (HB 149, effective Jan. 1, 2026; health care providers must
disclose AI used in diagnosis or treatment); 47 CFR 64.1200 via govregs (8 a.m. to 9 p.m.); Texas Secretary of State
telephone solicitation FAQ; K&L Gates and National Law Review on SB 140; Twilio A2P 10DLC docs. Podium and other
text-back suites quote pricing through sales, so no price is given for them. We left out chat conversion-rate
statistics from vendor blogs because we couldn't trace them to a study.
"""

A = lambda url, name: f'<a href="{url}" target="_blank" rel="noopener">{name}</a>'  # noqa: E731

SRC = {
    # referral post
    "trec": A("https://www.trec.texas.gov/node/470", "TREC’s FAQ on referral rewards"),
    "trelaw": A("https://statutes.capitol.texas.gov/Docs/OC/htm/OC.1101.htm", "Texas Occupations Code Chapter 1101"),
    "oc102": A("https://texas.public.law/statutes/tex._occ._code_section_102.001", "Texas Occupations Code §102.001"),
    "oig": A("https://www.mcguirewoods.com/client-resources/Alerts/2016/12/OIG-Raises-Nominal-Value-Gifts-Medicare-Medicaid-Beneficiaries", "McGuireWoods’ summary of the OIG policy"),
    "respa": A("https://www.consumerfinance.gov/rules-policy/regulations/1024/14/", "Regulation X, §1024.14"),
    "1099": A("https://www.patriotsoftware.com/blog/accounting/1099-reporting-threshold/", "Patriot Software’s rundown"),
    "wharton": A("https://faculty.wharton.upenn.edu/wp-content/uploads/2012/04/Schmitt-Skiera-vandenBulte-2011-Referral-Programs-Customer-Value.pdf", "a Journal of Marketing study of referral programs"),
    "nielsen": A("https://develop.nielsen.com/wp-content/uploads/sites/2/2022/02/2021-Nielsen-Trust-In-Advertising-U.S.-sell-sheet.pdf", "Nielsen’s 2021 Trust in Advertising report"),
    "nd": A("https://about.nextdoor.com/press-releases/nextdoor-opens-voting-for-the-2026-fave-awards", "Nextdoor’s 2026 Fave Awards announcement"),
    "gpolicy": A("https://support.google.com/contributionpolicy/answer/7400114?hl=en", "Google’s Maps content policy"),
    "ftc": A("https://www.ftc.gov/business-guidance/resources/ftcs-endorsement-guides-what-people-are-asking?mode=jqm", "FTC’s Endorsement Guides FAQ"),
    # maintenance plan post
    "abacus": A("https://abc13.com/plumbing-company-gets-20000-calls-for-service-in-single-day/10362334/", "ABC13"),
    "estar": A("https://www.energystar.gov/saveathome/heating-cooling/maintenance-checklist?", "ENERGY STAR"),
    "oc1304": A("https://texas.public.law/statutes/tex._occ._code_section_1304.004", "Texas Occupations Code §1304.004"),
    "scp": A("https://www.tdlr.texas.gov/scp/scpfaq.htm", "TDLR’s service contract FAQ"),
    "rsc": A("https://www.tdlr.texas.gov/news/2021/09/01/residential-service-companies-home-warranties", "moved to TDLR in 2021"),
    "tda": A("https://texasagriculture.gov/RegulatoryPrograms/Pesticides/StructuralPestControlService/StructuralPestControlBusiness.aspx", "Texas Department of Agriculture"),
    "rosca": A("https://www.gibsondunn.com/wp-content/uploads/2026/02/ftc-restarts-negative-option-rulemaking-after-eighth-circuit-vacatur-enforcement-under-rosca-continues.pdf", "Gibson Dunn"),
    "hb509": A("https://capitol.texas.gov/tlodocs/90R/billtext/html/HB00509I.htm", "HB 509"),
    # chat post
    "mit": A("https://www.mortech.com/hs-fs/hub/25649/file-13535879-pdf/docs/mit_study.pdf", "Lead Response Management Study"),
    "hbr": A("https://scholarsarchive.byu.edu/facpub/9711", "“The Short Life of Online Sales Leads”"),
    "smart": A("https://www.smartcompany.com.au/marketing/20110704-are-you-letting-online-leads-go-cold/", "SmartCompany’s write-up"),
    "mediapost": A("https://www.mediapost.com/publications/article/147757/customer-leads-cant-wait-forever.html", "MediaPost"),
    "pied": A("https://www.greenindustrypros.com/business-management/marketing/press-release/22965698/pied-piper-management-co-llc-home-services-lead-failure-rate-hits-42-in-2026", "Pied Piper’s 2026 home services study"),
    "gbpchat": A("https://support.google.com/business/answer/14919056?hl=en", "Google’s help page"),
    "intercom": A("https://www.intercom.com/en/pricing", "Intercom’s pricing page"),
    "tidio": A("https://www.tidio.com/en/pricing", "Tidio’s pricing page"),
    "livechat": A("https://livechat.com/pricing", "LiveChat’s pricing page"),
    "tdpsa": A("https://www.texasattorneygeneral.gov/consumer-protection/file-consumer-complaint/consumer-privacy-rights/texas-data-privacy-and-security-act", "Texas Attorney General"),
    "traiga": A("https://www.hklaw.com/en/insights/publications/2025/06/texas-enacts-comprehensive-ai-governance-laws", "Holland &amp; Knight"),
    "cfr": A("https://www.govregs.com/regulations/47/64.1200", "47 CFR 64.1200"),
    "sos": A("https://www.sos.texas.gov/statdoc/faqs3400.shtml", "Texas Secretary of State’s FAQ"),
    "klg": A("https://www.klgates.com/thought-leadership/Litigation-Minute-Text-Message-Marketing-in-Texas-One-Year-After-SB-140-9-14-2026", "K&amp;L Gates"),
    "nlr": A("https://natlawreview.com/article/texas-sb-140-after-november-settlement-consent-cold-texting-out", "National Law Review"),
    "twilio": A("https://www.twilio.com/docs/messaging/compliance/a2p-10dlc", "Twilio’s A2P 10DLC documentation"),
}

L = lambda href, text: f'<a href="{href}">{text}</a>'  # noqa: E731

POSTS = [
    # ------------------------------------------------------------------ post 1: referral program how-to
    {
        "slug": "referral-program-service-business-houston",
        "title": "How to Build a Referral Program for a Houston Service Business",
        "seo_title": "How to Build a Referral Program for a Houston Business",
        "desc": "A step-by-step referral program for Houston service businesses: when to ask, what to give, Texas rules on referral fees, tracking, scripts and Nextdoor.",
        "category": "Strategy",
        "icons": ["Nextdoor", "Google Business Profile", "HubSpot"],
        "art": "b5",
        "hero": "pins",
        "hero_alt": "Illustration of map pins for a referral program built by a Houston and The Woodlands service business",
        "related": ["complete-guide-google-reviews", "is-nextdoor-advertising-worth-it", "speed-to-lead-response-time-follow-up-crm"],
        "sections": [
            (None, f"""<p>Picture a pool service in Spring with 300 weekly accounts. Every few weeks a customer texts, “My neighbor wants your number.” The owner says thanks, sends the number, and that’s the whole program. Nobody knows how many referrals came in last year, who sent them, or whether anyone was thanked.</p>
<p>That’s how most referral “programs” in Houston actually run. They work a little, by accident.</p>
<p><b>The short answer:</b> to build a referral program for a Houston service business, ask at the moment a customer is happiest, give a simple reward that fits your margins and Texas rules, give each customer an easy way to pass you along (a link, a card, a text), log every referral in your CRM, and thank people fast. Then review the numbers monthly.</p>
<p>The rest of this post is the system, piece by piece, with scripts you can copy and the legal lines that matter in Texas if you’re in real estate, mortgage or health care.</p>"""),

            ("Why referrals deserve a real system", f"""<p>Referred customers tend to be worth more. The best-known evidence is {SRC['wharton']} by Schmitt, Skiera and Van den Bulte (2011). They followed about 10,000 customers of a German bank for roughly 33 months. Customers who came through the referral program had about 16% higher six-year value than comparable customers from other channels, and they were about 18% less likely to leave at any point. The reward was 25 euros.</p>
<p>A bank isn’t a plumbing company, and the authors found the advantage disappeared in some customer groups. Still, the mechanism carries over. A referred customer arrives already trusting you a little, because someone they know vouched for you. {SRC['nielsen']} put recommendations from people they know at 89%, the most trusted channel in the survey.</p>
<p>And in Houston suburbs, the vouching is very public. Per {SRC['nd']}, neighbor recommendations of local businesses make up nearly 30% of all content on Nextdoor, which says it has more than 110 million verified neighbors. Somebody in your service area is asking for a plumber, a roofer or a dog groomer today.</p>
<!--fig:whyref-->
<p>The point of a system is that referrals stop being luck. You ask on purpose, you make passing you along easy, and you can see which customers, crews and neighborhoods produce them.</p>"""),

            ("When should you ask a customer for a referral?", f"""<p>Ask when the customer has just told you, in words or behavior, that they’re pleased. Not before. A referral request on an unfinished job reads as pushy, and one sent six months later lands on someone who has forgotten your name.</p>
<p>The moments that work best in the service businesses we see:</p>
<ul>
<li><b>Right after the “wow.”</b> The AC is blowing cold again on a 98-degree afternoon in Katy. The new fence is up before the HOA deadline. The customer says “you saved me.” That’s the moment.</li>
<li><b>After a five-star review or a thank-you text.</b> Someone who just wrote nice things publicly is primed. Reply with thanks, then ask.</li>
<li><b>At a natural check-in.</b> The 30-day follow-up after a remodel, the first maintenance visit, the renewal of a plan.</li>
<li><b>When the neighbor is watching.</b> Crews on a roof in Kingwood or a driveway in Cypress get asked “who are you guys?” by neighbors. Give every crew lead cards to hand out.</li>
</ul>
<!--fig:timing-->
<p>One rule we hold firmly: don’t combine the referral reward with a review request. Ask for an honest review on its own, without any incentive. Ask for referrals separately, with the reward. {SRC['gpolicy']} prohibits offering payment, discounts or free services in exchange for posting any review, positive or not. Our {L('/blog/complete-guide-google-reviews/', 'complete guide to Google reviews')} covers the review side in detail.</p>"""),

            ("What should you give for a referral?", f"""<p>Give something the customer actually wants, that you can afford on every referral, and that you can deliver within a week. That usually means one of five structures.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Reward type</th><th>Example</th><th>Works best for</th><th>Watch out for</th></tr></thead>
<tbody>
<tr><td>Account credit</td><td>[your price] off the next service</td><td>Recurring services: pool, lawn, pest, cleaning</td><td>Credits that never get used feel like nothing</td></tr>
<tr><td>Gift card</td><td>A card to a local restaurant</td><td>One-time jobs: roofing, remodeling, fences</td><td>Cash-like cards are off limits for Texas real estate license holders</td></tr>
<tr><td>Double-sided</td><td>Both the referrer and the new customer get a discount</td><td>Price-sensitive services, first-time buyers</td><td>Your margin pays twice; cap the new-customer side</td></tr>
<tr><td>Tiered</td><td>Bigger thank-you at 3 and 5 referrals</td><td>Businesses with a few superfans</td><td>Complexity; keep it to two tiers</td></tr>
<tr><td>Charity donation</td><td>A donation to a local cause per referral</td><td>Health care and other regulated fields</td><td>Confirm with counsel in regulated fields too</td></tr>
</tbody></table></div>
<p>How big? Size the reward against what a new customer is worth and what you already pay to get one. If Google Ads leads cost you a few hundred dollars per booked job, a referral reward well under that is a bargain, and you still keep the trust advantage. Our post on {L('/blog/understanding-cost-per-lead/', 'cost per lead')} walks through the math.</p>
<!--fig:rewards-->
<p>Two practical notes. Pay on a completed, paid job, not on a phone call, or you’ll be rewarding tire-kickers. And deliver the reward fast with a personal note. A thank-you that shows up two months later teaches people not to bother.</p>
<p>If you pay referrers in cash or cash equivalents, keep records. The 1099-NEC and 1099-MISC reporting threshold rose from $600 to $2,000 per payee for payments made in tax year 2026, and it’s indexed for inflation from 2027, per {SRC['1099']}. Ask your CPA how your rewards should be reported.</p>"""),

            ("Texas rules on referral fees: real estate, mortgage and health care", f"""<p>For most HVAC, plumbing, roofing, pest, pool and cleaning companies, a modest customer referral reward is ordinary business. We didn’t find a TDLR rule aimed at customer referral rewards for the trades it licenses. The rules that bite are in three fields. We’re marketers, not lawyers, so treat this as a map of where to ask questions.</p>
<h3>Real estate agents and brokers (TREC)</h3>
<p>Texas license holders can’t pay an unlicensed person valuable consideration for referring a buyer or tenant. {SRC['trec']} spells out what that means: no cash in any amount, no bank gift cards that work like cash, and no credit toward rent. Gifts of merchandise worth $50 or less at retail aren’t considered valuable consideration under TREC Rule 535.20(a), so a $50 restaurant card is fine. A drawing for a cruise isn’t, and TREC warns a referral drawing may count as an illegal lottery. Rebating part of a commission to a party in the deal is allowed under Rule 535.147(d), with the represented party’s consent where required. The statute itself is {SRC['trelaw']}.</p>
<h3>Mortgage, title and other settlement services</h3>
<p>Federal RESPA rules are stricter. Under {SRC['respa']}, no person may give or accept any fee, kickback or thing of value for referring settlement-service business on a federally related mortgage loan. Loan officers and title companies should run any referral idea past compliance first.</p>
<h3>Health care: dentists, med spas, chiropractors, therapists</h3>
<p>Texas has its own anti-kickback law that applies no matter who pays the bill. Under {SRC['oc102']}, offering or accepting remuneration for securing patients for a provider licensed by a state health care regulatory agency is a Class A misdemeanor, with felony enhancement for repeat offenders. Separately, the federal anti-kickback rules and beneficiary inducement rules apply when Medicare or Medicaid patients are involved. The OIG’s nominal-value policy allows gifts of up to $15 per item and $75 per patient per year, and never cash or cash equivalents, per {SRC['oig']}.</p>
<p>In practice, many Houston practices skip patient referral rewards entirely and send a handwritten thank-you instead, or make a donation to a local charity. Our post on {L('/blog/hipaa-compliant-marketing-healthcare-houston/', 'HIPAA-compliant marketing for Houston health care')} covers the privacy side, which matters too: don’t name a patient in a thank-you post.</p>
<!--fig:rules-->
<h3>One more for everyone: social posts</h3>
<p>If customers post about you on social media because of a reward, the incentive is a connection that should be disclosed. The {SRC['ftc']} says incentives can’t be conditioned on a positive review and should be disclosed. A referral link shared privately by text is different from a public post praising you; keep the public side clean.</p>"""),

            ("How to track referrals so the program pays for itself", f"""<p>If you can’t see it, you can’t reward it, and you won’t know if it’s working. Tracking doesn’t need special software. It needs three habits.</p>
<p><b>1. A “referred by” field that staff actually fill in.</b> Add it to your CRM or field service software (Jobber, Housecall Pro, ServiceTitan and HubSpot all support custom fields). Make it required on new customer records. The CSR asks, “How did you hear about us?” and if the answer is a person, types the name.</p>
<p><b>2. A unique way in for each referrer.</b> Options, from simplest to fanciest: a referral code printed on a card (“Tell us Maria sent you”), a short link with a UTM tag (yoursite.com/refer?ref=maria), or referral software that issues links automatically. A code is fine for most businesses under a few hundred customers.</p>
<p><b>3. A monthly look.</b> Count referrals in, booked jobs, revenue, rewards paid, and the top ten referrers. Then call the top three and thank them personally.</p>
<!--fig:funnel-->
<p>Phone calls are where referral tracking usually breaks. A neighbor gets your number from a Nextdoor thread and just calls. If you use call tracking, give your referral cards and link their own number. Our post on {L('/blog/call-tracking-which-ads-make-phone-ring/', 'call tracking')} explains how, and {L('/blog/track-form-submissions-phone-calls-ga4-google-ads/', 'tracking form fills and calls in GA4')} covers the website side.</p>
<p>And answer fast. A referred lead who waits a day cools off like any other lead. Our {L('/blog/speed-to-lead-response-time-follow-up-crm/', 'speed-to-lead guide')} has the follow-up sequence we’d use.</p>"""),

            ("Referral scripts: in person, by text and by email", f"""<p>Most owners don’t ask because they don’t know what to say. Here are the words. Edit them until they sound like you.</p>
<h3>In person (technician or owner, at job completion)</h3>
<p><i>“Glad we got that fixed before the heat this weekend. Quick favor: most of our work comes from neighbors telling neighbors. If anyone on your street needs help, here’s a card with your name on it. If they book, we’ll send you [your reward] as a thank-you.”</i></p>
<p>Short, specific, and it puts the card in their hand. Track who hands out cards; you’ll find one tech gets half the referrals.</p>
<h3>Text (sent the day after a job, to customers who opted in to texts)</h3>
<p><i>“Hi Dana, it’s Chris with [Company]. Thanks again for having us out in Cypress yesterday. If you know anyone who needs [service], this link books them with us and sends you [your reward] when the job’s done: [link]. Reply STOP to opt out.”</i></p>
<p>Only text people who gave you permission to text them, and keep marketing texts inside sensible hours. Texas SB 140 brought text messages under the state’s telephone solicitation law in 2025. Our post on {L('/blog/sms-marketing-small-business-texas-rules/', 'SMS marketing rules in Texas')} explains consent, quiet hours and registration.</p>
<h3>Email (quarterly, to your whole customer list)</h3>
<p><i>Subject: A thank-you for sending neighbors our way</i></p>
<p><i>“Most of our new customers this year came from people like you. If a friend or neighbor in The Woodlands, Spring or Conroe needs [service], forward this email or share your link. When they book, we’ll send you [your reward]. Thanks for trusting us with your home.”</i></p>
<p>Seasonal timing helps. A pest company’s referral email lands better in March, when ants show up, than in December. An HVAC company’s lands better in May. Our post on {L('/blog/email-marketing-basics/', 'email marketing basics')} covers list hygiene and sending cadence.</p>"""),

            ("How do you get more word of mouth on Nextdoor in Houston?", f"""<p>Nextdoor is where Houston suburbs do their asking. “Can anyone recommend a reliable AC company in Grogan’s Mill?” gets 40 replies by dinner. You can’t post in those threads as an advertiser and expect it to land, but you can make it easy for happy customers to name you.</p>
<p>Claim your free Nextdoor Business Page first. Then use Faves. Per {SRC['nd']}, a Fave is a neighbor vouching that they’ve actually hired you, Fave counts show on your Business Page, and more Faves raise your placement in search. Each business gets a unique Fave link to share by text, email, print or social. Put that link on your invoices and in your post-job email. Nextdoor runs its Fave Awards each fall (2026 voting ran Sept. 10 to 30), and the window stickers carry weight in neighborhoods that take the contest seriously.</p>
<!--fig:map-->
<p>Neighborhood word of mouth in Greater Houston also lives in HOA newsletters in master-planned communities like The Woodlands, Bridgeland and Cinco Ranch, MUD and civic club sponsorships, and private Facebook groups for specific subdivisions. A crew that does tidy work on one street in Kingwood often ends up with three more jobs on that street. Some owners send a postcard to the five houses on either side of every finished job; our {L('/blog/new-mover-marketing-the-woodlands-houston/', 'new mover marketing post')} covers the direct mail side.</p>
<p>If you’re weighing Nextdoor’s paid ads on top of the free tools, read our honest take on {L('/blog/is-nextdoor-advertising-worth-it/', 'whether Nextdoor advertising is worth it')}. For most service businesses, Faves and a steady habit of asking come first.</p>"""),

            ("Your first 30 days, and the mistakes we see", f"""<p>A referral program doesn’t need a launch party. It needs a reward, a way to track it, and a habit. Here’s the first month.</p>
<!--fig:plan-->
<p><b>Mistakes we see most often:</b></p>
<ul>
<li><b>Rewards that are too small to remember.</b> A $10 credit on a $4,000 roof isn’t a thank-you. Match the reward to the job.</li>
<li><b>Paying on leads, not jobs.</b> You get a flood of names and no revenue.</li>
<li><b>Mixing referrals and reviews.</b> “Leave us a five-star review and get $25” violates Google’s policy and the FTC’s guidance in one sentence.</li>
<li><b>No follow-through.</b> The reward arrives late or never. That customer won’t refer twice.</li>
<li><b>Forgetting the crew.</b> Technicians and project leads are the people customers actually like. A small bonus per referred job they generate keeps cards moving.</li>
<li><b>Asking everyone the same way.</b> A customer who has used you for five years deserves a phone call from the owner, not a form email.</li>
</ul>
<p>Referrals also work better on top of a business that’s easy to check out. When a neighbor gets your name, the first thing they do is search it. If your Google Business Profile is thin and your site is slow, some of that trust leaks away. Our {L('/services/web-design-seo-pr/', 'website and SEO team')} and {L('/services/search-marketing/', 'search marketing team')} handle that part.</p>
<p>If you want a senior strategist to build a referral program and the marketing around it for your Houston or The Woodlands business, tell us about your business and goals, and <a href="/contact/">get in touch</a>.</p>"""),
        ],
        "faq": [
            ("How much should a small business pay for a referral?",
             "Base it on what a new customer is worth and what you already pay to win one through ads. Many service businesses pay a credit or gift card worth a small fraction of the first job, and more for big-ticket work like roofing or remodeling. Pay only after the referred job is completed and paid. In regulated fields like real estate and health care, Texas limits what you can give at all."),
            ("Can a Texas real estate agent give a gift card for a referral?",
             "TREC says license holders cannot pay unlicensed people valuable consideration for referrals, which rules out cash and cash-like bank gift cards. Merchandise gifts with a retail value of $50 or less are not considered valuable consideration under TREC Rule 535.20(a), so a $50 card to a specific restaurant or store is allowed. Referral drawings for big prizes are not. Check TREC’s FAQ for current wording."),
            ("Can a dentist or med spa in Texas reward patients for referrals?",
             "Be very careful. Texas Occupations Code section 102.001 makes paying or accepting remuneration for securing patients for a state-licensed provider a crime, regardless of who pays. Federal rules add limits for Medicare and Medicaid patients, including a nominal gift cap of $15 per item and $75 per year. Many practices send thank-you notes or make charity donations instead. Ask a health care attorney first."),
            ("Do I have to send a 1099 to customers I pay for referrals?",
             "It depends on how much and how you pay. For payments made in tax year 2026, the 1099-NEC and 1099-MISC reporting threshold is $2,000 per payee, up from $600, with inflation adjustments starting in 2027. Most customer rewards fall far below that, but a heavy referrer could cross it. Keep a record of every reward and ask your CPA how to report them."),
            ("Is it OK to offer a discount for leaving a Google review?",
             "No. Google’s Maps content policy prohibits offering payment, discounts, free goods or services in exchange for posting any review, even an honest one. The FTC also says incentives cannot be conditioned on a positive review. Ask for reviews with no strings attached, and run your referral reward as a separate program. Mixing the two puts your Google Business Profile reviews at risk."),
        ],
        "figures": {
            "whyref": {
                "type": "stats",
                "title": "Why referred customers are worth chasing",
                "stats": [["16%", "Higher six-year value for referred bank customers (2011 study)"], ["18%", "Less likely to leave at any point in the same study"], ["89%", "Trust recommendations from people they know (Nielsen 2021)"], ["~30%", "Share of Nextdoor content that is neighbor business recommendations"]],
                "note": "Sources: Schmitt, Skiera and Van den Bulte, Journal of Marketing; Nielsen; Nextdoor (Sept. 2026)",
                "alt": "Statistics on the value of referral customers and neighbor recommendations for Houston and The Woodlands service businesses",
                "caption": "The bank study isn’t about home services, but the trust effect it measured is the same one your customers rely on.",
            },
            "timing": {
                "type": "steps",
                "title": "When to ask for a referral",
                "sub": "The moments that work for Houston service businesses",
                "steps": [["Job complete", "Customer says thanks or shows relief. Hand over a named referral card."], ["Next day", "Thank-you text with a referral link, to customers who opted in."], ["After a review", "Reply with thanks. Ask for referrals separately, no strings on the review."], ["30-day check-in", "Follow-up call or email after bigger projects."], ["Each season", "Quarterly email to the whole list, timed to your busy season."]],
                "alt": "Timeline of when a Houston or The Woodlands service business should ask customers for referrals",
                "caption": "Ask when the customer is happiest. Never tie the referral reward to a review.",
            },
            "rewards": {
                "type": "bars",
                "title": "Sizing a referral reward to the job",
                "sub": "Example rewards by typical job size",
                "items": [["Recurring service, $100-$200 visits", 25, "$25 credit"], ["Repair call, $300-$800", 50, "$50 card"], ["System replacement or roof", 150, "$150-$250"], ["Large remodel or pool build", 300, "$250-$500"]],
                "highlight": [2],
                "note": "Illustrative example. Real estate and health care have legal limits; see the Texas rules section.",
                "alt": "Bar chart of illustrative referral reward sizes by job size for Houston and The Woodlands service businesses",
                "caption": "Bigger jobs justify bigger thank-yous, as long as you pay only on completed work.",
            },
            "rules": {
                "type": "compare",
                "title": "Texas referral rewards: careful vs. fine",
                "left": {"title": "Get advice first", "items": ["Cash from a real estate agent to an unlicensed referrer", "Fees between mortgage, title and real estate pros", "Paying anyone to bring patients to a licensed provider", "Gifts over $15 to Medicare or Medicaid patients", "Discounts in exchange for Google reviews"]},
                "right": {"title": "Generally fine", "items": ["Account credit from a pool or pest company", "A $50 restaurant card from a Texas agent (TREC rule)", "Thank-you notes and charity donations", "Crew bonuses for referred jobs they generate", "Honest review requests with no incentive"]},
                "alt": "Comparison of referral rewards that need legal advice and those generally fine for Houston and The Woodlands businesses",
                "caption": f"Based on {SRC['trec']}, {SRC['oc102']} and {SRC['gpolicy']}. Not legal advice.",
            },
            "funnel": {
                "type": "funnel",
                "title": "A referral month, tracked",
                "stages": [["Cards and links handed out", "120"], ["Referred inquiries", "22"], ["Estimates or visits", "16"], ["Booked, paid jobs", "11"], ["Rewards sent within 7 days", "11"]],
                "note": "Illustrative example",
                "alt": "Illustrative funnel of a tracked referral program for a Houston or The Woodlands service business",
                "caption": "If the last two numbers don’t match, someone didn’t get thanked.",
            },
            "map": {
                "type": "map",
                "title": "Where neighbor word of mouth runs hot",
                "sub": "Master-planned communities with active HOAs and Nextdoor groups",
                "highlight": ["The Woodlands", "Spring", "Kingwood", "Cypress", "Katy", "Sugar Land", "Pearland", "Conroe"],
                "alt": "Map of Greater Houston communities where Nextdoor and neighbor referrals matter, including The Woodlands, Kingwood, Katy and Cypress",
                "caption": "Tight neighborhoods mean one good job can turn into three on the same street.",
            },
            "plan": {
                "type": "checklist",
                "title": "Referral program: first 30 days",
                "sub": "What to set up, in order",
                "items": ["Pick one reward and the rule for earning it", "Add a required “referred by” field to your CRM", "Print named referral cards for every crew lead", "Create a referral link or code per customer", "Claim your Nextdoor page and share your Fave link", "Write the in-person, text and email scripts", "Send the first email to past customers", "Review referrals, jobs and rewards at day 30"],
                "alt": "Checklist for launching a referral program for a Houston or The Woodlands service business in 30 days",
                "caption": "Most of this is a few hours of setup. The habit is the hard part.",
            },
        },
    },

    # ------------------------------------------------------------------ post 2: maintenance plans and memberships
    {
        "slug": "maintenance-plan-membership-marketing-home-services",
        "title": "Selling Maintenance Plans and Memberships: Recurring Revenue for Houston Home Service Companies",
        "seo_title": "Selling Maintenance Plans to Houston Homeowners",
        "desc": "How Houston HVAC, plumbing, pool and pest companies sell maintenance plans: tiers, Texas service contract rules, renewal texts, tech scripts, seasonal pushes.",
        "category": "Strategy",
        "icons": ["Google Ads", "Meta", "Google Business Profile"],
        "art": "b4",
        "hero": "wrench",
        "hero_alt": "Illustration of a wrench for maintenance plan and membership marketing by Houston and The Woodlands home service companies",
        "related": ["hvac-marketing-houston-the-woodlands", "sms-marketing-small-business-texas-rules", "car-wash-membership-marketing-houston-the-woodlands"],
        "sections": [
            (None, f"""<p>Twenty thousand. That’s roughly how many service calls Abacus Plumbing told {SRC['abacus']} it received on Feb. 19, 2021, the week after the big freeze. On a normal day the company got 500 to 700.</p>
<p>No company can answer 20,000 calls. So who got served first? On days like that, the honest answer at most well-run shops is: members.</p>
<p><b>The short answer:</b> Houston home service companies sell maintenance plans by packaging two or three tiers around seasonal tune-ups and priority service, pricing them as a monthly or annual fee, having technicians offer them on every call, and renewing them with planned emails and texts. Time your biggest pushes before summer heat and before the first freeze.</p>
<p>This playbook covers tiers, Texas rules on service contracts, scripts, renewal sequences and the marketing calendar. It’s written for HVAC, plumbing, pool and pest companies, and most of it applies to electricians and garage door shops too.</p>"""),

            ("Why memberships matter more in Houston than most markets", f"""<p>Houston demand doesn’t rise gently. It spikes. The first 95-degree week in May, a hurricane, a freeze, a summer when every AC unit in Cypress built in 2006 decides to quit at once. Your phones go from fine to buried in an afternoon, then quiet again in November.</p>
<p>A membership base smooths that out in three ways:</p>
<ul>
<li><b>Scheduled work in slow months.</b> Tune-ups booked for March and October keep techs busy when emergency calls are light. {SRC['estar']} recommends checking cooling systems in spring and heating in fall, partly because contractors get busy once summer and winter arrive.</li>
<li><b>Revenue you can predict.</b> A few hundred members paying monthly is payroll you can count on in February.</li>
<li><b>Customers who call you first.</b> A member with a leak doesn’t search Google. That’s one fewer click you pay for.</li>
</ul>
<!--fig:stats-->
<p>There’s a capacity argument, too. When a freeze or storm hits, priority for members is a promise you can actually keep, because you know how many members you have. It’s also the single most persuasive line in your sales pitch, as long as you don’t overstate it.</p>"""),

            ("What should a home maintenance plan include, and what should it cost?", f"""<p>Keep it to two or three tiers. More than that and customers stall. Every tier should include something they’ll feel (a visit, a discount) and something they’ll value in a crisis (priority).</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Trade</th><th>Basic tier</th><th>Mid tier</th><th>Top tier</th></tr></thead>
<tbody>
<tr><td>HVAC</td><td>One spring AC tune-up, priority scheduling</td><td>Spring and fall tune-ups, repair discount, waived trip fee</td><td>Two tune-ups, bigger discount, filter delivery, second system included</td></tr>
<tr><td>Plumbing</td><td>Annual inspection, water heater flush</td><td>Adds drain cleaning visit and repair discount</td><td>Adds whole-home inspection, freeze-prep visit, after-hours fee waived</td></tr>
<tr><td>Pool</td><td>Monthly chemical check</td><td>Weekly service</td><td>Weekly service, filter cleans, freeze-mode check</td></tr>
<tr><td>Pest</td><td>Quarterly exterior treatment</td><td>Quarterly plus interior, mosquito add-on</td><td>Adds termite monitoring and free re-treats</td></tr>
<tr><td>Price</td><td>[your price]/month</td><td>[your price]/month</td><td>[your price]/month</td></tr>
</tbody></table></div>
<p>We didn’t find a reliable published benchmark for Houston plan pricing, so we won’t pretend to have one. Price from your own numbers: the cost of the included visits, the discount you’re giving, and what a member is worth in future repairs and replacements. Then check what two or three local competitors charge; most post it on their sites.</p>
<p>Monthly billing usually sells better than an annual lump sum, because [your price] a month sounds smaller than twelve times that. Annual prepay can earn a small discount for customers who prefer it.</p>
<!--fig:value-->
<p>The mid tier should be the one you want most people to buy. Make it obviously better value than the basic tier and clearly cheaper than the top. Most companies that sell three tiers find the middle one does most of the volume.</p>"""),

            ("Is a maintenance plan a service contract under Texas law?", f"""<p>Probably not, if it really covers maintenance only. It gets more complicated the moment you promise to pay for repairs. This is one area where we’d ask a Texas attorney to read your plan terms before you print them.</p>
<p>Texas regulates service contracts under Occupations Code Chapter 1304, administered by TDLR. Per {SRC['scp']}, a service contract is an agreement sold for a separately stated price, for a set period, under which the provider agrees to repair, replace or maintain a product. Providers have to register: $250 to apply, with renewal fees of $250, $500 or $1,000 depending on how many contracts you sold to Texas consumers in the prior 12 months.</p>
<p>But {SRC['oc1304']} says the chapter doesn’t apply to “an agreement that provides only for scheduled maintenance for a limited period.” A plan with two tune-ups, priority scheduling and a percentage off repairs looks a lot like that exemption. A plan that says “we’ll cover parts and labor if your compressor fails” looks a lot like a service contract.</p>
<!--fig:law-->
<p>Two neighbors in the rulebook to know about. Home warranties, which cover repair or replacement of home systems and appliances, are residential service contracts, and that program {SRC['rsc']} from TREC. And your trade license still matters on every plan visit: HVAC, electrical and other licensed work stays under TDLR’s trade rules, plumbing under the State Board of Plumbing Examiners, and pest treatments under a structural pest control business license from the {SRC['tda']}.</p>"""),

            ("Auto-renewal and cancellation: what the rules say now", f"""<p>Most memberships renew automatically, and that’s where regulators look. The federal click-to-cancel rule never took effect. The Eighth Circuit vacated it in July 2025, and the FTC opened a new negative option rulemaking with an advance notice on March 11, 2026, per {SRC['rosca']}. Meanwhile the FTC keeps enforcing ROSCA for online sign-ups, which requires clear disclosure of the terms before you take billing information, the customer’s express informed consent, and a simple way to stop recurring charges.</p>
<p>Texas doesn’t yet have a general automatic renewal statute. {SRC['hb509']}, filed for the 2027 legislative session, would require disclosures at sign-up, a renewal notice 90 to 15 days before a 12-month-plus term renews, and cancellation by the same method the customer used to sign up. It would take effect Sept. 1, 2027 if it passes, so watch it.</p>
<p>Our advice doesn’t depend on how either one shakes out. State the price, term and renewal in plain words on the sign-up form. Send a reminder before every annual renewal. Let people cancel online or by phone in one step. A member who leaves easily often comes back; one who had to fight you leaves a review instead.</p>"""),

            ("Technician scripts: selling the plan at the kitchen table", f"""<p>Ads bring in calls. Technicians sell plans. Most membership growth comes from offering the plan on every single service call, because that’s when the customer is standing next to a problem.</p>
<h3>On a repair call, before the invoice</h3>
<p><i>“Before I write this up: you can save [amount] on today’s repair if you join our maintenance plan. It’s [your price] a month, includes your spring and fall tune-ups, and puts you at the front of the line if there’s a freeze or a heat wave. Want me to apply it to today’s bill?”</i></p>
<p>Applying the member discount to today’s ticket is the strongest close there is. The plan partly pays for itself before they sign.</p>
<h3>On a tune-up for a non-member</h3>
<p><i>“Your system looks good. One thing I’d point out: the capacitor is reading a bit low. It’s fine today, but we see a lot of them fail in July. Members get [discount] on parts like that and get seen first in summer. Want me to leave you the details?”</i></p>
<h3>On a pool or pest stop</h3>
<p><i>“You’ve had us out three times this year for one-off visits. On the plan, that would have been [your price] instead of [what they paid]. Want me to switch you over?”</i></p>
<!--fig:pitch-->
<p>Give techs a one-page leave-behind with the tiers, a QR code to sign up, and their own name on it. Track sign-ups by tech. A modest bonus per plan sold works in most shops, as long as it doesn’t turn into pressure selling. Customers can tell, and the cancellations follow.</p>"""),

            ("Renewal emails and texts that keep members", f"""<p>Selling a plan is half the job. The other half is the second year. Renewal is mostly about reminding members what they got.</p>
<!--fig:renewal-->
<p>A sample 30-day reminder email:</p>
<p><i>Subject: Your [Company] plan renews on [date]</i></p>
<p><i>“This year your plan covered two tune-ups, saved you [amount] on a repair in August, and got you seen the same day during the July heat. It renews on [date] at [your price] a month. Nothing to do if you’d like to keep it. If you’d like to change tiers or cancel, reply here or call [number].”</i></p>
<p>A sample text, seven days out, to members who opted in:</p>
<p><i>“[Company]: your maintenance plan renews [date]. Your fall tune-up is ready to book here: [link]. Questions? Reply or call [number]. Reply STOP to opt out.”</i></p>
<p>Texting has its own rules. Get written consent on your plan sign-up form, keep the record, and honor STOP immediately. Texas SB 140 brought texts under the state’s telephone solicitation law in 2025; our post on {L('/blog/sms-marketing-small-business-texas-rules/', 'texting rules in Texas')} explains what that means for consent-based texting. For the email side, {L('/blog/email-marketing-basics/', 'email marketing basics')} covers deliverability and list cleanup.</p>
<p>Failed payments are the quiet killer. Cards expire. Set your billing system to retry and send a friendly “update your card” email and text before you cancel anyone.</p>"""),

            ("Seasonal pushes: before summer and before the freeze", f"""<p>Plan sales follow the weather. From Sugar Land to The Woodlands, Greater Houston weather gives you two big windows and two smaller ones.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Window</th><th>Who should push</th><th>Message</th></tr></thead>
<tbody>
<tr><td>March to mid-May</td><td>HVAC, pool, pest</td><td>Spring tune-up included; be first in line before the heat</td></tr>
<tr><td>June to August</td><td>HVAC, pool</td><td>Members get seen first; sell on repair calls, not cold ads</td></tr>
<tr><td>Late October to November</td><td>Plumbing, HVAC (heat), pool</td><td>Freeze prep visit included; priority during a freeze</td></tr>
<tr><td>Days before a forecast freeze</td><td>Plumbing, pool</td><td>Existing members first; new sign-ups only if you can serve them</td></tr>
</tbody></table></div>
<p>A word on that last row. Don’t sell priority you can’t deliver. If you already can’t answer the phone, a freeze-week membership ad will create angry customers, not members. Use the forecast window to call existing members and confirm their visits.</p>
<!--fig:map-->
<p>Where to aim spring and fall ads? Neighborhoods where systems are hitting replacement age, and newer areas where homeowners have never had a maintenance relationship. Areas built out in the 1990s and 2000s in Spring, Kingwood, Cypress and Katy have a lot of original systems reaching the end of their life, and new construction in Magnolia, Conroe and Fulshear means buyers who don’t have “a guy” yet. Our {L('/blog/new-mover-marketing-the-woodlands-houston/', 'new mover marketing guide')} covers how to reach them in their first 90 days.</p>"""),

            ("Marketing the plan: ads, website and Google Business Profile", f"""<p><b>Website.</b> Give the plan its own page with the tiers, the price, what’s included, the renewal terms and a sign-up form. Link it from your main navigation. Most plan pages we see bury the price; customers leave to find one that doesn’t.</p>
<p><b>Google Ads.</b> Tune-up searches are your entry point. Keywords like “ac tune up spring tx,” “hvac maintenance plan houston,” “water heater flush the woodlands” and “pool service plan katy.” Negatives worth adding early: “diy,” “how to,” “jobs,” “salary,” “filter size,” “home depot.” Send clicks to the plan page, not your home page. Our {L('/blog/hvac-marketing-houston-the-woodlands/', 'HVAC marketing guide')} and {L('/blog/how-to-get-more-plumbing-service-calls-houston/', 'plumbing service calls post')} go deeper on campaign structure.</p>
<p><b>Meta.</b> Past customers are your best audience. Upload your customer list (with care for privacy) and show them a spring or fall plan offer. Cold audiences rarely buy a plan from a Facebook ad; they buy a tune-up, then a tech sells them the plan.</p>
<p><b>Google Business Profile.</b> Add the plan under Products or Services in your profile (Edit profile, then Products, or Services), and post a seasonal update in March and October. Our {L('/blog/pool-cleaning-service-marketing-houston-the-woodlands/', 'pool service marketing post')} and {L('/blog/how-to-get-more-pest-control-customers-houston/', 'pest control customers guide')} cover the trade-specific angles.</p>
<!--fig:funnel-->
<p>Recurring-revenue businesses outside home services run the same playbook. If you want to see it in a different setting, our {L('/blog/car-wash-membership-marketing-houston-the-woodlands/', 'car wash membership post')} is a useful comparison.</p>"""),

            ("What to track, a 90-day plan and the mistakes we see", f"""<p>Track five numbers monthly: active members, new sign-ups (by source and by tech), cancellations, failed payments recovered, and renewal rate at each anniversary. Add revenue from member repairs if your software can separate it. That last one is how you prove the plan is worth the discount.</p>
<p><b>A 90-day start:</b></p>
<ul>
<li><b>Days 1 to 30:</b> set tiers and pricing, have counsel review terms, build the plan page and sign-up form, set up billing with card retries.</li>
<li><b>Days 31 to 60:</b> train techs with the scripts, print leave-behinds, launch a past-customer email and Meta audience, add the plan to your Business Profile.</li>
<li><b>Days 61 to 90:</b> turn on tune-up search ads ahead of the season, build renewal and failed-payment sequences, review sign-ups by tech and adjust the bonus.</li>
</ul>
<p><b>Mistakes we see:</b> too many tiers; plans priced so low that the included visits lose money; promising “priority” with no system to deliver it; letting renewals happen silently until a customer disputes a charge; selling repair coverage without checking if it counts as a service contract; and running membership ads while nobody on the team is trained to sell the plan on calls.</p>
<p>We’ve built marketing for home service companies, including Weiss Air Conditioning &amp; Plumbing, and the pattern holds: the plan sells on the call, and marketing keeps the calls coming. Our {L('/services/search-marketing/', 'search')} and {L('/services/paid-social-advertising/', 'paid social')} teams handle the second part.</p>
<p>If you’d like a senior strategist to build a membership marketing plan for your company, tell us about your trade, your service area and your goals, and <a href="/contact/">get in touch</a>.</p>"""),
        ],
        "faq": [
            ("How much should an HVAC maintenance plan cost in Houston?",
             "There’s no reliable published Houston benchmark, so price from your own costs. Add up the labor and materials for the included tune-ups, the value of the repair discount and any waived fees, then add margin. Check what two or three local competitors post on their websites. Most companies bill monthly because a small monthly number sells more easily than one annual charge."),
            ("Do I need to register my maintenance plan with TDLR?",
             "Texas service contract providers register with TDLR under Occupations Code Chapter 1304, but the chapter does not apply to an agreement that provides only for scheduled maintenance for a limited period. A plan limited to tune-ups and discounts may fall under that exemption. A plan promising to cover repair or replacement costs may not. Have a Texas attorney review your terms before you sell it."),
            ("What is the difference between a maintenance plan and a home warranty in Texas?",
             "A maintenance plan typically covers scheduled visits like tune-ups or inspections, plus perks such as priority service and repair discounts. A home warranty is a residential service contract that covers repair or replacement of home systems and appliances. Home warranty companies are licensed in Texas, and oversight of that program moved from TREC to TDLR on September 1, 2021."),
            ("When is the best time to sell AC maintenance plans in Houston?",
             "Spring, from about March through mid-May, before the first long heat wave fills your schedule. ENERGY STAR recommends checking cooling systems in spring because contractors get busy once summer starts. Keep selling on repair calls through the summer, when customers feel the value of priority service, and run a second push in late October and November around freeze prep."),
            ("Can I automatically renew customer memberships in Texas?",
             "Yes, auto-renewing memberships are common, but do it transparently. The FTC enforces ROSCA for online sign-ups, which requires clear terms, express consent and a simple way to cancel. Texas has no general auto-renewal statute yet, though HB 509 was filed for 2027. Send reminders before each renewal and let members cancel the same way they joined."),
        ],
        "figures": {
            "stats": {
                "type": "stats",
                "title": "Why priority service sells in Houston",
                "stats": [["20,000", "Calls Abacus Plumbing got on Feb. 19, 2021"], ["500-700", "Its calls on a normal day"], ["2", "Seasonal checkups ENERGY STAR suggests: spring and fall"]],
                "note": "Sources: ABC13 (Feb. 2021); ENERGY STAR maintenance checklist",
                "alt": "Statistics on Houston freeze service demand and seasonal HVAC maintenance timing for The Woodlands and Houston home service companies",
                "caption": "When demand jumps 30-fold, a membership list tells you who to serve first.",
            },
            "value": {
                "type": "bars",
                "title": "What members say they value",
                "sub": "Ranking of plan perks in a typical sales conversation",
                "items": [["Priority during heat waves and freezes", 90, "High"], ["Repair discount applied today", 80, "High"], ["Included seasonal tune-ups", 65, "Medium"], ["Waived trip or after-hours fees", 50, "Medium"], ["Filter delivery and reminders", 30, "Low"]],
                "highlight": [0],
                "note": "Illustrative example based on our experience, not survey data",
                "alt": "Bar chart of maintenance plan perks Houston and The Woodlands homeowners value, from priority service to filter delivery",
                "caption": "Lead the pitch with priority and today’s discount. Tune-ups are the reason the plan exists, but rarely the reason it sells.",
            },
            "law": {
                "type": "compare",
                "title": "Maintenance plan or service contract?",
                "left": {"title": "Looks like a service contract", "items": ["Covers parts and labor if equipment fails", "Promises repair or replacement", "Sold for a separate price on top of equipment", "May require TDLR registration", "Needs an attorney’s review"]},
                "right": {"title": "Looks like a maintenance-only plan", "items": ["Scheduled tune-ups or inspections", "Priority scheduling", "Percentage off repairs you still bill", "Waived trip fees", "Limited term, such as 12 months"]},
                "alt": "Comparison of Texas service contracts and maintenance-only plans for Houston and The Woodlands HVAC, plumbing, pool and pest companies",
                "caption": f"Based on {SRC['oc1304']} and {SRC['scp']}. Not legal advice.",
            },
            "pitch": {
                "type": "checklist",
                "title": "What every tech needs to sell plans",
                "sub": "Set up before the season starts",
                "items": ["A two-sentence pitch they’ve practiced", "Authority to apply the member discount today", "A one-page leave-behind with their name", "A QR code or tablet sign-up form", "Consent checkbox for texts on the form", "Sign-ups tracked by technician", "A bonus per plan, reviewed for pressure selling"],
                "alt": "Checklist for technicians selling maintenance plans for Houston and The Woodlands home service companies",
                "caption": "The plan sells at the kitchen table, not in the ad.",
            },
            "renewal": {
                "type": "steps",
                "title": "A renewal sequence that keeps members",
                "sub": "For annual plans; adapt for monthly billing",
                "steps": [["60 days out", "Email a recap: visits done, money saved, priority calls."], ["30 days out", "Renewal notice with price, date and how to change or cancel."], ["7 days out", "Text to opted-in members with a link to book the next visit."], ["Renewal day", "Receipt email and thank-you."], ["Payment fails", "Retry the card, then email and text an update link."]],
                "alt": "Renewal email and text sequence for maintenance plan members of Houston and The Woodlands home service companies",
                "caption": "Members renew when they’re reminded what they got.",
            },
            "map": {
                "type": "map",
                "title": "Where to aim membership marketing",
                "sub": "Aging systems in established suburbs; first-time owners in new construction",
                "highlight": ["Spring", "Kingwood", "Cypress", "Katy", "Magnolia", "Conroe", "Fulshear", "The Woodlands"],
                "alt": "Map of Greater Houston suburbs to target with HVAC and plumbing maintenance plan marketing, from Kingwood and Cypress to Magnolia and Fulshear",
                "caption": "Older neighborhoods need replacements soon; new ones need a first relationship.",
            },
            "funnel": {
                "type": "funnel",
                "title": "From tune-up to renewing member",
                "stages": [["Tune-up or repair calls", "400"], ["Plan offered by tech", "320"], ["Joined a plan", "80"], ["Renewed after year one", "60"]],
                "note": "Illustrative example",
                "alt": "Illustrative funnel from service calls to renewing maintenance plan members for a Houston or The Woodlands home service company",
                "caption": "The biggest leak is usually the second step: techs who don’t offer the plan.",
            },
        },
    },

    # ------------------------------------------------------------------ post 3: website chat and AI chatbots
    {
        "slug": "website-chatbot-ai-chat-lead-capture",
        "title": "Website Chat and AI Chatbots for Lead Capture: Worth It for Houston Businesses?",
        "seo_title": "Website Chat and AI Chatbots: Worth It for Houston?",
        "desc": "Are website chat and AI chatbots worth it for Houston businesses? Live chat vs. AI vs. text-back, what to automate, TCPA and Texas SB 140, and real pricing.",
        "category": "Websites",
        "icons": ["Google Analytics", "Google Ads", "Tag Manager"],
        "art": "b3",
        "hero": "speech",
        "hero_alt": "Illustration of chat speech bubbles for website chat and AI chatbot lead capture for Houston and The Woodlands businesses",
        "related": ["speed-to-lead-response-time-follow-up-crm", "sms-marketing-small-business-texas-rules", "turn-your-website-into-a-lead-machine"],
        "sections": [
            (None, f"""<p>Our verdict first: for most Houston and The Woodlands service businesses, the best first move is missed-call text-back plus a simple “text us” widget on the website. Add an AI chatbot only if you get steady after-hours traffic and can give it accurate answers. Staffed live chat is worth it mainly for businesses with someone at a desk all day.</p>
<p>That’s the short version. The longer one depends on how your customers contact you now, who answers, and how fast.</p>
<p>Plenty of chat widgets get installed, greet every visitor with a pop-up, and quietly collect nothing. Others book jobs at 11 p.m. while the owner sleeps. The difference is rarely the software. It’s whether the chat fits how your leads actually behave, and whether a human picks up the conversation fast.</p>"""),

            ("Live chat vs. AI chat vs. text-back: what each one does", f"""<p>The three get lumped together, but they solve different problems.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Option</th><th>How it works</th><th>Best for</th><th>Weak spot</th></tr></thead>
<tbody>
<tr><td>Live chat</td><td>A staff member answers a chat window on the site in real time</td><td>Offices with someone at a desk all day: clinics, dealers, law and financial firms</td><td>Unanswered chats look worse than no chat at all</td></tr>
<tr><td>AI chatbot</td><td>Software answers questions from your content, collects details, sometimes books</td><td>After-hours traffic, repeat questions, larger sites</td><td>Wrong answers, and visitors who just want a person</td></tr>
<tr><td>Text-back and web-to-text</td><td>Missed calls get an automatic text; a site widget starts a text thread</td><td>Home services and anyone on job sites all day</td><td>Needs consent handling and carrier registration</td></tr>
<tr><td>Rules-based bot</td><td>Buttons and set questions, no AI</td><td>Simple qualifying: service, ZIP code, urgency</td><td>Feels rigid; breaks on anything off-script</td></tr>
</tbody></table></div>
<p>One thing that’s gone: Google Business Profile’s built-in chat. Per {SRC['gbpchat']}, it was discontinued July 31, 2024. Calls from your profile still come through, which is one more reason the phone and text side matters more than the website widget for many local businesses.</p>
<p>Text-back is the one most owners underrate. A plumber in Pearland on a job can’t answer a chat window. But a text that says “Sorry we missed you, this is Mike with [Company], what’s going on?” keeps the lead warm until he can call back. Customers can reply from the truck line at H-E-B.</p>"""),

            ("Does response time really matter for leads?", f"""<p>Yes, and the evidence is old but consistent. The {SRC['mit']}, presented in 2007 by James Oldroyd and InsideSales.com, reported that the odds of contacting a web lead dropped about 100 times when the first call came at 30 minutes instead of 5. Treat the exact multiple loosely; the direction holds up.</p>
<p>The better-known paper is {SRC['hbr']}, published in Harvard Business Review in 2011. Per {SRC['smart']}, the authors audited 2,241 US companies and found only 37% responded to a web lead within an hour, and the average response time among those that responded was 42 hours. {SRC['mediapost']} reported that 23% never responded at all.</p>
<!--fig:speed-->
<p>Is it any better now? Not much, at least in home services. {SRC['pied']} made 3,211 mystery-shop inquiries to locations of large home services brands between October 2025 and January 2026, and found no follow-up at all 72% of the time within 24 hours.</p>
<p>That’s the real case for chat and text automation. It doesn’t replace a fast human. It covers the gap until one shows up, and it captures a name and number from visitors who would otherwise leave. Our {L('/blog/speed-to-lead-response-time-follow-up-crm/', 'speed-to-lead guide')} covers the follow-up sequence after that first touch.</p>
<!--fig:stats-->"""),

            ("Is a website chatbot worth it for a small business in Houston?", f"""<p>It depends on three questions. Answer them honestly before you buy anything.</p>
<p><b>1. When do your visitors show up?</b> Look in GA4 (Reports, then Engagement, then Pages and screens; add an hour-of-day comparison in Explore). If a big share of your site traffic arrives after 6 p.m. and on weekends, after-hours coverage has real value. A restoration company or a 24-hour locksmith will see that. A B2B firm in the Energy Corridor probably won’t.</p>
<p><b>2. How do your best leads contact you now?</b> If 80% call, a chatbot won’t change much. Fix the phones first: answered calls, call tracking, text-back. If people mostly fill out forms, chat can catch the ones who hesitate on the form.</p>
<p><b>3. Can you answer the same 20 questions accurately?</b> AI chat is only as good as the answers you give it. If your pricing, service area and scheduling rules aren’t written down anywhere, the bot will guess. Bad guesses are worse than silence.</p>
<!--fig:fit-->
<p>Where we usually land, by type of business:</p>
<ul>
<li><b>Home services (HVAC, plumbing, roofing, pest):</b> text-back first, “text us” widget second, AI bot only for after-hours intake with a hard handoff to the on-call tech.</li>
<li><b>Medical, dental, med spa:</b> chat can help with scheduling and FAQs, but keep it away from symptoms and health details. More on that below.</li>
<li><b>Restaurants and retail:</b> mostly unnecessary. Hours, menus and booking links answer what chat would.</li>
<li><b>Higher-ticket services with longer research (remodeling, pools, B2B):</b> AI chat that answers detailed questions and books a consultation can earn its keep.</li>
</ul>"""),

            ("What to automate, and what to hand to a human", f"""<p>Automate the repetitive, low-risk parts. Hand off anything with judgment, money or emotion in it.</p>
<!--fig:split-->
<p>Good jobs for a bot: hours, service area (“Do you serve Magnolia?”), what you do and don’t do, how booking works, and collecting name, phone, ZIP code and a description of the problem. Bad jobs for a bot: quoting prices on custom work, diagnosing a problem, handling complaints, anything medical, and anything about a past invoice.</p>
<p>The handoff matters more than the bot. Decide in writing what happens when the bot collects a lead: who gets the alert, by what channel (text alert to the on-call phone beats an email nobody reads at night), and how fast they call back. Then test it on a Saturday night.</p>
<p>A sample after-hours bot greeting for a home service company:</p>
<p><i>“Hi, you’ve reached [Company]. Our office is closed, but our on-call tech handles emergencies in Houston, The Woodlands and Spring. Is this an emergency like no AC, a leak or no hot water? If so, leave your name, number and ZIP code and we’ll call you back within [time]. For anything else, we’ll reach out when we open at 7 a.m.”</i></p>
<p>Keep the promise in that last sentence realistic. If you can’t call back within the time you name, change the number.</p>"""),

            ("Privacy, TCPA and Texas SB 140 when chat turns into texting", f"""<p>Most modern chat tools move the conversation to text messages, which brings texting law with it. We’re marketers, not lawyers, so this is the lay of the land.</p>
<p><b>Replying vs. marketing.</b> Responding by text to someone who just contacted you and asked for help is very different from sending them promotions later. Marketing texts need prior consent under the federal TCPA, and FCC rules bar telephone solicitations before 8 a.m. or after 9 p.m. local time, per {SRC['cfr']}. Put a consent line in your chat and web-to-text widgets (“By sending, you agree to receive texts from [Company] about your request. Msg and data rates may apply. Reply STOP to opt out.”) and keep the record.</p>
<p><b>Texas SB 140.</b> Since Sept. 1, 2025, Texas has treated text messages as telephone solicitations under its state law. After a November 2025 court order, the State’s position is that consent-based texting doesn’t require the registration that cold texting does; the {SRC['sos']} says as much. {SRC['klg']} notes that position isn’t binding on courts, and {SRC['nlr']} lists what remains risky: cold texting and purchased lists. Our post on {L('/blog/sms-marketing-small-business-texas-rules/', 'Texas SMS marketing rules')} goes deeper.</p>
<p><b>Carrier registration.</b> Texts sent from a regular local business number through software need A2P 10DLC registration. {SRC['twilio']} says unregistered traffic gets extra fees and heavier filtering. Most text-back tools walk you through it.</p>
<p><b>Privacy.</b> The Texas Data Privacy and Security Act took effect July 1, 2024. Per the {SRC['tdpsa']}, small businesses as defined by the SBA are generally exempt, except that selling a consumer’s sensitive data requires consent. Exempt or not, post a privacy policy that mentions chat, and don’t collect what you don’t need.</p>
<p><b>Health care.</b> Texas’s AI law, TRAIGA (HB 149), took effect Jan. 1, 2026. Per {SRC['traiga']}, health care providers that use AI in a patient’s diagnosis or treatment must disclose that use. A scheduling bot isn’t diagnosing anyone, but keep it far from symptoms, and check whether your chat vendor will sign a HIPAA business associate agreement before any patient details flow through it. Our {L('/blog/hipaa-compliant-marketing-healthcare-houston/', 'HIPAA marketing post')} covers the vendor side.</p>
<p>And tell people when they’re talking to a bot. It’s simply honest, and visitors who find out later feel tricked.</p>"""),

            ("Website chat tools compared, with verified pricing", f"""<p>We compared categories rather than crowning a winner, because the right tool depends on your phones, your CRM and who answers. Prices below are what the vendors’ own pages showed in December 2026.</p>
<div class="tbl bp-tbl"><table>
<thead><tr><th>Category</th><th>Example and published price</th><th>Fits</th></tr></thead>
<tbody>
<tr><td>Chat with built-in AI, small-business plans</td><td>Tidio: Starter $33/mo billed annually (50 conversations); Growth from $63/mo; Plus from $300/mo, per {SRC['tidio']}</td><td>Small sites that want AI answers without a big contract</td></tr>
<tr><td>Help desk with AI agent</td><td>Intercom: Essential $19 per seat per month billed annually (a new-customer discount off $29), Advanced $85, Expert $132, plus $0.99 per Fin AI outcome, per {SRC['intercom']}</td><td>Businesses with real support volume and a team</td></tr>
<tr><td>Staffed live chat</td><td>LiveChat: $19 per user/month yearly or $25 monthly (Essential); $79 or $99 (Growth), per {SRC['livechat']}</td><td>Offices with someone answering all day</td></tr>
<tr><td>Text-back and review suites</td><td>Usually quote-based through sales</td><td>Home services and multi-location businesses</td></tr>
<tr><td>Built into your CRM or field service software</td><td>Often included in a plan you already pay for</td><td>Anyone already on Jobber, Housecall Pro, HubSpot or similar</td></tr>
</tbody></table></div>
<!--fig:cost-->
<p>Read the usage terms. AI products increasingly charge per conversation or per “resolution,” so a busy month costs more. Ask what counts, what happens when you hit the limit, and whether conversations sync to your CRM. Before you buy anything new, check whether your current CRM or field service software already includes web chat or text-back. It often does.</p>
<p>On Facebook and Instagram, Meta Business Suite’s inbox has free automated replies (instant replies, away messages and FAQs) under Inbox, then Automations. If a lot of your leads come in by DM, set those up before paying for anything.</p>"""),

            ("Setting it up: a 30-day rollout", f"""<p>Start small and measure. Here’s the order we’d use.</p>
<!--fig:setup-->
<p>A few setup details that make a big difference:</p>
<ul>
<li><b>Don’t pop up on page load.</b> Let the widget sit quietly in the corner, or open after 20 to 30 seconds on service pages. A chat bubble that covers the “Call now” button on a phone costs you calls. Our post on {L('/blog/mobile-first-design-houston-service-businesses/', 'mobile-first design')} explains why that matters.</li>
<li><b>Ask for the phone number early.</b> If the visitor leaves mid-chat, you can still call.</li>
<li><b>Route by urgency.</b> Emergencies alert the on-call phone. Everything else goes to the CRM for the morning.</li>
<li><b>Write the bot’s knowledge from your real FAQs.</b> Pull them from your call logs and your CSR’s memory, not from a template.</li>
</ul>"""),

            ("How to measure whether chat is working", f"""<p>Count leads and booked jobs, not conversations. A chat tool that reports “1,200 conversations” might mean 1,150 people closed a greeting.</p>
<!--fig:funnel-->
<p>Set up three things:</p>
<ul>
<li><b>A GA4 event for chat leads.</b> Most chat tools can fire an event when a visitor submits contact details; send it through Google Tag Manager and mark it as a key event. Our guide to {L('/blog/track-form-submissions-phone-calls-ga4-google-ads/', 'tracking form fills and calls in GA4 and Google Ads')} shows the setup.</li>
<li><b>A Google Ads conversion</b> imported from that event, so you can see which campaigns produce chat leads. If ads bring clicks but no calls or chats, our post on {L('/blog/google-ads-not-converting-clicks-no-calls/', 'clicks with no calls')} is the place to start.</li>
<li><b>A lead source of “chat” or “text” in your CRM,</b> so you can follow those leads through to revenue.</li>
</ul>
<p>Give it 60 to 90 days before deciding. Compare total leads (calls, forms, chats and texts together) before and after. Chat that simply moves form fills into chat windows hasn’t added anything. Chat that adds after-hours leads you never got before has.</p>
<p>Mistakes we see: bots that promise callbacks nobody makes, chat greetings that interrupt every page, AI answering price questions with made-up numbers, no alert to a human, and no tracking, so nobody knows if it’s working. A chat tool can’t fix a website that doesn’t convert; our post on {L('/blog/turn-your-website-into-a-lead-machine/', 'turning your website into a lead machine')} covers the basics first.</p>
<p>Our {L('/services/web-design-seo-pr/', 'web design and SEO team')} sets up chat, text and tracking as part of the site, not as a bolt-on. If you want a senior strategist to recommend the right setup for your Houston or The Woodlands business, tell us how your leads come in today and <a href="/contact/">get in touch</a>.</p>"""),
        ],
        "faq": [
            ("How much does a website chatbot cost for a small business?",
             "Published prices vary widely. In December 2026, Tidio’s Starter plan was $33 a month billed annually for 50 conversations, Intercom started at $19 per seat per month billed annually for new customers plus $0.99 per AI outcome, and LiveChat started at $19 per user per month on yearly billing. Many text-back suites quote through sales. Check whether your CRM already includes chat before you buy."),
            ("Is missed-call text-back legal in Texas?",
             "Replying by text to someone who just called you about their request is generally treated differently from marketing texts, but follow the rules anyway. Register your number for A2P 10DLC, include opt-out language, honor STOP replies and keep consent records. Texas SB 140 brought texts under the state’s telephone solicitation law in 2025, so avoid cold texting and purchased lists. Ask a lawyer about your setup."),
            ("Do I have to tell customers they are chatting with a bot?",
             "Texas’s TRAIGA requires health care providers to disclose AI used in a patient’s diagnosis or treatment, but it does not set a general chatbot disclosure rule for other private businesses. We recommend disclosing anyway. Name the bot as an assistant in the greeting and offer a way to reach a person. Visitors who discover later that they were talking to software tend to feel misled."),
            ("Does Google Business Profile still have a chat feature?",
             "No. Google discontinued Business Profile chat on July 31, 2024, and businesses can no longer message customers through their profile. Calls from your profile still reach you, so make sure those calls get answered or get an automatic text-back. Website chat, text widgets and Meta’s Messenger and Instagram inbox are the main messaging options left for local businesses."),
            ("What should an AI chatbot not answer for a service business?",
             "Keep it away from custom price quotes, diagnosing problems, complaints, billing disputes and anything medical. Those need a person with judgment and access to the customer’s history. Let the bot handle hours, service area, what you do, how booking works and collecting contact details, then alert a human quickly. Wrong answers from a bot cost more trust than a slower human reply."),
        ],
        "figures": {
            "speed": {
                "type": "columns",
                "title": "Most businesses still answer leads slowly",
                "sub": "Share of companies, from two mystery-shop studies",
                "labels": ["Replied within 1 hour (2011)", "Never replied (2011)", "No follow-up in 24 hrs (2026)"],
                "values": [37, 23, 72],
                "highlight": [2],
                "y_label": "%",
                "note": "Sources: HBR 2011 via SmartCompany and MediaPost; Pied Piper 2026 home services study",
                "alt": "Column chart of lead response rates from 2011 and 2026 studies, relevant to Houston and The Woodlands businesses using website chat",
                "caption": "Different studies and years, same conclusion: fast replies are rare, so they stand out.",
            },
            "stats": {
                "type": "stats",
                "title": "Lead response, by the numbers",
                "stats": [["100x", "Drop in contact odds calling at 30 minutes vs. 5 (2007 study)"], ["42 hrs", "Average response time among companies that replied (2011)"], ["72%", "Home services inquiries with no follow-up in 24 hours (2026)"]],
                "note": "Sources: Lead Response Management Study; HBR 2011; Pied Piper 2026",
                "alt": "Statistics on lead response time for Houston and The Woodlands businesses considering website chat and text-back",
                "caption": "Chat and text automation exist to close this gap, not to replace the callback.",
            },
            "fit": {
                "type": "bars",
                "title": "Where each option fits best",
                "sub": "Our first recommendation by business type",
                "items": [["Home services on job sites all day", 90, "Text-back"], ["Clinics and offices with a front desk", 75, "Live chat"], ["High-ticket, long research (pools, remodels)", 70, "AI chat"], ["24-hour emergency services", 85, "AI + on-call"], ["Restaurants and retail", 20, "Skip it"]],
                "highlight": [0],
                "note": "Illustrative example based on our experience",
                "alt": "Bar chart of which chat or text-back option fits different Houston and The Woodlands business types",
                "caption": "The right tool follows how your customers already reach you.",
            },
            "split": {
                "type": "compare",
                "title": "What a bot should and shouldn’t handle",
                "left": {"title": "Hand to a human", "items": ["Custom price quotes", "Diagnosing a problem", "Complaints and refunds", "Anything medical or legal", "Questions about a past invoice"]},
                "right": {"title": "Let the bot handle", "items": ["Hours and holiday schedule", "Service area by ZIP code", "What you do and don’t do", "How booking works", "Name, phone and problem description"]},
                "alt": "Comparison of tasks to automate with a chatbot and tasks to hand to staff for Houston and The Woodlands businesses",
                "caption": "Automate the repeat questions. Keep judgment calls with people.",
            },
            "cost": {
                "type": "bars",
                "title": "Published starting prices, Dec. 2026",
                "sub": "Lowest listed plan, per month",
                "items": [["LiveChat Essential, per user, yearly", 19, "$19/user"], ["Intercom Essential, per seat, yearly", 19, "$19 + AI"], ["Tidio Starter, billed annually", 33, "$33"], ["Tidio Plus", 300, "$300+"]],
                "highlight": [2],
                "note": "Sources: vendor pricing pages. Intercom’s $19 is a new-customer discount and adds $0.99 per Fin AI outcome.",
                "alt": "Bar chart of published website chat software prices for Houston and The Woodlands small businesses in December 2026",
                "caption": "Entry prices are low. Usage-based AI charges are where bills grow.",
            },
            "setup": {
                "type": "steps",
                "title": "A 30-day chat and text rollout",
                "sub": "For a Houston service business starting from zero",
                "steps": [["Week 1", "Turn on missed-call text-back; register for A2P 10DLC."], ["Week 1", "Write your top 20 FAQs, service area and hours."], ["Week 2", "Add a quiet text or chat widget to service pages, with consent line."], ["Week 3", "Set up alerts to the on-call phone and CRM lead source."], ["Week 4", "Add GA4 event and Google Ads conversion; test on a weekend night."]],
                "alt": "Four-week rollout plan for website chat and missed-call text-back for Houston and The Woodlands businesses",
                "caption": "Add an AI bot only after the basics work and you can see the after-hours demand.",
            },
            "funnel": {
                "type": "funnel",
                "title": "Measure chat by jobs, not chats",
                "stages": [["Widget opened", "600"], ["Conversation started", "140"], ["Contact details given", "55"], ["Called back same day", "48"], ["Booked jobs", "21"]],
                "note": "Illustrative example",
                "alt": "Illustrative funnel of website chat leads to booked jobs for a Houston or The Woodlands service business",
                "caption": "The callback step is where most chat programs leak.",
            },
        },
    },
]
