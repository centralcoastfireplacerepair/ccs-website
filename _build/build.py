"""Builds the static pages for centralcoastservice.com.
Run: python3 _build/build.py  (from the repo root)
Edit page text in this file, then rebuild."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOOKING = json.load(open(os.path.join(ROOT, "booking.json")))
MONTH = BOOKING["month"]
FORM = "https://forms.gle/fWzegA4J2wmsyxtL8"
PHONE = "831-515-2450"
SMS = "sms:+18315152450"
TEL = "tel:+18315152450"
EMAIL = "nic@centralcoastservice.com"
GOOGLE_REVIEWS = "https://share.google/yvYbUMk4Q5BbKqvkm"
YELP = "https://www.yelp.com/biz/central-coast-fireplace-repair-santa-cruz-4"
SITE = "https://centralcoastservice.com"

CHECK = '<svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="#F9F8F5" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>'
CROSS = '<svg width="16" height="16" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18" fill="none" stroke="#F9F8F5" stroke-width="3" stroke-linecap="round"/></svg>'


def head(title, desc, path, noindex=False):
    robots = '<meta name="robots" content="noindex, nofollow">' if noindex else ""
    canonical = "" if noindex else f'<link rel="canonical" href="{SITE}/{path}">'
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{robots}{canonical}
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{SITE}/images/share.jpg">
<meta property="og:type" content="website">
<link rel="icon" href="images/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="images/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Jost:ital,wght@0,300;0,400;0,500;1,300&display=swap">
<link rel="stylesheet" href="styles.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
"""


def header(home=False):
    p = "" if home else "index.html"
    return f"""<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="index.html" aria-label="Central Coast Fireplace Repair home"><img src="images/logo-name.svg" alt="Central Coast Fireplace Repair" width="1689" height="136"></a>
    <div class="header-actions">
      <a class="btn btn-primary header-cta-mobile" href="request-service.html">Request Service</a>
      <button class="menu-toggle" aria-expanded="false" aria-controls="site-nav">Menu</button>
    </div>
    <nav class="nav" id="site-nav" aria-label="Main">
      <a href="{p}#services">Services</a>
      <a href="what-we-service.html">What We Service</a>
      <a href="about.html">About</a>
      <a href="{p}#service-area">Service Area</a>
      <a href="{p}#faq">FAQ</a>
      <a class="btn btn-primary" href="request-service.html">Request Service</a>
    </nav>
  </div>
</header>
<main id="main">
"""


FOOTER = f"""</main>
<footer class="site-footer">
  <div class="wrap">
    <div class="footer-grid">
      <div>
        <img src="images/logo-name-dark.svg" alt="Central Coast Fireplace Repair" width="1689" height="136">
        <p>Gas fireplace service, maintenance and repair from Santa Cruz to Carmel since 2015.</p>
        <p>Licensed contractor &middot; Lic #1068548 &middot; Bonded and insured</p>
      </div>
      <div>
        <h3>Contact</h3>
        <ul>
          <li>Text or call: <a href="{SMS}">{PHONE}</a> (texting is fastest)</li>
          <li>Email: <a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li>Mail: PO Box 1782, Watsonville, CA 95077</li>
        </ul>
      </div>
      <div>
        <h3>Service areas</h3>
        <ul>
          <li><a href="gas-fireplace-repair-aptos.html">Aptos</a></li>
          <li><a href="gas-fireplace-repair-la-selva-beach.html">La Selva Beach</a></li>
          <li><a href="gas-fireplace-repair-capitola.html">Capitola</a></li>
          <li><a href="gas-fireplace-repair-watsonville.html">Watsonville</a></li>
          <li><a href="gas-fireplace-repair-pebble-beach.html">Pebble Beach</a></li>
          <li><a href="gas-fireplace-repair-pacific-grove.html">Pacific Grove</a></li>
        </ul>
      </div>
      <div>
        <h3>Explore</h3>
        <ul>
          <li><a href="index.html#services">Services</a></li>
          <li><a href="what-we-service.html">What We Service</a></li>
          <li><a href="about.html">About</a></li>
          <li><a href="index.html#service-area">Service Area</a></li>
          <li><a href="index.html#faq">FAQ</a></li>
          <li><a href="request-service.html">Request Service</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <span>&copy; 2027 Central Coast Fireplace Repair</span>
      <span><a href="{GOOGLE_REVIEWS}">Google reviews</a> &middot; <a href="{YELP}">Yelp reviews</a> &middot; <a href="privacy.html">Privacy Policy</a> &middot; <a href="sms-terms.html">SMS Terms</a></span>
    </div>
  </div>
</footer>
<script src="main.js"></script>
</body>
</html>
"""


def booking_panel():
    return f"""<div class="booking-panel">
  <p class="booking-line">We're currently booking in <span data-booking-month>{MONTH}</span>.</p>
  <p>We're looking forward to working with you. Send us a text or fill out our booking form, and we'll reply with available times in your area.</p>
</div>"""


