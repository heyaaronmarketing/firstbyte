#!/usr/bin/env python3
"""Build the local industry landing pages at /industries/<slug>/ from tools/industry_landing_data.py.

    python3 tools/build_industry_landing.py     # from the repo root; safe to re-run

Header, footer, form and partner badges come from /industries/service/, so a change there carries over.
Each page is also linked from /industries/service/, its blog guide, the sitemap and llms.txt: a page
nothing links to is hard for Google to find or trust. The build stops if two pages share too much wording.
"""
import datetime, html, itertools, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from industry_landing_data import PAGES

SITE, BASE, TODAY = "site", "https://firstbyte.agency", datetime.date.today().isoformat()
MAX_SHARED = 0.08   # share of 6-word phrases two pages may have in common
rd = lambda p: open(p, encoding="utf-8").read()
def wr(p, s):
    os.makedirs(os.path.dirname(p), exist_ok=True); open(p, "w", encoding="utf-8").write(s)
e = lambda s: html.escape(s, quote=False)
q = lambda s: html.escape(s)
strip = lambda s: re.sub(r"<[^>]+>", "", s)

def words(p):
    t = " ".join([p["sub"], p["search_h"], p["search_p"], p["rules_h"], p["rules_p"], p["local_h"], p["local_p"], p["cost_h"], p["cost_p"]]
                 + [x for s in p["searches"] + p["plays"] + p["faqs"] for x in s] + p["rules"])
    w = re.findall(r"[a-z0-9’']+", strip(t).lower())
    return len(w), {tuple(w[i:i + 6]) for i in range(len(w) - 5)}
W = {p["slug"]: words(p) for p in PAGES}
worst = max(((len(W[a][1] & W[b][1]) / min(len(W[a][1]), len(W[b][1])), a, b) for a, b in itertools.combinations(W, 2)), default=(0, "", ""))
if worst[0] > MAX_SHARED: sys.exit(f"STOP: {worst[1]} and {worst[2]} share {worst[0]:.0%} of their wording. Rewrite one.")

shell = rd(f"{SITE}/industries/service/index.html")
shell = re.sub(r"<!-- il-index:start -->.*?<!-- il-index:end -->\n?", "", shell, flags=re.S)
nav = shell[shell.index('<div class="fb svc-page'):shell.index('<section class="sv-hero')].replace('"fb svc-page "', '"fb svc-page il"')
badges = re.search(r'<div class="awards rv">.*?</ul></div>', shell, re.S)[0]
svcs = re.search(r'<div class="ix-svc-row">.*?</a></div>', shell, re.S)[0]
form = re.search(r'<form class="form ca-form".*?</form>', shell, re.S)[0]
foot = shell[shell.index('<footer class="foot"'):]
logo = {k: re.search(rf'<img src="/assets/firstbyte/{k}\.png"[^>]*>', shell)[0] for k in ("weiss", "g4", "omega", "verve", "skinlab", "thrive")}
graph = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', shell, re.S)[1])
cards = {p["guide"]: rd(f"{SITE}/blog/{p['guide']}/index.html") for p in PAGES}
lbl = lambda t: f'<span class="lbl"><span class="tri"></span>{t}</span>'
sec = '<section class="sec sv-sec" style="border-top: 1px solid var(--line)">\n<div class="wrap">'

