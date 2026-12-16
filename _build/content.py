"""Builds the homepage, /guides/ and sitemap.xml. Run: python3 _build/content.py ."""
import os, sys, datetime
sys.path.insert(0, os.path.dirname(__file__))
from sitekit import page, esc, BASE, BOOK
from guides_data import G, CATS
from cities import CITIES

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
TODAY = datetime.date.today().isoformat()
BYSLUG = {x["slug"]: x for x in G}


def write(path, text):
    full = os.path.join(OUT, path.strip("/"), "index.html") if not path.endswith(".xml") else os.path.join(OUT, path.strip("/"))
    os.makedirs(os.path.dirname(full) or ".", exist_ok=True)
    open(full, "w", encoding="utf-8").write(text)


def book(slug, pos):
    return f'{BOOK}?utm_source=hq&amp;utm_medium=site&amp;utm_content={slug}-{pos}'


def card(x):
    return (f'<a class="guide-card" href="/guides/{x["slug"]}/"><span class="cat">{esc(CATS[x["cat"]])}</span>'
            f'<h3>{esc(x["title"])}</h3><p>{esc(x["desc"])}</p></a>')


# ---------------- Homepage ----------------
FEATURED = ["mobile-bartending-contract", "can-mobile-bartender-buy-alcohol", "how-to-card-wedding-guest",
            "how-many-bartenders-for-100-guests", "cut-off-drunk-wedding-guest", "turn-bartending-into-a-business"]

terr = "".join(f'<li><a href="/{c["slug"]}/">{esc(c["city"])}<small>Open</small></a></li>' for c in CITIES)

HOME_FAQ = [
    ("Is the Spunky Spirits Brand License a liquor license?", "No. It's a brand license: the right to run a mobile bartending business under the Spunky Spirits name and system. Any alcohol permits your state requires are separate, and we'll help you find where to look."),
    ("Is this a job?", "No. There's no salary and no boss. You own the business, run it, staff it and keep the profits."),
    ("Does Spunky Spirits invest in my business?", "No. You fund your own business. There's a one-time license fee and a royalty on revenue, plus low startup costs. We walk through every number on your intro call."),
    ("Do I need bartending experience?", "It helps, but it isn't the main thing. The owners who grow fastest are good at building relationships with venues, planners and caterers, and at leading a team."),
    ("Where are territories available?", "Everywhere except Tampa, Florida and Western New York (Buffalo), which are already licensed. Florida cities are listed above; ask about any other area on your call."),
    ("How fast can I start?", "Our goal is your first event as quickly as possible to get you up, running, and even more importantly: profitable."),
]

home_schema = {
    "@context": "https://schema.org",
    "@graph": [
        {"@type": "Organization", "name": "Spunky Spirits Holdings", "url": BASE + "/", "logo": BASE + "/assets/spunky-dark.png",
         "sameAs": ["https://www.instagram.com/dryhirebartender/", "https://spunkyspirits.com/"]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in HOME_FAQ]},
    ],
}