AREAS = ["Santa Cruz", "Scotts Valley", "Capitola", "Soquel", "Aptos", "La Selva Beach", "Watsonville", "Aromas", "Prunedale", "Salinas", "Marina", "Seaside", "Monterey", "Pacific Grove", "Pebble Beach", "Carmel-by-the-Sea"]
BRANDS = ["Archgard", "Avalon", "Empire", "Fireplace Xtrordinair", "Heat &amp; Glo", "Heatilator", "J&oslash;tul", "Kingsman", "Kozy Heat", "Lennox", "Lopi", "Majestic", "Marquis", "Mendota", "Monessen", "Montigo", "Napoleon", "Quadra-Fire", "Regency", "Superior", "Town &amp; Country", "Travis Industries", "Valor", "Vermont Castings"]

FAQS = [
    ("What kinds of fireplaces do you service?", "Gas fireplaces, inserts and stoves sealed behind glass. We do not service wood-burning, pellet or outdoor appliances, or log sets (open fireplaces with a mesh screen or bifold glass doors). <a href=\"what-we-service.html\">See examples</a>."),
    ("Do you install fireplaces?", "No. We focus entirely on service, maintenance and repair."),
    ("How often should a gas fireplace be serviced?", "Once a year. Annual service keeps your fireplace running safely and at its best, and lets us spot anything that needs attention so you can keep enjoying it."),
    ("How far out are you scheduling?", f"We're currently booking appointments in <span data-booking-month>{MONTH}</span>. Text or email us and we'll reply with available times."),
    ("Do you work on my brand?", "Most likely. We service most major gas fireplace brands. If yours isn't listed above, text us a photo and we'll let you know."),
    ("Can you check my gas line for leaks?", "Yes, on request during your service. We test from the shutoff valve to the fireplace, and the valve must be within 3 feet of the fireplace."),
    ("How do I pay?", "Payment is collected at the end of your appointment by cash, check or credit card."),
    ("What's the best way to reach you?", f"A text to <a href=\"{SMS}\">{PHONE}</a> gets the fastest reply. You can also email <a href=\"mailto:{EMAIL}\">{EMAIL}</a> or fill out our <a href=\"{FORM}\">booking form</a>."),
]

REVIEWS = [
    ("They contacted us right away with an appointment and kept us appraised of arrival time. Nick was prompt, clean and well prepared. The work was perfect and completed on the first visit.", "Dave M."),
    ("It was a pleasure to work with a business who provides excellent service from initial contact of making the appointment, follow up, and solving a problem that has caused much frustration for months.", "Claudia D."),
    ("Nic Littlejohn just completed our repairs. He is knowledgable, efficient, fast and clean.", "Dana H."),
]


def faq_schema():
    import re
    items = [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub("<[^>]+>", "", a)}} for q, a in FAQS]
    return json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": items})


BUSINESS_SCHEMA = json.dumps({
    "@context": "https://schema.org",
    "@type": "HVACBusiness",
    "name": "Central Coast Fireplace Repair",
    "url": SITE,
    "telephone": "+1-831-515-2450",
    "email": EMAIL,
    "image": SITE + "/images/share.jpg",
    "foundingDate": "2015",
    "founder": {"@type": "Person", "name": "Nic Littlejohn"},
    "areaServed": [{"@type": "City", "name": a + ", CA"} for a in AREAS],
    "aggregateRating": {"@type": "AggregateRating", "ratingValue": "5.0", "reviewCount": "11"},
    "description": "Gas fireplace service, maintenance and repair from Santa Cruz to Carmel.",
})


