#!/usr/bin/env python3
"""Emit the 8 Once Loved Consignment (Wells MN) pages with shared chrome + style.css +
sitemap + robots + favicon. Facts only from the card body (t_54efd3b3) + the Faribault
County Register opening article 2026-12-27 ("New consignment store open in Wells",
Chuck Hunt) + the shop's own GBP listing photos. Phone parsed, never hand-typed."""
import pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent
PUB = ROOT / "public"
ORIGIN = "https://once-loved-consignment-demo.up.railway.app"

BIZ = "Once Loved Consignment"
BIZ_FULL = "Once Loved Consignment Store"
ADDR1 = "14 S Broadway"
ADDR2 = "Wells, MN 56097"
PHONE_RAW = "507-383-9856"
_m = re.match(r"(\d{3})-(\d{3})-(\d{4})$", PHONE_RAW)
PHONE_DISPLAY = f"({_m.group(1)}) {_m.group(2)}-{_m.group(3)}"
PHONE_TEL = f"+1{_m.group(1)}{_m.group(2)}{_m.group(3)}"
EMAIL = "manda_sorensen@yahoo.com"
HOURS_LONG = "Monday–Saturday, 12:30–2:30 PM · online shopping 24/7"
GEO = {"latitude": 43.7449723, "longitude": -93.7256074}
MAPQ = "14+South+Broadway,+Wells,+MN+56097"

def esc(s): return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

HEADER = f"""<header class="site">
  <div class="wrap bar">
    <a class="brand" href="/" aria-label="{BIZ} home">
      <span class="mark">Once <em>Loved</em></span>
      <small>Consignment &amp; vintage · downtown Wells</small>
    </a>
    <nav class="main" aria-label="Primary">
      <a href="/">Home</a>
      <a href="/shop-online-wells-mn">Shop</a>
      <a href="/sell-consignment-wells-mn">Consign With Us</a>
      <a href="/about">Our Story</a>
      <a href="/contact">Visit</a>
    </nav>
  </div>
</header>"""

FOOTER = f"""<footer class="foot">
  <div class="wrap cols">
    <div class="brand">{BIZ_FULL}<small>Consignment and vintage in downtown Wells — every piece gets a second chapter.</small></div>
    <div class="fcol">
      <b>Visit</b>
      <ul>
        <li>{ADDR1}</li>
        <li>{ADDR2}</li>
        <li>{HOURS_LONG}</li>
      </ul>
    </div>
    <div class="fcol">
      <b>Explore</b>
      <ul>
        <li><a href="/shop-online-wells-mn">Shop online</a></li>
        <li><a href="/sell-consignment-wells-mn">Consign with us</a></li>
        <li><a href="/about">Our story</a></li>
        <li><a href="/contact">Visit or write</a></li>
      </ul>
    </div>
    <div class="fcol">
      <b>Contact</b>
      <ul>
        <li><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></li>
        <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li>Next door to the Wells Post Office</li>
      </ul>
    </div>
  </div>
  <div class="footline">{BIZ_FULL} · {ADDR1}, {ADDR2} · {PHONE_DISPLAY}</div>
</footer>"""

def page(fname, title, desc, body, ld, canonical_path, nav_current=None):
    nav = HEADER
    if nav_current:
        nav = nav.replace(f'<a href="/{nav_current}">', f'<a href="/{nav_current}" aria-current="page">')
    html = f"""<!doctype html>
<html lang="en">
<head>
<!-- BUILT-2026-12-27 — {BIZ_FULL}, Wells MN -->
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="noindex, nofollow">
<link rel="canonical" href="{ORIGIN}{canonical_path}">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{ORIGIN}{canonical_path}">
<meta property="og:image" content="{ORIGIN}/og.png">
<meta property="og:site_name" content="{BIZ}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="stylesheet" href="/style.css">
{ld}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
{nav}
<main id="main">
{body}
</main>
{FOOTER}
</body>
</html>
"""
    (PUB / fname).write_text(html, encoding="utf-8")
    print("wrote", fname, len(html))

def ldjson(obj):
    import json
    return '<script type="application/ld+json">\n' + json.dumps(obj, ensure_ascii=False, indent=1) + '\n</script>'