home_body = f"""<main>
<section class="hero">
 <div class="wrap">
  <div>
   <span class="eyebrow">The Spunky Spirits Brand License</span>
   <h1>Own your own mobile bartending business, under a name with 20 years of 5-star events behind it.</h1>
   <p class="lead">You run it and keep the profits. We give you the brand, your territory, our playbook, the Operations Portal, training and support from day one.</p>
   <p class="tagline">We bring the system. You bring the spunk.</p>
   <div class="actions">
    <a class="btn" href="{book('home','hero')}">Book my 30-minute intro call</a>
    <a class="btn btn-ghost" href="#how">How it works</a>
   </div>
   <div class="stats">
    <div class="stat"><b>20 yrs</b><span>in business since 2006</span></div>
    <div class="stat"><b>10,000+</b><span>events poured</span></div>
    <div class="stat"><b>5.0★</b><span>average team rating</span></div>
   </div>
  </div>
  <aside class="card-dark">
   <h2>What you get</h2>
   <ul>
    <li>The Spunky Spirits name and reputation</li>
    <li>Your own territory</li>
    <li>Our playbook for selling, pricing, staffing and running events</li>
    <li>The Operations Portal for inquiries, proposals, scheduling and more</li>
    <li>Training, marketing help and direct access to our licensing team</li>
   </ul>
  </aside>
 </div>
</section>

<section id="how">
 <div class="wrap">
  <div class="section-head">
   <span class="eyebrow">How the Brand License works</span>
   <h2>Your business. Our brand and system.</h2>
  </div>
  <div class="grid3">
   <div class="card"><span class="num">01</span><h3>It's your business.</h3><p>You own it, run it, staff it and keep the profits. You also fund it, and the startup costs are low: a table, linens, a cooler, cups and mixers.</p></div>
   <div class="card"><span class="num">02</span><h3>We give you the system.</h3><p>The Spunky Spirits brand, your territory, our playbook, the Operations Portal, training and ongoing support.</p></div>
   <div class="card"><span class="num">03</span><h3>You pay for access.</h3><p>A one-time license fee and a royalty on revenue. We walk through every number on your first call.</p></div>
  </div>
  <div class="nots">
   <div><h3>Not a liquor license.</h3><p>Whether you need one depends on your state and how you run events. We'll help you find out where to look.</p></div>
   <div><h3>Not a job.</h3><p>There's no salary and no boss. You're the owner.</p></div>
   <div><h3>Not an investment from us.</h3><p>We don't pay for your startup, marketing or staff. You run it, and what you earn is yours.</p></div>
  </div>
 </div>
</section>

<section class="band">
 <div class="wrap">
  <div class="section-head">
   <span class="eyebrow">What's in the license</span>
   <h2>Twenty years of mobile bars, handed to you as a system</h2>
  </div>
  <ul class="include-list">
   <li><b>The brand</b><span>A name venues and planners already trust, so you don't start from zero reviews.</span></li>
   <li><b>Your territory</b><span>A defined area to build in, from your first event onward.</span></li>
   <li><b>The playbook</b><span>How we sell, price, staff and run events, including the hard moments at the bar.</span></li>
   <li><b>The Operations Portal</b><span>Inquiries, proposals, invoices, scheduling, staff assignments, event and packing sheets, inventory and revenue reports.</span></li>
   <li><b>Marketing help</b><span>Ad images and guidance to get your name in front of venues and hosts.</span></li>
   <li><b>Direct support</b><span>Training up front and a real person to call when you need one.</span></li>
  </ul>
 </div>
</section>

<section>
 <div class="wrap split">
  <div>
   <div class="section-head"><span class="eyebrow">Who it's for</span><h2>Built for people who can sell and lead</h2></div>
   <ul class="list">
    <li>Distributor and on-premise sales reps who already know the venues</li>
    <li>Restaurant, bar and venue managers ready to run their own business</li>
    <li>Wedding, event and catering professionals with a network of planners</li>
    <li>Bartenders and bar managers who want to own the business, not just work it</li>
    <li>Anyone with the budget to launch a business and the drive to build relationships</li>
   </ul>
  </div>
  <div class="founders">
   <span class="pill">Founders Club</span>
   <h2>Be one of the first</h2>
   <p>Our first licensees become founding members of Spunky Spirits licensing and get founding-member pricing. Ask about it on your intro call.</p>
  </div>
 </div>
</section>

<section class="band" id="territories">
 <div class="wrap">
  <div class="section-head">
   <span class="eyebrow">Open territories</span>
   <h2>Territories are open across the country</h2>
   <p style="color:var(--muted);font-size:17px">Every area is open except Tampa, Florida and Western New York (Buffalo). Here's where we're starting in Florida. Somewhere else? Tell us on the form.</p>
  </div>
  <ul class="territories">{terr}</ul>
 </div>
</section>

<section>
 <div class="wrap">
  <div class="section-head">
   <span class="eyebrow">Free guides</span>
   <h2>Getting into mobile bartending? Start here.</h2>
   <p style="color:var(--muted);font-size:17px">Straight answers from 20 years of events, from contracts and liquor rules to cutting off a guest without a scene.</p>
  </div>
  <div class="guide-grid">{''.join(card(BYSLUG[s]) for s in FEATURED)}</div>
  <p style="margin-top:22px"><a class="btn btn-ghost" href="/guides/">See all {len(G)} guides</a></p>
 </div>
</section>

<section class="dark">
 <div class="wrap">
  <h2 style="font-size:clamp(28px,3.6vw,42px)">How to get started</h2>
  <div class="steps">
   <div><b>1. Book a call</b><p>Five quick questions and a time that suits you.</p></div>
   <div><b>2. Intro call</b><p>30 minutes by phone with Joel, our Director of Licensing. We see if it's a fit.</p></div>
   <div><b>3. See the system</b><p>A demo of the Operations Portal, with all your questions answered.</p></div>
   <div><b>4. Launch</b><p>Our goal is your first event as quickly as possible to get you up, running, and even more importantly: profitable.</p></div>
  </div>
  <a class="btn btn-gold" href="{book('home','cta')}">Book my 30-minute intro call</a>
 </div>
</section>

<section class="faq">
 <div class="wrap" style="max-width:900px">
  <div class="section-head"><span class="eyebrow">Questions</span><h2>Brand License FAQ</h2></div>
  {''.join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in HOME_FAQ)}
 </div>
</section>
</main>
"""