def home():
    areas = "".join(f'<li><a href="{town_href(a)}">{a}</a></li>' if town_href(a) else f"<li>{a}</li>" for a in AREAS)
    faqs = "".join(f'<details><summary>{q}</summary><div class="answer"><p>{a}</p></div></details>' for q, a in FAQS)
    reviews = "".join(f'<blockquote class="review"><p>&ldquo;{t}&rdquo;</p><footer>{n}, Google review</footer></blockquote>' for t, n in REVIEWS)
    return head("Gas Fireplace Service &amp; Repair | Aptos to Pebble Beach",
                "Licensed gas fireplace service and repair in Aptos, La Selva Beach, Capitola, Watsonville, Pebble Beach, Pacific Grove and along the coast to Carmel.",
                "") + header(home=True) + f"""
<section class="hero">
  <div class="wrap hero-grid">
    <div>
      <div class="eyebrow">CENTRAL COAST FIREPLACE REPAIR</div>
      <h1>Your gas fireplace, in expert hands.</h1>
      <p class="lead">Annual service, maintenance and repair for gas fireplaces, inserts and stoves, performed personally by a licensed specialist who has worked in the fireplace industry for over 25 years.</p>
      <div class="btn-row">
        <a class="btn btn-primary" href="request-service.html">Request Service</a>
        <a class="btn btn-secondary" href="what-we-service.html">What We Service</a>
      </div>
      <p class="trust-line">Serving homeowners from Santa Cruz to Carmel since 2015.</p>
    </div>
    <div class="hero-img"><img src="images/hero-gas-insert.jpg" alt="A gas fireplace insert with a black surround set in a marble tile wall" width="1600" height="1067" fetchpriority="high"></div>
  </div>
</section>

<div class="trust-bar">
  <ul>
    <li>Licensed contractor</li>
    <li>Bonded and insured</li>
    <li>Independent since 2015</li>
    <li><span><span class="stars" aria-hidden="true">&#9733;&#9733;&#9733;&#9733;&#9733;</span> 5.0 from 11 Google reviews</span></li>
  </ul>
</div>

<section class="section" id="services">
  <div class="wrap">
    <div class="section-head">
      <div class="eyebrow">SERVICES</div>
      <h2>Service and repair, both done right</h2>
      <p class="lead">Whether your fireplace needs its yearly service or isn't lighting at all, we take care of both.</p>
    </div>
    <div class="two-col">
      <div class="card">
        <h3>Annual service and maintenance</h3>
        <p>A thorough yearly check-up that keeps your fireplace running safely, cleanly and quietly. Each service includes:</p>
        <ul>
          <li>A full check of how your fireplace, insert or stove is operating</li>
          <li>Cleaning the glass and logs</li>
          <li>Vacuuming the convection chamber</li>
          <li>Checking the fan, including whether it is running at a normal noise level</li>
          <li>Inspecting the glass gaskets</li>
          <li>A gas leak test on request, from the shutoff valve to the fireplace (the valve must be within 3 feet of the fireplace)</li>
        </ul>
        <p class="note">The technician may adjust the service to suit your fireplace.</p>
      </div>
      <div class="card">
        <h3>Repairs and parts replacement</h3>
        <p>When something isn't working, we find the cause and fix it. Common repairs include:</p>
        <ul>
          <li>Valves</li>
          <li>Pilot assemblies</li>
          <li>Thermocouples</li>
          <li>Glass gaskets</li>
          <li>Remotes</li>
          <li>Fans and blowers</li>
        </ul>
        <p class="note">Many repair clients become annual service clients, and the other way around. If we've worked on your fireplace before, we're happy to see it again for either.</p>
      </div>
    </div>

    <div class="service-split">
      <div class="yes-no yes">
        <h3><span class="badge yes">{CHECK}</span>We service</h3>
        <p>Gas fireplaces, gas inserts and gas stoves sealed behind glass.</p>
      </div>
      <div class="yes-no no">
        <h3><span class="badge no">{CROSS}</span>We do not service</h3>
        <p>Wood-burning or pellet appliances, outdoor fireplaces and fire features, or log sets (open fireplaces with a mesh screen or bifold glass doors). We also do not install fireplaces.</p>
      </div>
    </div>
    <p class="see-examples"><a href="what-we-service.html">See examples of what we do and don't service &rarr;</a></p>
  </div>
</section>

<section class="section alt">
  <div class="wrap">
    <div class="section-head">
      <div class="eyebrow">BRANDS</div>
      <h2>Brands we work on</h2>
      <p class="lead">We service most major gas fireplace brands, including:</p>
    </div>
    <p class="brands">{" &middot; ".join(BRANDS)}</p>
    <p>Don't see your brand? <a href="{SMS}">Send us a text</a> with a photo of your fireplace and we'll let you know.</p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head">
      <div class="eyebrow">WHY US</div>
      <h2>Why homeowners choose us</h2>
    </div>
    <div class="why-grid">
      <div class="why-item"><h3>One specialist, every visit.</h3><p>Nic Littlejohn personally performs every appointment. No subcontractors, no rotating crews.</p></div>
      <div class="why-item"><h3>A career spent on fireplaces.</h3><p>Nic has worked in the fireplace industry for over 25 years, starting when he was 18, and service has been his focus for most of that time.</p></div>
      <div class="why-item"><h3>Licensed, bonded and insured.</h3><p>Nic Littlejohn is a licensed contractor (Lic #1068548), bonded and insured.</p></div>
      <div class="why-item"><h3>Clear communication.</h3><p>You'll know what to expect before we arrive, and you'll get a written invoice with any recommendations afterward.</p></div>
    </div>
  </div>
</section>

<section class="section alt">
  <div class="wrap">
    <div class="section-head">
      <div class="eyebrow">REVIEWS</div>
      <h2>What clients say</h2>
    </div>
    <div class="rating-line">
      <span class="rating-big"><span class="stars" aria-hidden="true">&#9733;&#9733;&#9733;&#9733;&#9733;</span> 5.0 from 11 Google reviews</span>
      <a href="{GOOGLE_REVIEWS}">Read all reviews on Google</a>
      <a href="{YELP}">See more reviews on Yelp</a>
    </div>
    <div class="reviews">{reviews}</div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head">
      <div class="eyebrow">BOOKING</div>
      <h2>What to expect</h2>
    </div>
    <ol class="steps">
      <li><div><strong>Reach out.</strong><span>Text, email or fill out our booking form with your name, address and a little about your fireplace.</span></div></li>
      <li><div><strong>Get an appointment time.</strong><span>We'll reply with an available date and arrival window in your area.</span></div></li>
      <li><div><strong>Confirm and sign.</strong><span>You'll receive a confirmation email and a short service agreement to sign online.</span></div></li>
      <li><div><strong>Your visit.</strong><span>Nic arrives within your arrival window, completes the service or repair, and walks you through what he found.</span></div></li>
      <li><div><strong>Your invoice.</strong><span>A written invoice arrives by email, including any recommended follow-up.</span></div></li>
    </ol>
    {booking_panel()}
  </div>
</section>

<section class="section alt" id="service-area">
  <div class="wrap">
    <div class="section-head">
      <div class="eyebrow">SERVICE AREA</div>
      <h2>From Santa Cruz to Carmel</h2>
      <p class="lead">We serve homeowners along the coast, including:</p>
    </div>
    <ul class="areas">{areas}</ul>
    <p class="note"><strong>We do not service Hollister, Gilroy or the San Lorenzo Valley.</strong></p>
  </div>
</section>

<section class="section" id="faq">
  <div class="wrap">
    <div class="section-head">
      <div class="eyebrow">FAQ</div>
      <h2>Frequently asked questions</h2>
    </div>
    <div class="faq">{faqs}</div>
  </div>
</section>

<section class="section dark cta">
  <div class="wrap">
    <h2>Ready to schedule your fireplace service?</h2>
    <p class="lead">Send us a text, an email or a booking request, and we'll reply with available appointment times.</p>
    <div class="btn-row"><a class="btn btn-primary" href="request-service.html">Request Service</a><a class="btn btn-light" href="{SMS}">Text {PHONE}</a></div>
  </div>
</section>
<script type="application/ld+json">{BUSINESS_SCHEMA}</script>
<script type="application/ld+json">{faq_schema()}</script>
""" + FOOTER