# ---------- shared JSON-LD pieces ----------
localbiz = {
    "@context": "https://schema.org",
    "@type": ["LocalBusiness", "Store"],
    "name": BIZ_FULL,
    "description": "A consignment and vintage shop in downtown Wells, Minnesota — clothing, housewares, glassware, toys, shoes, hats and more, each piece on consignment, plus online shopping and shipping.",
    "url": ORIGIN + "/",
    "telephone": PHONE_TEL,
    "email": EMAIL,
    "image": ORIGIN + "/og.png",
    "slogan": "Consignment and vintage in downtown Wells.",
    "address": {"@type": "PostalAddress", "streetAddress": ADDR1, "addressLocality": "Wells",
                "addressRegion": "MN", "postalCode": "56097", "addressCountry": "US"},
    "geo": {"@type": "GeoCoordinates", "latitude": GEO["latitude"], "longitude": GEO["longitude"]},
    "hasMap": "https://www.google.com/maps/search/?api=1&query=" + MAPQ,
    "priceRange": "$$",
    "openingHoursSpecification": [
        {"@type": "OpeningHoursSpecification",
         "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"],
         "opens": "12:30", "closes": "14:30"}
    ]
}
faq = {
    "@context": "https://schema.org",
    "@type": "FAQPage",
    "mainEntity": [
        {"@type": "Question", "name": "What is Once Loved Consignment?",
         "acceptedAnswer": {"@type": "Answer", "text": "A consignment and vintage shop at 14 S Broadway in downtown Wells, Minnesota. People bring in items to sell on a 50/50 split, and shoppers find clothing, housewares, glassware, toys, shoes, hats and more — in the store or online."}},
        {"@type": "Question", "name": "Where is Once Loved Consignment?",
         "acceptedAnswer": {"@type": "Answer", "text": "At 14 S Broadway in downtown Wells, Minnesota, next door to the Wells Post Office. Call " + PHONE_DISPLAY + " or write to " + EMAIL + "."}},
        {"@type": "Question", "name": "What are the store hours?",
         "acceptedAnswer": {"@type": "Answer", "text": "The storefront is open Monday through Saturday, 12:30 to 2:30 PM. Online shopping is available 24 hours a day, seven days a week."}},
        {"@type": "Question", "name": "How does consignment work here?",
         "acceptedAnswer": {"@type": "Answer", "text": "You bring items in, the owner prices them with the seller's input, and when an item sells the seller and the shop split the sale 50/50. If an item has to be shipped to a buyer, the split becomes 60/40 to cover the shipping cost."}},
        {"@type": "Question", "name": "Do you ship?",
         "acceptedAnswer": {"@type": "Answer", "text": "Yes. Almost all items are posted online, buyers can purchase them from anywhere, and the shop ships 25 to 30 packages a week."}}
    ]
}
def breadcrumb(trail):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i+1, "name": n, "item": ORIGIN + u}
                                 for i, (n, u) in enumerate(trail)]}

home_ld = ldjson(localbiz) + "\n" + ldjson(faq) + "\n" + ldjson(breadcrumb([("Home", "/")]))

