"""One-off patch: Events page, home-page news ticker, lightbox, tentative-date countdown."""
import os
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

def sub(path, pairs):
    p = os.path.join(ROOT, path); s = open(p, encoding="utf-8").read()
    for a, b in pairs:
        assert a in s, "missing: " + a[:70]
        s = s.replace(a, b, 1)
    open(p, "w", encoding="utf-8").write(s)

EVENTS_CODE = r'''
# ---------------------------------------------------------------- events
EVENTS = [dict(
    id="mou-primax", title="MOU with Primax Eduacademy LLP", badge="Latest · Campus placement MOU",
    venue="St. Anne's First Grade College for Women, Miller Road, Bangalore – 52",
    summary="St. Anne's First Grade College for Women, Miller Road, Bangalore – 52, has signed an MOU and agreement, jointly with Primax Eduacademy LLP, for college campus placement.",
    tentative="27 February 2027", tentative_iso="2027-02-27",
    tags=["Campus placement", "MOU", "Bangalore"],
    images=[("mou-primax-1", "Signing of the campus placement MOU at St. Anne's First Grade College for Women: exchange of the signed documents"),
            ("mou-primax-2", "Presentation of the MOU documents and a memento at St. Anne's First Grade College for Women"),
            ("mou-primax-3", "Representatives gathered at St. Anne's First Grade College for Women after the MOU and agreement signing")],
)]

def ticker():
    items = "".join(f'<a href="/events/#{e["id"]}"><b>{esc(e["title"])}</b> — {esc(e["summary"])} <span class="tk-date">Tentative campus placement: {e["tentative"]}</span></a>' for e in EVENTS)
    return f\'\'\'<div class="ticker" role="region" aria-label="Latest news"><span class="tk-badge"><i></i>Latest</span><div class="tk-view"><div class="tk-track">{items}{items}{items}{items}</div></div></div>\'\'\'

def events_page():
    trail = [("Home", "/"), ("Events", None)]
    body = page_hero(trail, 'Events &amp; <span class="hl">milestones</span>', f"Campus partnerships, MOUs and milestones from {NAME}.")
    arts = ""
    for e in EVENTS:
        cover = e["images"][0]
        gal = "".join(f\'\'\'<a class="ev-ph" href="/assets/img/events/{n}.webp" data-lightbox data-cap="{esc(cap)}"{R(i)}><img src="/assets/img/events/{n}-thumb.webp" width="720" height="405" alt="{esc(cap)}" loading="lazy"><span>{ic("search")}</span></a>\'\'\' for i, (n, cap) in enumerate(e["images"]))
        tags = "".join(f"<span>{esc(t)}</span>" for t in e["tags"])
        arts += f\'\'\'<article class="event" id="{e["id"]}"><div class="event-cover"{R(0, "left")}><a href="/assets/img/events/{cover[0]}.webp" data-lightbox data-cap="{esc(cover[1])}"><img src="/assets/img/events/{cover[0]}.webp" width="1280" height="720" alt="{esc(cover[1])}" fetchpriority="high"></a><span class="ev-badge">{esc(e["badge"])}</span></div>
<div class="event-body"{R(1, "right")}><div class="quals">{tags}</div><h2>{esc(e["title"])}</h2><p class="ev-venue">{ic("pin")} {esc(e["venue"])}</p><p class="lead" style="font-size:1.1rem">{esc(e["summary"])}</p>
<div class="countdown" data-countdown="{e["tentative_iso"]}"><div class="cd-ring"><svg viewBox="0 0 120 120" aria-hidden="true"><circle class="bg" cx="60" cy="60" r="52"/><circle class="fg" cx="60" cy="60" r="52"/></svg><b data-cdnum>0</b><small>days to go</small></div>
<div><p class="cd-label">Tentative campus placement date</p><p class="cd-date">{e["tentative"]}</p><p class="form-note" style="margin:0">Tentative date for the current students; subject to confirmation.</p></div></div></div></article>
<div class="section-head" style="margin:56px 0 24px"{R()}><p class="eyebrow">Photo gallery</p><h3 style="font-size:1.5rem">From the MOU signing</h3></div><div class="ev-gallery">{gal}</div>\'\'\'
    body += f\'\'\'<section class="section"><div class="container">{arts}
<div class="panel center" style="margin-top:64px"{R(0, "zoom")}><div class="icon-badge" style="margin-inline:auto">{ic("calendar")}</div><h3>More events coming soon</h3><p style="color:var(--ink-2);max-width:56ch;margin-inline:auto">Campus drives, college partnerships and milestones will be added here. Want your institution featured, or to host a drive with us?</p><a class="btn" href="/contact/?service=Campus%20recruitment">Partner with us {ic("arrow","go")}</a></div></div></section>\'\'\'
    sch = [{"@type": "CollectionPage", "@id": SITE + "/events/#page", "url": SITE + "/events/", "name": "Events", "isPartOf": {"@id": SITE + "/#website"}},
           {"@type": "ItemList", "name": "Events", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f"{SITE}/events/#{e['id']}", "name": e["title"]} for i, e in enumerate(EVENTS)]}]
    sch += [{"@type": "Article", "@id": f"{SITE}/events/#{e['id']}-article", "headline": e["title"], "description": e["summary"], "image": f"{SITE}/assets/img/events/{e['images'][0][0]}.webp",
             "datePublished": TODAY, "author": {"@id": SITE + "/#org"}, "publisher": {"@id": SITE + "/#org"}, "mainEntityOfPage": f"{SITE}/events/#{e['id']}"} for e in EVENTS]
    return page("/events/", f"Events: MOU with Primax Eduacademy for Campus Placement | {NAME}",
                "Latest events from Parvathi Vrushabha HR Solution LLP: St. Anne's First Grade College for Women, Bangalore signs MOU with Primax Eduacademy LLP for campus placement.",
                body, trail, sch)

'''
EVENTS_CODE = EVENTS_CODE.replace("\\'\\'\\'", "'''")