def about():
    return head("About Nic Littlejohn | Central Coast Fireplace Repair",
                "Gas fireplace specialist in the industry since age 18. Founded Central Coast Fireplace Repair in 2015 with his wife, Taci. Licensed, bonded and insured.",
                "about.html") + header() + f"""
<section class="page-head">
  <div class="wrap">
    <div class="eyebrow">ABOUT</div>
    <h1>Meet Nic Littlejohn</h1>
    <p class="subhead">Gas fireplace specialist</p>
  </div>
</section>
<section class="section" style="padding-top:0">
  <div class="wrap about-grid">
    <div class="photo"><img src="images/nic-and-taci.jpg" alt="Nic and Taci Littlejohn" width="1000" height="1333"></div>
    <div>
      <p class="lead" style="color:inherit">Nic Littlejohn has worked in the fireplace industry since he was 18. He started in a fireplace warehouse, where he learned the products from the inside out, and went on to build a well-rounded career across the industry.</p>
      <p>After a couple of years he found his focus in service, and he has been servicing and repairing gas fireplaces ever since. In 2015 he went independent and founded Central Coast Fireplace Repair with his wife, Taci Littlejohn. The two own and run the business together.</p>
      <p>Today Nic personally performs every appointment. When you book with us, the person who arrives is the same specialist who has spent his career learning how these fireplaces work and what keeps them running.</p>
      <h3 style="margin-top:32px">Licensed, bonded and insured</h3>
      <p>Nic Littlejohn is a licensed contractor (Lic #1068548), bonded and insured.</p>
      <h3 style="margin-top:32px">Taci Littlejohn</h3>
      <p>If you've ever texted us, emailed us or booked an appointment, you've already met Taci. She handles the scheduling, keeps Nic's days running smoothly and makes sure you know exactly what to expect before he arrives.</p>
    </div>
  </div>
</section>
<section class="section alt">
  <div class="wrap gus">
    <div class="photo"><img src="images/gus.jpg" alt="Gus, the Chief Happiness Officer, with his balls" width="900" height="1200" loading="lazy"></div>
    <div>
      <div class="eyebrow">THE TEAM</div>
      <h2>Gus, Chief Happiness Officer</h2>
      <p>Every business needs someone in charge of morale. Ours is Gus. He doesn't make house calls, but he supervises the office closely, hoards the Chuck It balls, and makes sure Nic and Taci end every long day in a good mood.</p>
    </div>
  </div>
</section>
<section class="section dark cta">
  <div class="wrap">
    <h2>Ready to schedule your fireplace service?</h2>
    <div class="btn-row"><a class="btn btn-primary" href="request-service.html">Request Service</a></div>
  </div>
</section>
""" + FOOTER