# ---------- 1. index ----------
index_body = f"""
<section class="hero">
  <div class="wrap">
    <p class="kick">Downtown Wells · Minnesota</p>
    <h1>Once <span class="accent">Loved</span> Consignment</h1>
    <p class="tag">Every piece has a story. Here, they get a second chapter.</p>
    <p class="sub">A consignment and vintage shop on South Broadway — clothing, housewares,
    glassware, toys and more, brought in by neighbors and priced to move. Browse the floor
    in person, or shop online any time of day.</p>
    <div class="cta">
      <a class="btn solid" href="/contact">Plan a visit</a>
      <a class="btn ghost" href="/sell-consignment-wells-mn">Consign with us</a>
    </div>
    <div class="tags" aria-label="Shop facts">
      <span class="tagchip">50/50 seller split</span>
      <span class="tagchip">Open Mon–Sat 12:30–2:30</span>
      <span class="tagchip">Online shopping 24/7</span>
      <span class="tagchip">Next door to the Post Office</span>
    </div>
  </div>
</section>

<section class="band">
  <div class="wrap cards3">
    <article class="card">
      <h2>Shop the floor</h2>
      <p>Clothing racks, wooden crates of housewares, shelves of glassware and knick-knacks,
      shoes, hats and framed art — the kind of hunting trip where every corner holds something
      useful, vintage, or both.</p>
      <p><a href="/shop-online-wells-mn">What you'll find →</a></p>
    </article>
    <article class="card">
      <h2>Sell on consignment</h2>
      <p>Bring us what your family has outgrown or finished with. The owner prices each item
      with the seller's input, and when it sells you split the profit 50/50. Over 30 people
      already consign here — and many have more to bring.</p>
      <p><a href="/sell-consignment-wells-mn">How it works →</a></p>
    </article>
    <article class="card">
      <h2>Shop online, any time</h2>
      <p>Almost every item gets posted online, and buyers across the region order from it.
      The shop ships 25 to 30 packages a week — the Post Office is right next door, so
      orders leave fast.</p>
      <p><a href="/shop-online-wells-mn">Shop online →</a></p>
    </article>
  </div>
</section>

<section class="visit">
  <div class="wrap visitgrid">
    <div>
      <h2>Come see it in person</h2>
      <p class="bigaddr">{ADDR1}<br>{ADDR2}</p>
      <p>Downtown Wells, Minnesota — the storefront is open Monday through Saturday,
      12:30 to 2:30 PM. The Wells Post Office is right next door.</p>
      <p><a class="btn solid" href="/contact">Hours, map &amp; contact</a></p>
    </div>
    <div class="storybox">
      <h3>A full-circle story</h3>
      <p>Owner Amanda Petersen always wanted a consignment, vintage or antiques store.
      In November 2026 she and her sister Megan bought the Broadway building and made it
      happen — with a grand-opening ribbon cutting with the Wells Chamber of Commerce on
      December 18. <a href="/about">Read the story →</a></p>
    </div>
  </div>
</section>
"""
page("index.html", "Once Loved Consignment — Consignment & Vintage Shop in Wells, MN",
     "Once Loved Consignment Store: a consignment and vintage shop at 14 S Broadway in downtown Wells, Minnesota. Shop the floor or online, or consign with a 50/50 split.",
     index_body, home_ld, "/", nav_current="")

# ---------- 2. shop detail ----------
shop_body = f"""
<section class="hero slim">
  <div class="wrap">
    <p class="kick">Wells, Minnesota</p>
    <h1>What you'll <span class="accent">find</span></h1>
    <p class="sub">Consignment and vintage goods from all over Faribault County and beyond —
    every piece secondhand, most of it one-of-a-kind, all of it priced to sell.</p>
  </div>
</section>

<section class="band">
  <div class="wrap twocol">
    <div>
      <h2>On the shelves</h2>
      <p>The floor is a hunting ground: clothing racks with everything from flannel to jeans,
      wooden crates stacked with vases, mugs and tins, white shelving packed with glassware
      and plates, shoes and hats on the racks, framed art on the walls, and bins of small
      toys and keepsakes for the kids. New stock arrives constantly — over 30 consignors
      have already brought items through the door, and more are on the way.</p>
      <h2>Shop online, 24/7</h2>
      <p>You don't have to make it to South Broadway to browse. Almost every item in the
      shop gets posted online, so you can shop from the couch at midnight if you want to.
      Buyers order from across the region, and the shop ships 25 to 30 packages a week.</p>
      <p><a class="btn solid" href="/contact">Ask about an item</a></p>
    </div>
    <aside class="sidebox">
      <h3>The store, at a glance</h3>
      <ul class="plainlist">
        <li><b>Where:</b> {ADDR1}, {ADDR2} — downtown Wells, next door to the Post Office</li>
        <li><b>Storefront hours:</b> Monday–Saturday, 12:30–2:30 PM</li>
        <li><b>Online:</b> 24 hours a day, 7 days a week</li>
        <li><b>Shipping:</b> 25–30 packages out every week</li>
        <li><b>Phone:</b> <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></li>
      </ul>
    </aside>
  </div>
</section>
"""
shop_ld = ldjson({"@context": "https://schema.org", "@type": "Service",
    "serviceType": "Consignment and vintage retail",
    "provider": {"@type": "LocalBusiness", "name": BIZ_FULL, "telephone": PHONE_TEL},
    "areaServed": {"@type": "City", "name": "Wells, Minnesota"},
    "description": "Browse a consignment and vintage shop in downtown Wells: clothing, housewares, glassware, toys, shoes, hats and framed art in the store, almost everything posted online, 25-30 packages shipped per week."}) + "\n" + \
    ldjson(breadcrumb([("Home", "/"), ("Shop", "/shop-online-wells-mn")]))