sub("_build/build.py", [
    ('NAV = [("/", "Home"), ("/about/", "About"), ("/services/", "Services"), ("/industries/", "Industries"), ("/compliance/", "Compliance"), ("/careers/", "Careers"), ("/contact/", "Contact")]',
     'NAV = [("/", "Home"), ("/about/", "About"), ("/services/", "Services"), ("/industries/", "Industries"), ("/compliance/", "Compliance"), ("/careers/", "Careers"), ("/events/", "Events"), ("/contact/", "Contact")]'),
    ("\ndef not_found():", "\n" + EVENTS_CODE + "def not_found():"),
    ("body = hero + stats + marquee", "body = ticker() + hero + stats + marquee"),
    ('("/industries/", industries_page()),', '("/events/", events_page()), ("/industries/", industries_page()),'),
    ('- [Services]({SITE}/services/): All four service lines', '- [Events]({SITE}/events/): Latest news — St. Anne\'s First Grade College for Women signed an MOU with Primax Eduacademy LLP for campus placement (tentative placement date 27 Feb 2027)\n- [Services]({SITE}/services/): All four service lines'),
])

css = r'''
/* ---------- news ticker ---------- */
.ticker { display: flex; align-items: center; background: #fff; border-bottom: 1px solid var(--line); position: relative; z-index: 5; }
.tk-badge { flex: none; display: inline-flex; align-items: center; gap: 8px; background: var(--orange-d); color: #fff; font-weight: 800; font-size: .78rem; letter-spacing: .12em; text-transform: uppercase; padding: 13px 18px 13px clamp(16px, 4vw, 32px); clip-path: polygon(0 0, calc(100% - 14px) 0, 100% 50%, calc(100% - 14px) 100%, 0 100%); padding-right: 30px; position: relative; z-index: 2; }
.tk-badge i { width: 9px; height: 9px; border-radius: 50%; background: #fff; animation: ping-dot 1.4s ease-in-out infinite; }
@keyframes ping-dot { 0%, 100% { opacity: 1; transform: scale(1); } 50% { opacity: .35; transform: scale(.6); } }
.tk-view { overflow: hidden; flex: 1; mask-image: linear-gradient(90deg, transparent, #000 3%, #000 97%, transparent); -webkit-mask-image: linear-gradient(90deg, transparent, #000 3%, #000 97%, transparent); }
.tk-track { display: flex; width: max-content; animation: tick 55s linear infinite; }
.ticker:hover .tk-track, .ticker:focus-within .tk-track { animation-play-state: paused; }
.tk-track a { display: inline-flex; align-items: center; gap: 8px; white-space: nowrap; padding: 13px 0; margin-right: 80px; color: var(--ink); text-decoration: none; font-size: .95rem; }
.tk-track a::after { content: "✦"; color: var(--amber); margin-left: 80px; margin-right: -80px; }
.tk-track a b { color: var(--orange-d); font-weight: 800; } .tk-track a:hover { color: var(--orange-d); }
.tk-date { background: var(--bg-lime); color: var(--green); font-weight: 800; font-size: .78rem; padding: 3px 10px; border-radius: 999px; }
@keyframes tick { to { transform: translateX(-25%); } }

/* ---------- events ---------- */
.event { display: grid; grid-template-columns: 1.1fr .9fr; gap: clamp(24px, 4vw, 56px); align-items: center; }
.event-cover { position: relative; border-radius: 28px; overflow: hidden; box-shadow: var(--shadow-lg); background: var(--bg-aqua); }
.event-cover img { width: 100%; height: auto; aspect-ratio: 16/9; object-fit: cover; transition: transform .9s var(--ease); }
.event-cover:hover img { transform: scale(1.05); }
.ev-badge { position: absolute; left: 16px; top: 16px; background: var(--orange-d); color: #fff; font-weight: 800; font-size: .78rem; letter-spacing: .06em; text-transform: uppercase; padding: 7px 14px; border-radius: 999px; box-shadow: 0 8px 18px -8px rgba(201, 64, 15, .8); }
.event-body h2 { font-size: clamp(1.7rem, 3vw, 2.4rem); }
.ev-venue { display: flex; gap: 10px; align-items: flex-start; font-weight: 700; color: var(--green); } .ev-venue .ic { margin-top: 3px; }
.countdown { display: flex; gap: 22px; align-items: center; margin-top: 22px; background: linear-gradient(135deg, var(--bg-lime), var(--bg-aqua)); border: 1px solid var(--line); border-radius: 22px; padding: 20px 24px; }
.cd-ring { position: relative; width: 112px; height: 112px; flex: none; display: grid; place-items: center; text-align: center; align-content: center; }
.cd-ring svg { position: absolute; inset: 0; transform: rotate(-90deg); }
.cd-ring circle { fill: none; stroke-width: 7; stroke-linecap: round; } .cd-ring .bg { stroke: rgba(29, 35, 48, .1); }
.cd-ring .fg { stroke: var(--orange); stroke-dasharray: 327; stroke-dashoffset: 327; animation: cdfill 2s var(--ease) .4s forwards; }
@keyframes cdfill { to { stroke-dashoffset: 82; } }
.cd-ring b { font-family: var(--head); font-size: 2rem; line-height: 1; color: var(--orange-d); position: relative; }
.cd-ring small { font-weight: 700; font-size: .7rem; color: var(--ink-2); position: relative; letter-spacing: .04em; }
.cd-label { font-weight: 800; font-size: .76rem; letter-spacing: .1em; text-transform: uppercase; color: var(--ink-3); margin: 0 0 2px; }
.cd-date { font-family: var(--head); font-weight: 800; font-size: 1.5rem; margin: 0 0 4px; color: var(--ink); }
.ev-gallery { display: grid; grid-template-columns: repeat(3, 1fr); gap: 18px; }
.ev-ph { position: relative; display: block; border-radius: 20px; overflow: hidden; box-shadow: var(--shadow); aspect-ratio: 16/9; background: var(--bg-aqua); }
.ev-ph img { width: 100%; height: 100%; object-fit: cover; transition: transform .7s var(--ease); }
.ev-ph:hover img { transform: scale(1.08); }
.ev-ph span { position: absolute; right: 12px; bottom: 12px; width: 42px; height: 42px; border-radius: 50%; background: #fff; display: grid; place-items: center; opacity: 0; transform: scale(.7); transition: all .35s var(--ease); color: var(--orange-d); }
.ev-ph:hover span, .ev-ph:focus-visible span { opacity: 1; transform: none; }
.lb { position: fixed; inset: 0; z-index: 300; background: rgba(15, 20, 30, .92); display: none; align-items: center; justify-content: center; flex-direction: column; gap: 14px; padding: 20px; animation: fadeup .3s var(--ease); }
.lb.open { display: flex; }
.lb img { max-width: min(96vw, 1200px); max-height: 78vh; border-radius: 14px; box-shadow: 0 30px 80px rgba(0, 0, 0, .5); object-fit: contain; }
.lb p { color: #e8edf3; margin: 0; text-align: center; max-width: 70ch; font-size: .95rem; }
.lb button { position: absolute; border: 0; background: rgba(255, 255, 255, .14); color: #fff; width: 48px; height: 48px; border-radius: 50%; font-size: 1.6rem; cursor: pointer; transition: background .25s; display: grid; place-items: center; }
.lb button:hover { background: var(--orange-d); }
.lb .x { top: 18px; right: 18px; } .lb .pv { left: 18px; top: 50%; } .lb .nx { right: 18px; top: 50%; }
@media (max-width: 920px) { .event { grid-template-columns: 1fr; } .ev-gallery { grid-template-columns: 1fr 1fr; } }
@media (max-width: 640px) { .ev-gallery { grid-template-columns: 1fr; } .countdown { flex-direction: column; text-align: center; } .tk-badge { padding-block: 11px; } }
/* nav: switch to the menu button earlier now that there are 8 links */
@media (max-width: 1120px) {
  .burger { display: block; }
  .nav { position: fixed; inset: var(--hdr) 0 auto 0; background: var(--bg); border-bottom: 1px solid var(--line); box-shadow: var(--shadow-lg); flex-direction: column; align-items: stretch; padding: 14px 16px 22px; max-height: calc(100dvh - var(--hdr)); overflow-y: auto; transform: translateY(-12px); opacity: 0; visibility: hidden; transition: all .3s var(--ease); }
  .nav.open { transform: none; opacity: 1; visibility: visible; }
  .nav > ul { flex-direction: column; align-items: stretch; }
  .nav a.nl { padding: 14px 16px; border-radius: 12px; justify-content: space-between; }
  .sub { position: static; opacity: 1; visibility: visible; transform: none; box-shadow: none; border: 0; padding: 0 0 0 12px; min-width: 0; background: transparent; }
  .nav-cta { margin: 10px 0 0; } .nav-cta .btn { width: 100%; }
}
'''
open(os.path.join(ROOT, "assets/css/styles.css"), "a", encoding="utf-8").write(css)