TOWNS = [
    ("aptos", "Aptos", "APTOS",
     "Gas fireplace service and repair in Aptos",
     "Annual service, maintenance and repair for gas fireplaces, inserts and stoves in Aptos, from Rio Del Mar and Seascape to the Aptos hills.",
     ["A gas fireplace in Aptos often gets steady use through the cool, damp months. A yearly service keeps it lighting reliably, burning cleanly and running quietly, and lets us catch worn parts before they leave you without a fire.",
      "If your fireplace won't light, the pilot keeps going out, the fan has gotten loud or the remote has stopped working, we can find the cause and fix it. Every visit is handled personally by Nic Littlejohn, a licensed gas fireplace specialist."],
     ["La Selva Beach", "Capitola", "Watsonville"]),
    ("la-selva-beach", "La Selva Beach", "LA SELVA BEACH",
     "Gas fireplace service and repair in La Selva Beach",
     "Gas fireplace service, maintenance and repair for La Selva Beach homes, including second homes and homes that sit empty for part of the year.",
     ["Many La Selva Beach homeowners use their gas fireplace in bursts, on weekends or during a few weeks away from home. A fireplace that sits unused can be the one that won't light when you finally arrive, so a yearly service is the easiest way to know it's ready when you are.",
      "We handle annual service and repairs for gas fireplaces, inserts and stoves, from cleaning and safety checks to replacing valves, pilot assemblies, thermocouples, gaskets, remotes and fans. Every visit is handled personally by Nic Littlejohn, a licensed gas fireplace specialist."],
     ["Aptos", "Watsonville", "Capitola"]),
    ("capitola", "Capitola", "CAPITOLA",
     "Gas fireplace service and repair in Capitola",
     "Annual service, maintenance and repair for gas fireplaces, inserts and stoves in Capitola, from the Village and Depot Hill to the neighborhoods above 41st Avenue.",
     ["Whether your gas fireplace is the centerpiece of a Capitola home or a cozy insert in an older fireplace opening, it runs best with a yearly check-up. We clean it, check how it's operating and look over the parts that tend to wear, so it keeps lighting reliably season after season.",
      "When something stops working, we repair it, from pilot and ignition problems to noisy fans and remotes that won't respond. Every visit is handled personally by Nic Littlejohn, a licensed gas fireplace specialist."],
     ["Aptos", "La Selva Beach", "Watsonville"]),
    ("watsonville", "Watsonville", "WATSONVILLE",
     "Gas fireplace service and repair in Watsonville",
     "Gas fireplace service, maintenance and repair in Watsonville, our home base, with appointments in town and in the surrounding communities.",
     ["Watsonville is our home base, and we schedule appointments here and in the nearby communities throughout the year. If your gas fireplace, insert or stove is due for its yearly service, or it isn't lighting the way it should, we can help.",
      "Annual service includes a full check of how your fireplace is operating, cleaning the glass and logs, vacuuming the convection chamber, checking the fan and inspecting the glass gaskets. For repairs, we replace valves, pilot assemblies, thermocouples, gaskets, remotes and fans. Every visit is handled personally by Nic Littlejohn, a licensed gas fireplace specialist."],
     ["La Selva Beach", "Aptos", "Capitola"]),
    ("pebble-beach", "Pebble Beach", "PEBBLE BEACH",
     "Gas fireplace service and repair in Pebble Beach",
     "Gas fireplace service, maintenance and repair for Pebble Beach homes, including second homes, handled personally by a licensed specialist.",
     ["Many of the Pebble Beach homes we serve are second homes, where a fireplace may sit unused for weeks and is expected to work perfectly the moment you arrive. A yearly service keeps it ready: we clean it, check how it's operating and look over the parts that tend to wear, so there are no surprises on your first cool evening.",
      "We also repair gas fireplaces, inserts and stoves, from pilot and ignition problems to valves, thermocouples, gaskets, remotes and fans. Every visit is handled personally by Nic Littlejohn, a licensed gas fireplace specialist. If your home is behind a gate, just send us the access details before your appointment."],
     ["Pacific Grove", "Monterey", "Carmel-by-the-Sea"]),
    ("pacific-grove", "Pacific Grove", "PACIFIC GROVE",
     "Gas fireplace service and repair in Pacific Grove",
     "Annual service, maintenance and repair for gas fireplaces, inserts and stoves in Pacific Grove homes, including second homes.",
     ["From historic homes to newer builds, many Pacific Grove homes rely on a gas fireplace or insert on cool coastal evenings. A yearly service keeps it lighting reliably and running cleanly, and it's especially worthwhile for second homes, where a fireplace can sit unused between visits.",
      "When something isn't working, we find the cause and fix it, from pilots that won't stay lit to loud fans and unresponsive remotes. Every visit is handled personally by Nic Littlejohn, a licensed gas fireplace specialist."],
     ["Pebble Beach", "Monterey", "Carmel-by-the-Sea"]),
]
TOWN_SLUG = {name: slug for slug, name, *_ in TOWNS}


def town_href(name):
    return f"gas-fireplace-repair-{TOWN_SLUG[name]}.html" if name in TOWN_SLUG else None