page("shop-online-wells-mn.html", "Shop Consignment & Vintage — Once Loved Consignment, Wells MN",
     "Browse Once Loved Consignment online or in person: clothing, housewares, glassware, toys, shoes and vintage goods in downtown Wells, Minnesota. Open Mon-Sat 12:30-2:30 PM; online 24/7.",
     shop_body, shop_ld, "/shop-online-wells-mn", nav_current="shop-online-wells-mn")

# ---------- 3. consign detail ----------
sell_body = f"""
<section class="hero slim">
  <div class="wrap">
    <p class="kick">Wells, Minnesota</p>
    <h1>Consign with <span class="accent">us</span></h1>
    <p class="sub">Bring in what your family has outgrown, finished with, or never use —
    the shop sells it for you, and you split the profit when it goes.</p>
  </div>
</section>

<section class="band">
  <div class="wrap twocol">
    <div>
      <h2>How it works</h2>
      <ol class="steps">
        <li><b>Bring items in.</b> Clothing, housewares, toys, glassware — if it's in good
        shape, bring it by the shop on Broadway. Over 30 people already consign here, and
        plenty of them come back with more.</li>
        <li><b>We price it together.</b> The owner sets the price with input from the seller.
        A computer program helps — snap a photo of the item and it suggests a value — but
        the seller has the final word on what their piece is worth.</li>
        <li><b>It gets posted and sold.</b> Almost every item goes online, where buyers
        across the region find it. The shop ships 25 to 30 packages a week.</li>
        <li><b>You get paid when it sells.</b> The standard split is 50/50 on the sale price.
        If an item has to be shipped to a buyer, the split becomes 60/40 to cover the
        shipping cost.</li>
      </ol>
      <p><a class="btn solid" href="/contact">Start a consignment</a></p>
    </div>
    <aside class="sidebox">
      <h3>Why consign here</h3>
      <ul class="plainlist">
        <li><b>50/50 split</b> on every sale — 60/40 when shipping is involved</li>
        <li><b>Online reach:</b> your items get posted where buyers all over are looking</li>
        <li><b>Local foot traffic:</b> downtown Wells, next door to the Post Office</li>
        <li><b>Help with pricing:</b> photo-based valuation plus the seller's own judgment</li>
      </ul>
      <p class="smallprint">Questions first? Call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a>
      or write to <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
    </aside>
  </div>
</section>
"""
sell_ld = ldjson({"@context": "https://schema.org", "@type": "Service",
    "serviceType": "Consignment selling",
    "provider": {"@type": "LocalBusiness", "name": BIZ_FULL, "telephone": PHONE_TEL},
    "areaServed": {"@type": "City", "name": "Wells, Minnesota"},
    "description": "Consign items at Once Loved Consignment Store in downtown Wells, Minnesota: the shop prices items with the seller's input, posts almost everything online, and splits each sale 50/50 (60/40 when shipping is involved)."}) + "\n" + \
    ldjson(breadcrumb([("Home", "/"), ("Consign With Us", "/sell-consignment-wells-mn")]))
page("sell-consignment-wells-mn.html", "Consign With Us — Once Loved Consignment, Wells MN",
     "Sell on consignment in Wells, Minnesota: bring items to 14 S Broadway, the shop prices them with your input and posts them online, and you split each sale 50/50.",
     sell_body, sell_ld, "/sell-consignment-wells-mn", nav_current="sell-consignment-wells-mn")