def page(p):
    url = f"{BASE}/industries/{p['slug']}/"
    og = re.search(r'og:image" content="([^"]+)"', cards[p["guide"]])[1]
    gtitle = html.unescape(re.search(r"<h1[^>]*>(.*?)</h1>", cards[p["guide"]], re.S)[1]); gtitle = re.sub(r"\s+", " ", strip(gtitle)).strip()
    head = shell[:shell.index('<script type="application/ld+json">')]
    head = head.replace(f"{BASE}/industries/service/", url)
    old_t, old_d = re.search(r"<title>(.*?)</title>", head)[1], re.search(r'<meta name="description" content="([^"]*)"', head)[1]
    head = head.replace(old_t, e(p["title"])).replace(old_d, q(p["desc"]))
    head = re.sub(r'(og:image"|twitter:image") content="[^"]*"', rf'\1 content="{og}"', head)
    head = re.sub(r'og:image:alt" content="[^"]*"', f'og:image:alt" content="{q(p["h1"])}"', head)
    g = json.loads(json.dumps(graph)); biz, svc, wp, bc, faq = g["@graph"]
    svc.update({"@id": url + "#service", "name": p["h1"], "serviceType": p["name"] + " marketing", "url": url, "audience": {"@type": "BusinessAudience", "name": p["noun"]}, "description": p["desc"]})
    crumbs = [("Home", BASE + "/"), ("Home Services & Health", f"{BASE}/industries/service/"), (p["name"] + " marketing", url)]
    items = [{"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(crumbs)]
    bc["itemListElement"] = items
    wp.update({"@id": url + "#webpage", "url": url, "name": p["title"], "description": p["desc"], "about": {"@id": url + "#service"}, "breadcrumb": {"@type": "BreadcrumbList", "itemListElement": items}})
    faq.update({"@id": url + "#faq", "mainEntity": [{"@type": "Question", "name": a, "acceptedAnswer": {"@type": "Answer", "text": b}} for a, b in p["faqs"]]})
    tail = shell[shell.index("</script>", shell.index("application/ld+json")):shell.index("<body")]
    tail = tail.replace('<link rel="alternate"', '<link rel="stylesheet" href="/assets/firstbyte/industry-landing.css?v=2">\n<link rel="alternate"', 1)
    head += '<script type="application/ld+json">\n' + json.dumps(g, indent=1, ensure_ascii=False) + "\n" + tail + '<body style="margin: 0; background: #0a090b">\n'

    calls = "".join(f'<div class="call{" on" if i == 0 else ""}"><span class="tdot"></span><div><b>{e(a)}</b><small>{e(b)}</small></div><em{"" if c in ("Booked", "Joined", "Scheduled", "Consult set") else " class=\"w\""}>{e(c)}</em></div>' for i, (a, b, c) in enumerate(p["leads"]))
    logos = f'<div class="ix-logos">{"".join(logo[k] for k in p["logos"])}</div>' if p["logos"] else ""
    rows = "".join(f'<div class="il-row rv"><h3>{e(a)}</h3><ul class="il-q">{"".join(f"<li>{e(x.strip())}</li>" for x in b.split(","))}</ul><p><small>What should come up</small>{e(c)}</p></div>' for a, b, c in p["searches"])
    plays = "".join(f'<div class="ix-play"><h3>{e(a)}</h3><p>{e(b)}</p></div>' for a, b in p["plays"])
    bench = p["bench"]
    if p["quote"]:
        n, l, t, who = p["quote"]
        proof = f'<figure class="il-quote rv"><div><b>{n}</b><span>{l}</span></div><div><blockquote>“{t}”</blockquote><figcaption>{who}</figcaption></div></figure>'
    else:
        href, l, n, t = p["case"]
        proof = f'<a class="case-cta rv" href="{href}"><span class="lbl">Case study · {l}</span><b>{n}</b><span class="cc-l">{t}</span><span class="cc-go">Read the case study →</span></a>'
    qa = "".join(f'<details class="qa"><summary><span>{e(a)}</span><span class="pm" aria-hidden="true"></span></summary><p>{e(b)}</p></details>' for a, b in p["faqs"])
    others = "".join(f'<a class="chip" href="/industries/{o["slug"]}/">{e(o["name"])}</a>' for o in PAGES if o is not p) + '<a class="chip" href="/industries/service/">All home services &amp; health</a>'
    f = form.replace(" selected>Home services", ">Home services")
    f = re.sub(rf'(data-slug="{p["form"]}")', r"\1 selected", f, count=1)
    f = f.replace("<b>Talk to our team</b>", f"<b>Get more leads for your {'shop' if p['topic'].startswith('home') else 'firm' if 'law' in p['slug'] else 'clinic' if 'vet' in p['slug'] or 'chiro' in p['slug'] else 'med spa' if 'spa' in p['slug'] else 'practice'}</b>")
    body = f"""{nav}
<section class="sv-hero ix-hero">
<div class="glow" style="width: 640px; height: 640px; left: -240px; top: -140px; background: #be00bb; opacity: .2"></div>
<div class="glow" style="width: 520px; height: 520px; right: -160px; top: 120px; background: #0054ff; opacity: .2"></div>
<div class="wrap ix-grid">
<div class="sv-copy">
<h1 class="seo-h1"><span class="tri"></span>{e(p['h1'])}</h1>
<p class="sv-disp">{e(p['disp'][0])}<br><span class="cy">{e(p['disp'][1])}</span></p>
<p class="sub">{e(p['sub'])}</p>
<div class="cta-row"><a class="btn btn-p" href="#contact">Get in touch <span class="arr">→</span></a><a class="btn btn-g" href="tel:+17135780634">Call (713) 578-0634</a></div>
{logos}
</div>
<div class="ix-vis"><div class="ix-calls"><span class="lbl">A good day · example</span>{calls}</div></div>
</div>
</section>

{sec}
<div class="head rv"><h2 class="h2">{e(p['search_h'])}</h2><p class="side">{e(p['search_p'])}</p></div>
<div class="il-rows">{rows}</div>
</div>
</section>

{sec}
<div class="head rv"><h2 class="h2">What we’d run for {e(p['noun'])}</h2></div>
<div class="ix-plays">{plays}</div>
<div class="ix-svcs">{lbl('The services behind it')}{svcs}</div>
</div>
</section>

{sec}
{proof}
</div>
</section>

{sec}
<div class="il-two"><div class="rv"><h2 class="h2">{e(p['rules_h'])}</h2><p class="il-lede">{e(p['rules_p'])}</p></div>
<ul class="il-list rv">{"".join(f"<li><span>{r}</span></li>" for r in p['rules'])}</ul></div>
</div>
</section>

{sec}
<div class="il-two"><div class="rv"><h2 class="h2">{e(p['local_h'])}</h2><p class="il-lede">{p['local_p']}</p><ul class="il-places" aria-label="Areas we work in">{"".join(f"<li>{e(x)}</li>" for x in p['places'])}</ul></div>
<div class="rv"><div class="il-bench"><b>{bench[0]}</b><p>{e(bench[1])}</p><small>Source: <a class="il-src" href="{bench[2]}" rel="noopener" target="_blank">{e(bench[3])}</a></small></div>
<h3 style="font-family: 'Funnel Display', sans-serif; font-size: 30px; letter-spacing: -.02em; margin: 36px 0 0">{e(p['cost_h'])}</h3><p class="il-lede" style="margin-top: 12px">{e(p['cost_p'])}</p></div></div>
<div class="il-guide"><p>Want to do it yourself first? Read our full guide: {e(gtitle)}</p><a class="btn btn-g" href="/blog/{p['guide']}/">Read the guide <span class="arr">→</span></a></div>
<div style="margin-top: 40px">{badges}</div>
</div>
</section>

<section class="sec sv-sec" style="border-top: 1px solid var(--line)">
<div class="wrap ix-two">
<div><h2 class="h2" style="font-size: clamp(36px,4.4vw,64px); margin-bottom: 28px">Common questions<span class="cy">.</span></h2><div class="faq-list">{qa}</div>
<div style="margin-top: 40px">{lbl('More industries we market')}<div class="ca-chips" style="margin-top: 16px">{others}</div></div></div>
{f}
</div>
</section>

"""
    return head + body + foot

for p in PAGES: wr(f"{SITE}/industries/{p['slug']}/index.html", page(p))

# links in: the parent industry page
block = '<!-- il-index:start -->\n' + sec + '\n<div class="head rv"><div>' + lbl("By business") + '<h2 class="h2">Find <span class="cy">your trade.</span></h2></div><p class="side">What we’d run, what it costs and the Texas rules to know, for each kind of business.</p></div>\n<div class="ca-chips">' + "".join(f'<a class="chip" href="/industries/{p["slug"]}/">{e(p["name"])} marketing</a>' for p in PAGES) + "</div>\n</div>\n</section>\n<!-- il-index:end -->\n"
at = shell.index("<!-- fb-related:start -->"); wr(f"{SITE}/industries/service/index.html", shell[:at] + block + shell[at:])
# links in: each blog guide, just above its closing article tag
for p in PAGES:
    f = f"{SITE}/blog/{p['guide']}/index.html"; s = re.sub(r"<!-- il-link:start -->.*?<!-- il-link:end -->\n?", "", rd(f), flags=re.S)
    m = re.search(r'<h2[^>]*>\s*(?:Frequently asked|Common questions|FAQ)', s) or re.search("</article>", s)
    link = f'<!-- il-link:start --><p>Rather have someone run this for you? See what we do as a <a href="/industries/{p["slug"]}/">{e(p["name"].lower() if p["name"] != "HVAC" else "HVAC")} marketing agency in The Woodlands and Houston</a>.</p><!-- il-link:end -->\n'
    wr(f, s[:m.start()] + link + s[m.start():])
# sitemap + llms.txt
sm = rd(f"{SITE}/sitemap.xml")
for p in PAGES:
    u = f"{BASE}/industries/{p['slug']}/"
    if u not in sm: sm = sm.replace("</urlset>", f"  <url>\n    <loc>{u}</loc>\n    <lastmod>{TODAY}</lastmod>\n    <priority>0.8</priority>\n  </url>\n</urlset>")
wr(f"{SITE}/sitemap.xml", sm)
ll = re.sub(r"\n## Industry pages\n.*?(?=\n## |\Z)", "", rd(f"{SITE}/llms.txt"), flags=re.S).rstrip("\n")
wr(f"{SITE}/llms.txt", ll + "\n\n## Industry pages\n" + "".join(f"- [{p['h1']}]({BASE}/industries/{p['slug']}/)\n" for p in PAGES))
print(f"{len(PAGES)} pages. Most similar pair: {worst[1]} / {worst[2]}, {worst[0]:.1%} shared. Unique words per page: {min(v[0] for v in W.values())}-{max(v[0] for v in W.values())}")