def town_page(slug, name, eyebrow, h1, lead, paras, nearby):
    path = f"gas-fireplace-repair-{slug}.html"
    near = ", ".join(f'<a href="{town_href(n)}">{n}</a>' if town_href(n) else n for n in nearby)
    others = "".join(f'<li><a href="{town_href(n)}">{n}</a></li>' for _, n, *_ in TOWNS if n != name)
    rev_t, rev_n = REVIEWS[0]
    faqs = [
        (f"Do you service gas fireplaces in {name}?", f"Yes. We provide annual service and repairs for gas fireplaces, inserts and stoves sealed behind glass in {name}. We do not service wood-burning or pellet appliances, outdoor fireplaces or log sets in open fireplaces."),
        (f"How far out are you booking in {name}?", f"We're currently booking appointments in <span data-booking-month>{MONTH}</span>. Text or email us and we'll reply with available times."),
        ("How often should a gas fireplace be serviced?", "Once a year. Annual service keeps your fireplace running safely and at its best, and lets us spot anything that needs attention."),
        ("How do I pay?", "Payment is collected at the end of your appointment by cash, check or credit card."),
    ]
    import re
    faq_html = "".join(f'<details><summary>{q}</summary><div class="answer"><p>{a}</p></div></details>' for q, a in faqs)
    schema = json.dumps({"@context": "https://schema.org", "@graph": [
        {"@type": "Service", "name": f"Gas fireplace service and repair in {name}, CA",
         "serviceType": "Gas fireplace service, maintenance and repair",
         "areaServed": {"@type": "City", "name": f"{name}, CA"},
         "provider": {"@type": "HVACBusiness", "name": "Central Coast Fireplace Repair", "url": SITE, "telephone": "+1-831-515-2450"},
         "url": f"{SITE}/{path}"},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub("<[^>]+>", "", a)}} for q, a in faqs]},
    ]})
    return head(f"Gas Fireplace Repair &amp; Service in {name}, CA | Central Coast Fireplace Repair",
                f"Gas fireplace service, maintenance and repair in {name}, CA. Annual service and repairs for gas fireplaces, inserts and stoves by a licensed specialist.",
                path) + header() + f"""
<section class="page-head">
  <div class="wrap">
    <div class="eyebrow">{eyebrow}</div>
    <h1>{h1}</h1>
    <p class="lead">{lead}</p>
    <div class="btn-row"><a class="btn btn-primary" href="request-service.html">Request Service</a><a class="btn btn-secondary" href="{SMS}">Text {PHONE}</a></div>
  </div>
</section>
<section class="section" style="padding-top:24px">
  <div class="wrap">
    <div class="town-copy">{"".join(f"<p>{x}</p>" for x in paras)}</div>
    <div class="two-col" style="margin-top:36px">
      <div class="card">
        <h3>Annual service and maintenance</h3>
        <ul>
          <li>A full check of how your fireplace, insert or stove is operating</li>
          <li>Cleaning the glass and logs</li>
          <li>Vacuuming the convection chamber</li>
          <li>Checking the fan, including whether it is running at a normal noise level</li>
          <li>Inspecting the glass gaskets</li>
          <li>A gas leak test on request</li>
        </ul>
      </div>
      <div class="card">
        <h3>Repairs and parts replacement</h3>
        <ul>
          <li>Valves</li>
          <li>Pilot assemblies</li>
          <li>Thermocouples</li>
          <li>Glass gaskets</li>
          <li>Remotes</li>
          <li>Fans and blowers</li>
        </ul>
      </div>
    </div>
    <div class="service-split">
      <div class="yes-no yes">
        <h3><span class="badge yes">{CHECK}</span>We service</h3>
        <p>Gas fireplaces, gas inserts and gas stoves sealed behind glass. <a href="what-we-service.html">See examples</a>.</p>
      </div>
      <div class="yes-no no">
        <h3><span class="badge no">{CROSS}</span>We do not service</h3>
        <p>Wood-burning or pellet appliances, outdoor fireplaces and fire features, or log sets (open fireplaces with a mesh screen or bifold glass doors).</p>
      </div>
    </div>
    <p style="margin-top:28px"><strong>Brands we service</strong> include Heat &amp; Glo, Heatilator, Kozy Heat, Lennox, Lopi, Napoleon, Regency, Travis Industries, Valor and many more. If you're not sure about yours, text us a photo.</p>
    {booking_panel()}
  </div>
</section>
<section class="section alt">
  <div class="wrap">
    <blockquote class="review" style="max-width:760px"><p>&ldquo;{rev_t}&rdquo;</p><footer>{rev_n}, Google review</footer></blockquote>
    <p style="margin-top:18px"><span class="stars" aria-hidden="true">&#9733;&#9733;&#9733;&#9733;&#9733;</span> 5.0 from 11 <a href="{GOOGLE_REVIEWS}">Google reviews</a></p>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <div class="section-head"><h2>Questions from {name} homeowners</h2></div>
    <div class="faq">{faq_html}</div>
    <p style="margin-top:28px">We also serve nearby {near}, and the coast from Santa Cruz to Carmel. <a href="index.html#service-area">See our full service area</a>.</p>
    <ul class="areas" style="margin-top:12px">{others}</ul>
  </div>
</section>
<section class="section dark cta">
  <div class="wrap">
    <h2>Schedule gas fireplace service in {name}</h2>
    <p class="lead">Send us a text, an email or a booking request, and we'll reply with available appointment times.</p>
    <div class="btn-row"><a class="btn btn-primary" href="request-service.html">Request Service</a><a class="btn btn-light" href="{SMS}">Text {PHONE}</a></div>
  </div>
</section>
<script type="application/ld+json">{schema}</script>
""" + FOOTER


def request():
    return head("Request Gas Fireplace Service | Central Coast Fireplace Repair",
                "Text, email or fill out our booking form to schedule gas fireplace service in Aptos, La Selva Beach, Capitola, Watsonville, Pebble Beach and Pacific Grove.",
                "request-service.html") + header() + f"""
<section class="page-head">
  <div class="wrap">
    <div class="eyebrow">REQUEST SERVICE</div>
    <h1>Request service</h1>
    <p class="lead"><strong class="booking-now">We're currently booking in <span data-booking-month>{MONTH}</span>.</strong> We're looking forward to working with you.</p>
  </div>
</section>
<section class="section" style="padding-top:24px">
  <div class="wrap">
    <div class="options">
      <div class="option"><h3>Send a text</h3><p>The fastest way to reach us. Include your name, address and a photo of your fireplace if you can.</p><a class="btn btn-primary" href="{SMS}">Text {PHONE}</a></div>
      <div class="option"><h3>Send an email</h3><p>Write to us anytime at {EMAIL} and we'll get back to you.</p><a class="btn btn-primary" href="mailto:{EMAIL}">Email Us</a></div>
      <div class="option"><h3>Fill out our booking form</h3><p>Tell us about your fireplace and when works best for you.</p><a class="btn btn-primary" href="{FORM}">Open Booking Form</a></div>
    </div>
    <p class="note" style="margin-top:28px">Before you reach out, please note that we service gas fireplaces, inserts and stoves only, from Santa Cruz to Carmel. <a href="what-we-service.html">See what we service</a>.</p>
  </div>
</section>
""" + FOOTER