# ---------- 4. about ----------
about_body = f"""
<section class="hero slim">
  <div class="wrap">
    <p class="kick">Our story</p>
    <h1>Back home, <span class="accent">full circle</span></h1>
    <p class="sub">A long-held dream, a bought building, and a ribbon cut with the Chamber —
    the Once Loved story in Wells, Minnesota.</p>
  </div>
</section>

<section class="band">
  <div class="wrap twocol">
    <div>
      <h2>A dream a long time coming</h2>
      <p>Owner Amanda Petersen had wanted to run a consignment, vintage or antiques store
      for years — even while working as a dental assistant, a flight attendant, and a
      blackjack dealer at a casino. Then she came full circle: born in the hospital in
      Wells, she moved back and made the store real.</p>
      <h2>The building on Broadway</h2>
      <p>On November 1, 2026, Amanda and her sister Megan Petersen purchased the building
      at 14 South Broadway in downtown Wells — the space that used to hold a hair salon and
      the Humble Heart shop before Humble Heart moved to a larger building in town. The two
      sisters co-own the building and share it: Amanda runs the consignment store, and Megan
      keeps her eXp Realty real-estate office inside too.</p>
      <h2>The official opening</h2>
      <p>The store had been open for a while when the neighborhood finally got its official
      celebration: a grand opening and ribbon cutting on Friday, December 18, 2026, at noon,
      in conjunction with the Wells Chamber of Commerce. By then more than 30 people had
      already brought items in to sell on consignment — and plenty had more waiting at home.</p>
    </div>
    <aside class="sidebox">
      <h3>Once Loved, at a glance</h3>
      <ul class="plainlist">
        <li><b>Owner:</b> Amanda Petersen (Amanda Sorensen)</li>
        <li><b>Co-owner of the building:</b> Megan Petersen, her sister — whose eXp Realty
        office also works out of the shop</li>
        <li><b>Building:</b> 14 South Broadway, downtown Wells — formerly a hair salon and
        the Humble Heart shop</li>
        <li><b>Opened:</b> November 2026; grand-opening ribbon cutting December 18, 2026
        with the Wells Chamber of Commerce</li>
      </ul>
    </aside>
  </div>
</section>
"""
about_ld = ldjson(breadcrumb([("Home", "/"), ("Our Story", "/about")]))
page("about.html", "Our Story — Once Loved Consignment, Wells MN",
     "The story of Once Loved Consignment Store: owner Amanda Petersen's long-held dream, the Broadway building she and her sister Megan bought in November 2026, and the December ribbon cutting with the Wells Chamber of Commerce.",
     about_body, about_ld, "/about", nav_current="about")

# ---------- 5. contact ----------
contact_body = f"""
<section class="hero slim">
  <div class="wrap">
    <p class="kick">Visit · Write · Call</p>
    <h1>Come see it for <span class="accent">yourself</span></h1>
    <p class="sub">Downtown Wells, next door to the Post Office. The door is open six days
    a week — and the online shop never closes.</p>
  </div>
</section>

<section class="band">
  <div class="wrap twocol">
    <div>
      <h2>The shop</h2>
      <p class="bigaddr">{ADDR1}<br>{ADDR2}</p>
      <ul class="plainlist">
        <li><b>Storefront hours:</b> Monday–Saturday, 12:30–2:30 PM</li>
        <li><b>Online shopping:</b> 24 hours a day, 7 days a week</li>
        <li><b>Phone:</b> <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></li>
        <li><b>Email:</b> <a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li><b>Neighbor:</b> the Wells Post Office is right next door</li>
      </ul>
      <div class="mapwrap">
        <iframe title="Map to Once Loved Consignment Store, 14 S Broadway, Wells MN" src="https://google.com/maps?q={MAPQ}&amp;output=embed" width="100%" height="320" style="border:0" allowfullscreen></iframe>
      </div>
    </div>
    <div>
      <h2>Write to us</h2>
      <form class="cform" method="post" action="/contact">
        <div class="frow">
          <div class="field">
            <label for="name">Your name</label>
            <input id="name" name="name" required autocomplete="name">
          </div>
          <div class="field">
            <label for="phone">Phone (optional)</label>
            <input id="phone" name="phone" type="tel" autocomplete="tel">
          </div>
        </div>
        <div class="field">
          <label for="email">Email</label>
          <input id="email" name="email" type="email" required autocomplete="email">
        </div>
        <div class="field">
          <label for="purpose">What's this about?</label>
          <select id="purpose" name="purpose">
            <option>I want to consign items</option>
            <option>I have a question about an item</option>
            <option>Shipping or online order</option>
            <option>Just saying hi</option>
          </select>
        </div>
        <div class="field">
          <label for="message">Message</label>
          <textarea id="message" name="message" required></textarea>
        </div>
        <div class="ctarow">
          <button class="btn solid" type="submit">Send it</button>
        </div>
        <p class="formnote">This form reaches the shop directly. Prefer the phone?
        Call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a>.</p>
      </form>
    </div>
  </div>
</section>
"""
contact_ld = ldjson(localbiz) + "\n" + ldjson(breadcrumb([("Home", "/"), ("Visit", "/contact")]))
page("contact.html", "Visit or Write — Once Loved Consignment, Wells MN",
     "Visit Once Loved Consignment Store at 14 S Broadway in downtown Wells, Minnesota. Open Monday-Saturday 12:30-2:30 PM, online shopping 24/7. Call, email, or use the contact form.",
     contact_body, contact_ld, "/contact", nav_current="contact")