write("/", page(slug="home", path="/",
                title="Own a Mobile Bartending Business | Spunky Spirits Brand License",
                og_title="Own a mobile bartending business with the Spunky Spirits Brand License",
                desc="Run your own mobile bartending business under the Spunky Spirits name, with 20 years of 5-star events, our playbook, Operations Portal and support behind you.",
                body=home_body, schema=home_schema))

# ---------------- Guides index ----------------
sections = ""
for key, label in CATS.items():
    items = [x for x in G if x["cat"] == key]
    sections += f'<section style="padding:40px 0 10px"><div class="wrap"><div class="section-head"><h2>{esc(label)}</h2></div><div class="guide-grid">{"".join(card(x) for x in items)}</div></div></section>'

idx_body = f"""<main>
<section style="padding-bottom:10px">
 <div class="wrap">
  <div class="section-head" style="max-width:780px">
   <span class="eyebrow">Mobile bartending guides</span>
   <h1 style="font-size:clamp(34px,4.8vw,50px)">How to start and run a mobile bartending business</h1>
   <p style="color:var(--muted);font-size:18px">Practical answers from 20 years and 10,000+ events: contracts, liquor rules, staffing, and what to do when things go sideways behind the bar. Each guide started as one of our most-watched reels.</p>
  </div>
 </div>
</section>
{sections}
<section class="dark cta-band" style="margin-top:40px">
 <div class="wrap">
  <h2>Want the whole playbook?</h2>
  <p>These guides are a few pages of it. Spunky Spirits licensees get the full playbook, the Operations Portal and a 20-year name to build on.</p>
  <a class="btn btn-gold" href="{book('guides','cta')}">Book my 30-minute intro call</a>
 </div>
</section>
</main>
"""
write("/guides/", page(slug="guides", path="/guides/",
                       title="Mobile Bartending Guides: Start and Run a Mobile Bar | Spunky Spirits",
                       desc="Free guides for starting and running a mobile bartending business: contracts, liquor rules, insurance, staffing and event-day playbook from 20 years of events.",
                       body=idx_body,
                       schema={"@context": "https://schema.org", "@type": "CollectionPage", "name": "Mobile bartending guides", "url": BASE + "/guides/"}))