def what():
    yes = [("gas-fireplace", "Gas fireplaces", "Built into the wall, with the flame sealed behind a single pane of glass."),
           ("gas-insert", "Gas inserts", "Installed inside an existing fireplace opening, sealed behind glass."),
           ("gas-stove-traditional", "Traditional gas stoves", "Freestanding, often cast iron, with a glass door."),
           ("gas-stove-modern", "Modern gas stoves", "Freestanding, with a sealed glass front."),
           ("see-through", "See-through fireplaces", ""),
           ("corner", "Corner fireplaces", "")]
    no = [("log-set-screen-1-arrows", "Log sets with a chain mesh screen", "Gas logs on a grate in an open fireplace, with a curtain-style chain screen."),
          ("log-set-screen-2-arrows", "Log sets in an open brick fireplace", "Also with a chain mesh screen."),
          ("log-set-bifold-doors-arrows", "Log sets with bifold glass doors", "Doors that fold open in front of the fire are not the same as a sealed glass front.")]
    fig = lambda f, t, d, pre: f'<figure><img src="images/service/{pre}{f}.jpg" alt="{t}" width="1100" height="733" loading="lazy"><figcaption><b>{t}</b>{d}</figcaption></figure>'
    return head("What We Service | Gas Fireplaces, Inserts &amp; Stoves",
                "We service gas fireplaces, inserts and stoves with a sealed glass front from Santa Cruz to Carmel. See examples of what we do and don't service.",
                "what-we-service.html") + header() + f"""
<section class="page-head">
  <div class="wrap">
    <div class="eyebrow">WHAT WE SERVICE</div>
    <h1>What we service</h1>
    <p class="lead">Not sure if we can help with your fireplace? If you have a gas or propane fireplace enclosed with a piece of glass, we can most likely help. Use the examples below to compare.</p>
  </div>
</section>
<section class="section" style="padding-top:12px">
  <div class="wrap">
    <h2><span class="badge yes" style="width:40px;height:40px;vertical-align:middle;margin-right:10px">{CHECK}</span>We service</h2>
    <p class="lead" style="margin-bottom:28px">Gas fireplaces, inserts and stoves with a fixed glass front.</p>
    <div class="gallery">{"".join(fig(f, t, d, "we-service-") for f, t, d in yes)}</div>
  </div>
</section>
<section class="section alt">
  <div class="wrap">
    <h2><span class="badge no" style="width:40px;height:40px;vertical-align:middle;margin-right:10px">{CROSS}</span>We do not service</h2>
    <p class="lead" style="margin-bottom:28px">Log sets in open fireplaces, whether they have a chain mesh screen, bifold glass doors or both.</p>
    <div class="gallery">{"".join(fig(f, t, d, "") for f, t, d in no)}</div>
    <p style="margin-top:28px">We also do not service wood-burning or pellet appliances or outdoor fireplaces and fire features, and we do not install fireplaces.</p>
  </div>
</section>
<section class="section dark cta">
  <div class="wrap">
    <h2>Still not sure?</h2>
    <p class="lead">Send us a text with a photo of your fireplace and we'll let you know.</p>
    <div class="btn-row"><a class="btn btn-primary" href="{SMS}">Text {PHONE}</a><a class="btn btn-light" href="request-service.html">Request Service</a></div>
  </div>
</section>
""" + FOOTER


def thanks():
    return head("Thank You | Central Coast Fireplace Repair", "Your signed service agreement has been received.", "thank-you.html", noindex=True) + header() + f"""
<section class="thanks">
  <div class="wrap">
    <div class="card">
      <div class="check-circle"><svg width="40" height="40" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="#F9F8F5" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg></div>
      <h1 style="font-size:clamp(2rem,4vw,2.8rem)">Thank you, you're all set.</h1>
      <p class="lead" style="margin:0 auto 18px">We've received your signed service agreement, and a copy will arrive in your email shortly. Nic looks forward to seeing you at your appointment.</p>
      <p>If anything changes before your visit, send us a text at <a href="{SMS}">{PHONE}</a> or email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
      <div class="btn-row" style="justify-content:center;margin-top:28px"><a class="btn btn-primary" href="index.html">Return to Our Website</a></div>
    </div>
  </div>
</section>
""" + FOOTER


def not_found():
    return head("Page Not Found | Central Coast Fireplace Repair", "Page not found.", "404.html", noindex=True) + header() + """
<section class="thanks"><div class="wrap"><div class="card"><h1 style="font-size:2.4rem">We couldn't find that page.</h1><p class="lead" style="margin:0 auto 24px">It may have moved. Here are a few places to start.</p><div class="btn-row" style="justify-content:center"><a class="btn btn-primary" href="index.html">Home</a><a class="btn btn-secondary" href="request-service.html">Request Service</a></div></div></div></section>
""" + FOOTER


LEGAL_STYLE = 'style="max-width:760px"'


def legal_page(slug, title, desc, h1, body):
    return head(f"{title} | Central Coast Fireplace Repair", desc, slug) + header() + f"""
<section class="page-head">
  <div class="wrap">
    <div class="eyebrow">LEGAL</div>
    <h1>{h1}</h1>
    <p class="subhead">Effective December 31, 2026</p>
  </div>
</section>
<section class="section" style="padding-top:0">
  <div class="wrap legal"><div {LEGAL_STYLE}>
{body}
  </div></div>
</section>
""" + FOOTER


