"""Shared page shell for spunkyspiritshq.com (homepage and guides)."""
import html, json

BASE = "https://spunkyspiritshq.com"
BOOK = "/book/"

HEAD = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canonical}">
<meta property="og:title" content="{og_title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canonical}">
<meta property="og:type" content="{og_type}">
<meta property="og:image" content="{base}/assets/spunky-dark.png">
<link rel="icon" href="/assets/spunky-dark.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;1,400&family=Figtree:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/style.css">
<link rel="stylesheet" href="/assets/content.css">
<!-- Google tag (GA4 property: Spunky Spirits Licensing) -->
<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-5J33LCM3"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
</script>
{schema}
</head>
<body>
"""

HEADER = """<header class="top">
 <div class="wrap">
  <a class="brand" href="/"><img src="/assets/spunky-dark.png" alt="Spunky Spirits Bartending Service" width="120" height="66"><small>Brand License</small></a>
  <nav class="mainnav" aria-label="Main">
   <a href="/#how">How it works</a>
   <a href="/#territories">Territories</a>
   <a href="/guides/">Guides</a>
  </nav>
  <a class="btn" href="{book}?utm_source=hq&amp;utm_medium=site&amp;utm_content={slug}-header">Book my intro call</a>
 </div>
</header>
"""

FOOTER = """<footer>
 <div class="wrap">
  <a href="/"><img class="footlogo" src="/assets/spunky-light.png" alt="Spunky Spirits Bartending Service" width="130" height="71"></a>
  <nav class="footnav" aria-label="Site links">
   <a href="/">Brand License home</a>
   <a href="/guides/">Mobile bartending guides</a>
   <a href="/#territories">Open territories</a>
   <a href="{book}?utm_source=hq&amp;utm_medium=site&amp;utm_content={slug}-footer">Book an intro call</a>
   <a href="https://www.instagram.com/dryhirebartender/">Instagram</a>
  </nav>
  <p class="footnote">Spunky Spirits Holdings licenses the Spunky Spirits brand, playbook and Operations Portal to people who want to own a mobile bartending business. Spunky Spirits Holdings is the licensing company behind <a href="https://spunkyspirits.com/">SpunkySpirits.com</a>.</p>
  <p>&copy; Spunky Spirits Holdings. The Spunky Spirits Brand License grants the right to operate a mobile bartending business under the Spunky Spirits name and system. It is not a liquor license. Licensees are responsible for any state and local licenses their business requires. Guides are general information, not legal, tax or insurance advice. No earnings are promised or implied.</p>
 </div>
</footer>
<div class="mobile-cta"><a class="btn" href="{book}?utm_source=hq&amp;utm_medium=site&amp;utm_content={slug}-sticky">Book my 30-minute intro call</a></div>
<script>
document.addEventListener('click',function(e){{
  var a=e.target.closest&&e.target.closest('a[href]'); if(!a||typeof gtag!=='function')return;
  var href=a.getAttribute('href'), page=location.pathname;
  var m=href.match(/utm_content=([a-z0-9-]+)-(header|hero|footer|sticky|cta|inline)/);
  if(href.indexOf('/book/')===0&&m){{gtag('event','intro_call_click',{{city:'hq',page:page,position:m[2],link_url:href}});return;}}
  if(href.indexOf('/guides/')===0&&page.indexOf('/guides/')===0){{gtag('event','guide_link_click',{{page:page,link_url:href}});}}
}});
</script>
{extra_scripts}
</body>
</html>
"""


def esc(s):
    return html.escape(s, quote=True)


def page(*, slug, title, desc, path, body, og_title=None, og_type="website", schema=None, extra_scripts=""):
    canonical = BASE + path
    sch = ""
    if schema:
        sch = '<script type="application/ld+json">' + json.dumps(schema, ensure_ascii=False) + "</script>"
    return (HEAD.format(title=esc(title), desc=esc(desc), canonical=canonical, og_title=esc(og_title or title),
                        og_type=og_type, base=BASE, schema=sch)
            + HEADER.format(book=BOOK, slug=slug)
            + body
            + FOOTER.format(book=BOOK, slug=slug, extra_scripts=extra_scripts))