# ---------------- Guide pages ----------------
LEGAL_NOTE = '<p class="note">This guide is general information, not legal, tax or insurance advice. Rules vary by state and locality. Check with your state alcohol authority, an attorney or an insurance agent before you rely on it.</p>'

for x in G:
    url = f'https://www.instagram.com/reel/{x["reel"]}/'
    body_sections = "".join(f"<h2>{esc(h)}</h2>{content}" for h, content in x["sections"])
    faq_html = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in x["faq"])
    rel = "".join(f'<li><a href="/guides/{s}/">{esc(BYSLUG[s]["title"])}</a></li>' for s in x["related"] if s in BYSLUG)
    schema = {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "Article", "headline": x["title"], "description": x["desc"], "url": f'{BASE}/guides/{x["slug"]}/',
             "author": {"@type": "Organization", "name": "Spunky Spirits Holdings"},
             "publisher": {"@type": "Organization", "name": "Spunky Spirits Holdings", "logo": {"@type": "ImageObject", "url": BASE + "/assets/spunky-dark.png"}},
             "dateModified": TODAY, "video": {"@type": "VideoObject", "name": x["title"], "description": x["desc"], "embedUrl": url + "embed", "contentUrl": url,
                                                "thumbnailUrl": BASE + "/assets/spunky-dark.png", "uploadDate": TODAY}},
            {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in x["faq"]]},
            {"@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Guides", "item": BASE + "/guides/"},
                {"@type": "ListItem", "position": 2, "name": x["title"], "item": f'{BASE}/guides/{x["slug"]}/'}]},
        ],
    }
    body = f"""<main>
<article class="article">
 <p class="crumbs"><a href="/guides/">Guides</a> › {esc(CATS[x["cat"]])}</p>
 <span class="eyebrow">{esc(CATS[x["cat"]])}</span>
 <h1>{esc(x["h1"])}</h1>
 <p class="dek">{esc(x["dek"])}</p>
 <div class="answer"><b>The short answer</b>{esc(x["answer"])}</div>
 <div class="reel">
  <blockquote class="instagram-media" data-instgrm-permalink="{url}?utm_source=ig_embed" data-instgrm-version="14">
   <a class="reel-fallback" href="{url}">Watch this on Instagram</a>
  </blockquote>
 </div>
 {body_sections}
 <h2>Common questions</h2>
 <div class="faq">{faq_html}</div>
 {LEGAL_NOTE if x.get("legal") else ""}
 <div class="license-box">
  <h2>This is one page of the Spunky Spirits playbook</h2>
  <p>Want to run your own mobile bar with the whole playbook, the Operations Portal and a 20-year name behind you? That's the Spunky Spirits Brand License.</p>
  <p style="margin-top:16px"><a class="btn btn-gold" href="{BOOK}?utm_source=hq&amp;utm_medium=guide&amp;utm_content={x["slug"]}-cta">Book my 30-minute intro call</a></p>
 </div>
 <div class="related"><h2>Related guides</h2><ul>{rel}</ul></div>
</article>
</main>
"""
    write(f'/guides/{x["slug"]}/', page(slug=x["slug"][:40], path=f'/guides/{x["slug"]}/', og_type="article",
                                        title=f'{x["title"]} | Spunky Spirits', desc=x["desc"], body=body, schema=schema,
                                        extra_scripts='<script async src="https://www.instagram.com/embed.js"></script>'))

# ---------------- Sitemap ----------------
urls = ["/", "/guides/", "/book/"] + [f'/{c["slug"]}/' for c in CITIES] + [f'/guides/{x["slug"]}/' for x in G]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + \
     "".join(f"  <url><loc>{BASE}{u}</loc><lastmod>{TODAY}</lastmod></url>\n" for u in urls) + "</urlset>\n"
write("/sitemap.xml", sm)
print(f"built home, guides index, {len(G)} guides, sitemap ({len(urls)} urls)")