def privacy():
    return legal_page("privacy.html", "Privacy Policy", "How Central Coast Fireplace Repair collects, uses and protects your information.", "Privacy Policy", f"""
    <p class="lead" style="color:inherit">Central Coast Fireplace Repair ("we," "us") respects your privacy. This policy explains what information we collect when you contact us, book an appointment or use our website, and how we use it.</p>
    <h3>Information we collect</h3>
    <ul>
      <li>Contact details you give us: your name, phone number, email address and service address.</li>
      <li>Appointment details: information about your fireplace, the service you need, gate codes or entry notes, and notes from our visits.</li>
      <li>Messages: texts, voicemails and emails you send us.</li>
      <li>Signed service agreements and waivers.</li>
      <li>Payment records. Card payments are processed by our payment provider; we do not store your full card number.</li>
      <li>Photos of your fireplace, taken during service when needed for repairs, estimates or parts orders.</li>
    </ul>
    <h3>How we use it</h3>
    <ul>
      <li>To schedule, confirm and remind you about appointments.</li>
      <li>To provide service, order parts, prepare estimates and send invoices.</li>
      <li>To answer your questions and keep a service history for your fireplace.</li>
      <li>To send seasonal service reminders, if you are a customer.</li>
    </ul>
    <h3>How we share it</h3>
    <p>We do not sell or rent your personal information. We share it only with the companies that help us run our business (for example, our scheduling, reminder, texting, e-signature and payment services), only as needed to provide our service, or when required by law. We may share photos of our work only with your permission, and never your address.</p>
    <h3>Text messages</h3>
    <p>Mobile phone numbers and text messaging consent are never shared with third parties for marketing purposes. See our <a href="sms-terms.html">SMS Terms</a> for details.</p>
    <h3>Your choices</h3>
    <p>You can ask us to update or delete your contact information at any time, unless we need to keep a record for an open appointment, invoice or legal reason. You can stop text messages by replying STOP.</p>
    <h3>Website</h3>
    <p>Our website does not require an account. We do not use analytics, advertising or tracking cookies.</p>
    <h3>Contact us</h3>
    <p>Central Coast Fireplace Repair<br>PO Box 1782, Watsonville, CA 95077<br>Text: <a href="{SMS}">{PHONE}</a><br>Email: <a href="mailto:{EMAIL}">{EMAIL}</a></p>""")


def sms_terms():
    return legal_page("sms-terms.html", "SMS Terms", "Text messaging terms for Central Coast Fireplace Repair: what we text about, how often, and how to opt out.", "SMS Terms", f"""
    <h3>What we text you about</h3>
    <p>When you text us or give us your mobile number, you agree to receive text messages from Central Coast Fireplace Repair about your service. That includes replies to your questions, appointment offers, booking confirmations, appointment reminders, links to sign service agreements, invoices and seasonal service reminders. We do not send promotional texts.</p>
    <h3>How often</h3>
    <p>Message frequency varies with your appointments and questions.</p>
    <h3>Cost</h3>
    <p>Message and data rates may apply.</p>
    <h3>How to stop</h3>
    <p>Reply STOP to any message to stop receiving texts. You'll get one message confirming you've been unsubscribed. To start again, text START to <a href="{SMS}">{PHONE}</a>.</p>
    <h3>Help</h3>
    <p>Reply HELP for help, or text us at <a href="{SMS}">{PHONE}</a>.</p>
    <h3>Privacy</h3>
    <p>Mobile phone numbers and text messaging consent are never shared with third parties for marketing purposes. See our <a href="privacy.html">Privacy Policy</a>.</p>
    <p>Carriers are not liable for delayed or undelivered messages.</p>""")


def redirect(to):
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>Moved</title>
<meta name="robots" content="noindex">
<link rel="canonical" href="{SITE}/{to}">
<meta http-equiv="refresh" content="0; url=/{to}">
<script>location.replace("/{to}");</script>
</head><body><p>This page has moved to <a href="/{to}">{SITE}/{to}</a>.</p></body></html>
"""


PAGES = {"index.html": home, "about.html": about, "request-service.html": request, "what-we-service.html": what, "thank-you.html": thanks, "404.html": not_found, "privacy.html": privacy, "sms-terms.html": sms_terms}
for name, fn in PAGES.items():
    open(os.path.join(ROOT, name), "w").write(fn())
os.makedirs(os.path.join(ROOT, "terms-and-conditions-page"), exist_ok=True)
open(os.path.join(ROOT, "terms-and-conditions-page", "index.html"), "w").write(redirect("sms-terms.html"))
for _t in TOWNS:
    open(os.path.join(ROOT, f"gas-fireplace-repair-{_t[0]}.html"), "w").write(town_page(*_t))

open(os.path.join(ROOT, "sitemap.xml"), "w").write(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>{SITE}/{p}</loc></url>\n" for p in ["", "what-we-service.html", "about.html", "request-service.html", "privacy.html", "sms-terms.html"] + [f"gas-fireplace-repair-{x[0]}.html" for x in TOWNS])
    + "</urlset>\n")
open(os.path.join(ROOT, "robots.txt"), "w").write(f"User-agent: *\nDisallow: /thank-you.html\nSitemap: {SITE}/sitemap.xml\n")
print("built", ", ".join(PAGES), "+", len(TOWNS), "town pages")