# ---------- 6. privacy ----------
privacy_body = """
<section class="band">
  <div class="wrap privacy">
    <h1>Privacy policy</h1>
    <p class="updated">Updated December 27, 2026</p>
    <p>This page explains what Once Loved Consignment Store collects when you use this
    website, and why.</p>
    <h2>What we collect</h2>
    <p>When you submit the contact form on this site, we receive the name, email address,
    optional phone number, topic, and message you provide. That is the only personal
    information this site collects. We do not run advertising trackers, and we do not sell
    or share your information with anyone.</p>
    <h2>Why we collect it</h2>
    <p>Your contact details are used only to answer your message — a consignment question,
    an item inquiry, or an online-order note. We keep what we need to reply and no longer
    than that.</p>
    <h2>Cookies</h2>
    <p>This site does not set advertising cookies. The embedded map is served by Google
    Maps; Google may set its own cookies when the map loads, per Google's privacy policy.</p>
    <h2>Contact</h2>
    <p>Questions about this policy? Call """ + PHONE_DISPLAY + """ or write to """ + EMAIL + """.</p>
  </div>
</section>
"""
privacy_ld = ldjson(breadcrumb([("Home", "/"), ("Privacy", "/privacy")]))
page("privacy.html", "Privacy Policy — Once Loved Consignment, Wells MN",
     "Privacy policy for Once Loved Consignment Store: what the contact form collects, why, and how to reach the shop with questions.",
     privacy_body, privacy_ld, "/privacy", nav_current="privacy")

# ---------- utility pages (404 / thanks) ----------
UTIL_ROBOTS = '<meta name="robots" content="noindex, nofollow">'
page("404.html", "Page Not Found — Once Loved Consignment, Wells MN",
     "That page is not here. Back to Once Loved Consignment Store in downtown Wells, Minnesota.",
     """<section class="band"><div class="wrap util">
  <h1>That page isn't here.</h1>
  <p>Once Loved Consignment — a consignment and vintage shop at 14 South Broadway in
  downtown Wells, Minnesota. The shelves are real; this link isn't.</p>
  <p><a class="btn solid" href="/">Back to the front page</a></p>
</div></section>""", "", "/404")
page("thanks.html", "Thank You — Once Loved Consignment, Wells MN",
     "Your message reached Once Loved Consignment Store in Wells, Minnesota. We'll get back to you soon.",
     """<section class="band"><div class="wrap util">
  <h1>Message sent. Thank you!</h1>
  <p>Your note is on its way to the shop at 14 South Broadway in downtown Wells.
  Amanda reads these herself — expect a reply soon. If it's urgent, call
  """ + PHONE_DISPLAY + """ during store hours (Mon–Sat 12:30–2:30 PM).</p>
  <p><a class="btn solid" href="/">Back to the front page</a></p>
</div></section>""", "", "/thanks")