js = open(os.path.join(ROOT, "assets/js/main.js"), encoding="utf-8").read()
cd = r'''
  /* ---- countdown to a tentative date ---- */
  $$('[data-countdown]').forEach(function (c) {
    var days = Math.ceil((new Date(c.getAttribute('data-countdown') + 'T00:00:00') - new Date()) / 864e5), n = $('[data-cdnum]', c);
    if (!n) return;
    if (days < 0) { c.style.display = 'none'; return; }
    n.setAttribute('data-count', days); n.textContent = days;
  });
'''
lb = r'''
  /* ---- photo lightbox ---- */
  var lbItems = $$('[data-lightbox]');
  if (lbItems.length) {
    var box = d.createElement('div'); box.className = 'lb'; box.setAttribute('role', 'dialog'); box.setAttribute('aria-modal', 'true'); box.setAttribute('aria-label', 'Photo viewer');
    box.innerHTML = '<button class="x" aria-label="Close">&times;</button><button class="pv" aria-label="Previous photo">&#8249;</button><img alt=""><p></p><button class="nx" aria-label="Next photo">&#8250;</button>';
    d.body.appendChild(box);
    var bi = $('img', box), bp = $('p', box), cur = 0, last = null;
    function show(i) { cur = (i + lbItems.length) % lbItems.length; var a = lbItems[cur]; bi.src = a.getAttribute('href'); bi.alt = a.getAttribute('data-cap') || ''; bp.textContent = a.getAttribute('data-cap') || ''; }
    function close() { box.classList.remove('open'); d.body.style.overflow = ''; if (last) last.focus(); }
    lbItems.forEach(function (a, i) { a.addEventListener('click', function (e) { e.preventDefault(); last = a; show(i); box.classList.add('open'); d.body.style.overflow = 'hidden'; $('.x', box).focus(); }); });
    $('.x', box).addEventListener('click', close); $('.pv', box).addEventListener('click', function () { show(cur - 1); }); $('.nx', box).addEventListener('click', function () { show(cur + 1); });
    box.addEventListener('click', function (e) { if (e.target === box) close(); });
    d.addEventListener('keydown', function (e) { if (!box.classList.contains('open')) return; if (e.key === 'Escape') close(); if (e.key === 'ArrowRight') show(cur + 1); if (e.key === 'ArrowLeft') show(cur - 1); });
  }

'''
marker = "  /* ---- header, progress bar, back-to-top ---- */"
assert marker in js and "  /* ---- reveal on scroll ---- */" in js
js = js.replace(marker, cd + "\n" + marker, 1)
js = js.replace("  /* ---- reveal on scroll ---- */", lb + "  /* ---- reveal on scroll ---- */", 1)
js = js.replace("'[data-reveal], .tier, .ring-card, .reg, .clock, .tl, [data-count]'", "'[data-reveal], .tier, .ring-card, .reg, .clock, .tl, [data-count]'")
open(os.path.join(ROOT, "assets/js/main.js"), "w", encoding="utf-8").write(js)
print("patched")