# ---------- style.css ----------
CSS = """
:root {
  --paper: #f8f3e7;
  --paper2: #f1e9d6;
  --ink: #2c231d;
  --ink2: #6b5d4f;
  --plum: #6e2f3a;
  --plum-deep: #571f2b;
  --gold: #b3873c;
  --gold-soft: #d9b877;
}
* { box-sizing: border-box; }
html { scroll-behavior: smooth; }
body {
  margin: 0; background: var(--paper); color: var(--ink);
  font: 16.5px/1.62 system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;
}
.wrap { max-width: 1080px; margin: 0 auto; padding: 0 22px; }
a { color: var(--plum); }
h1, h2, h3 { font-family: Georgia, "Times New Roman", serif; line-height: 1.15; margin: 0 0 12px; }
h1 { font-size: clamp(34px, 5.4vw, 54px); }
h2 { font-size: clamp(23px, 3vw, 30px); margin-top: 26px; }
h3 { font-size: 19px; }
.skip {
  position: absolute; left: -9999px; top: 0; background: var(--plum); color: #fff;
  padding: 10px 16px; z-index: 99;
}
.skip:focus { left: 8px; }

/* header */
.site { background: var(--plum-deep); color: #f4ead9; border-bottom: 4px solid var(--gold); }
.bar { display: flex; flex-wrap: wrap; align-items: center; gap: 14px 26px; padding-top: 14px; padding-bottom: 14px; }
.brand { text-decoration: none; color: inherit; display: grid; }
.brand .mark { font-family: Georgia, serif; font-size: 26px; font-weight: 700; letter-spacing: .5px; }
.brand .mark em { color: var(--gold-soft); font-style: normal; }
.brand small { font-size: 12.5px; color: #d8c6ab; letter-spacing: .8px; text-transform: uppercase; }
nav.main { margin-left: auto; display: flex; flex-wrap: wrap; gap: 4px 18px; }
nav.main a {
  color: #f4ead9; text-decoration: none; font-size: 15px; padding: 6px 2px;
  border-bottom: 2px solid transparent;
}
nav.main a:hover, nav.main a[aria-current="page"] { color: var(--gold-soft); border-bottom-color: var(--gold); }

/* hero */
.hero { padding: 58px 0 44px; background:
  radial-gradient(1200px 420px at 85% -10%, rgba(179,135,60,.16), transparent 60%), var(--paper); }
.hero.slim { padding: 44px 0 34px; }
.kick { text-transform: uppercase; letter-spacing: 2.4px; font-size: 12.5px; color: var(--gold); font-weight: 700; margin: 0 0 10px; }
.hero h1 .accent { color: var(--plum); }
.tag { font-family: Georgia, serif; font-size: 21px; color: var(--ink2); margin: 6px 0 14px; font-style: italic; }
.sub { max-width: 640px; margin: 0 0 22px; }
.cta { display: flex; flex-wrap: wrap; gap: 12px; margin-bottom: 20px; }
.btn {
  display: inline-block; text-decoration: none; border-radius: 999px; padding: 11px 22px;
  font-weight: 700; font-size: 15px; border: 2px solid var(--plum);
}
.btn.solid { background: var(--plum); color: #fff7ea; }
.btn.solid:hover { background: var(--plum-deep); }
.btn.ghost { color: var(--plum); background: transparent; }
.btn.ghost:hover { background: rgba(110,47,58,.08); }
button.btn { cursor: pointer; font: inherit; }

/* consignment tag chips */
.tags { display: flex; flex-wrap: wrap; gap: 10px; }
.tagchip {
  border: 2px dashed var(--gold); color: var(--ink2); background: rgba(255,252,244,.6);
  border-radius: 6px; padding: 5px 12px; font-size: 13.5px; position: relative;
}
.tagchip::before { content: "❋ "; color: var(--gold); }

/* bands + cards */
.band { padding: 34px 0 44px; }
.cards3 { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 18px; }
.card {
  background: #fffdf6; border: 1px solid rgba(110,47,58,.18); border-top: 4px solid var(--gold);
  border-radius: 12px; padding: 20px 20px 16px; box-shadow: 0 2px 10px rgba(44,35,29,.06);
}
.card { display: flex; flex-direction: column; }
.card h2 { margin-top: 0; font-size: 21px; }
.card p { margin: 0 0 10px; font-size: 15px; }
.card p:last-child { margin-top: auto; }
.twocol { display: grid; grid-template-columns: 1.5fr 1fr; gap: 30px; align-items: start; }
.sidebox {
  background: var(--paper2); border: 1px solid rgba(179,135,60,.4); border-radius: 12px;
  padding: 20px; position: sticky; top: 16px;
}
.sidebox h3 { margin-top: 0; }
.plainlist { list-style: none; margin: 0; padding: 0; display: grid; gap: 10px; font-size: 15px; }
.smallprint { font-size: 13.5px; color: var(--ink2); margin: 14px 0 0; }
.steps { margin: 0; padding-left: 22px; display: grid; gap: 12px; }
.steps li::marker { color: var(--gold); font-weight: 700; }
.bigaddr { font-family: Georgia, serif; font-size: 22px; line-height: 1.3; margin: 6px 0 12px; }

/* visit */
.visit { background: var(--paper2); border-top: 1px solid rgba(179,135,60,.35); border-bottom: 1px solid rgba(179,135,60,.35); padding: 40px 0; }
.visitgrid { display: grid; grid-template-columns: 1.2fr 1fr; gap: 30px; align-items: start; }
.storybox { background: #fffdf6; border: 1px solid rgba(110,47,58,.2); border-left: 5px solid var(--plum); border-radius: 10px; padding: 20px; }
.storybox h3 { margin-top: 0; color: var(--plum); }

/* contact */
.mapwrap { margin-top: 18px; border-radius: 12px; overflow: hidden; border: 1px solid rgba(110,47,58,.25); }
.cform { display: grid; gap: 14px; }
.frow { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; }
.field { display: grid; gap: 6px; }
.field label { font-size: 13px; text-transform: uppercase; letter-spacing: 1px; color: var(--ink2); font-weight: 700; }
.field input, .field select, .field textarea {
  font: inherit; padding: 10px 12px; border: 2px solid rgba(44,35,29,.25);
  border-radius: 10px; background: #fffdf6; color: var(--ink);
}
.field textarea { min-height: 120px; resize: vertical; }
.field input:focus, .field select:focus, .field textarea:focus { outline: 3px solid rgba(179,135,60,.5); border-color: var(--gold); }
.ctarow { display: flex; flex-wrap: wrap; gap: 12px; }
.formnote { font-size: 13.5px; color: var(--ink2); margin: 4px 0 0; }

/* footer */
.foot { background: var(--plum-deep); color: #efe3cd; margin-top: 10px; }
.foot .cols { padding-top: 36px; padding-bottom: 26px; grid-template-columns: 1.3fr 1fr 1fr 1fr; display: grid; gap: 22px; }
.foot .brand { color: #fff; font-family: Georgia, serif; font-size: 20px; font-weight: 700; }
.foot .brand small { display: block; font-family: system-ui, sans-serif; font-size: 13px; color: #cdb894; margin-top: 8px; font-weight: 400; }
.foot b { display: block; text-transform: uppercase; letter-spacing: 1.2px; font-size: 12px; color: var(--gold-soft); margin-bottom: 10px; }
.foot ul { list-style: none; margin: 0; padding: 0; display: grid; gap: 7px; font-size: 14.5px; }
.foot a { color: #efe3cd; text-decoration: none; border-bottom: 1px solid rgba(239,227,205,.3); }
.foot a:hover { color: var(--gold-soft); border-bottom-color: var(--gold-soft); }
.footline { border-top: 1px solid rgba(239,227,205,.2); padding: 14px 22px; text-align: center; font-size: 13px; color: #cdb894; }

/* utility pages */
.util { max-width: 640px; margin: 60px auto; padding: 0 22px; text-align: center; }
.util h1 { font-family: Georgia, serif; }
.privacy { max-width: 720px; margin: 40px auto; padding: 0 22px; }
.privacy .updated { color: var(--ink2); font-size: 13.5px; }
.privacy h1 { font-family: Georgia, serif; }
.privacy h2 { font-family: Georgia, serif; font-size: 20px; margin-top: 26px; }

@media (max-width: 860px) {
  .cols, .foot .cols, .cards3, .twocol, .visitgrid, .frow { grid-template-columns: 1fr; }
  nav.main { margin-left: 0; }
  .hero { padding: 38px 0 32px; }
  .sidebox { position: static; }
}
"""
(PUB / "style.css").write_text(CSS, encoding="utf-8")
print("wrote style.css", len(CSS))

# ---------- sitemap / robots / favicon ----------
CORE = ["/", "/shop-online-wells-mn", "/sell-consignment-wells-mn", "/about", "/contact", "/privacy"]
sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for p in CORE:
    sm.append(f"  <url><loc>{ORIGIN}{p}</loc></url>")
sm.append("</urlset>")
(PUB / "sitemap.xml").write_text("\n".join(sm) + "\n", encoding="utf-8")
print("wrote sitemap.xml")

(PUB / "robots.txt").write_text(
    "User-agent: *\nAllow: /\n\nSitemap: " + ORIGIN + "/sitemap.xml\n", encoding="utf-8")
print("wrote robots.txt")

FAV = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#6e2f3a"/><rect x="5" y="5" width="54" height="54" rx="11" fill="none" stroke="#d9b877" stroke-width="2.5" stroke-dasharray="6 5"/><text x="32" y="43" font-family="Georgia, serif" font-size="28" font-weight="bold" text-anchor="middle" fill="#d9b877">OL</text></svg>'''
(PUB / "favicon.svg").write_text(FAV, encoding="utf-8")
print("wrote favicon.svg")

print("done")
