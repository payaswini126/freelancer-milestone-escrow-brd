"""Render the static showcase: site/index.html, site/brd/index.html and site/404.html (all copy in the initial HTML)."""
import html, json, re
from pathlib import Path
import markdown
import brd_data as D

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
B = json.loads((SITE / "data/baseline.json").read_text())
J = json.loads((SITE / "data/brd.json").read_text())
H = B["headline"]
REPO = "https://github.com/payaswini126/freelancer-milestone-escrow-brd"
URL = "https://freelancer-milestone-escrow-brd.vercel.app"
FONTS = "https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=JetBrains+Mono:wght@500;700&family=Space+Grotesk:wght@400;500;600;700&display=swap"
e = lambda t: html.escape(str(t))
AUTHOR = {"@type": "Person", "name": "Payaswini N", "url": "https://payaswini-portfolio-seven.vercel.app/", "sameAs": ["https://github.com/payaswini126"]}


def seo(path, title, desc, alt, noindex=False):
    assert len(title) < 60, (title, len(title)); assert len(desc) < 160, (desc, len(desc))
    url = URL + path
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebSite", "@id": URL + "/#website", "name": "KeptWord", "url": URL + "/", "inLanguage": "en", "author": AUTHOR},
        {"@type": "CreativeWork", "name": title, "url": url, "description": desc, "genre": "Business Analyst case study",
         "keywords": "BRD, business analysis, freelancer payments, milestone escrow, requirements traceability matrix, user stories, KPIs, India",
         "image": URL + "/og-image.png", "inLanguage": "en", "dateCreated": "2026-12-11", "sameAs": [REPO], "author": AUTHOR, "publisher": AUTHOR}]}
    robots = "noindex, follow" if noindex else "index, follow, max-image-preview:large"
    canon = "" if noindex else f'<link rel="canonical" href="{url}" />\n'
    return f"""<!-- seo:start -->
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}" />
{canon}<meta name="robots" content="{robots}" />
<meta name="author" content="Payaswini N" />
<meta name="theme-color" content="#F6F5F1" />
<link rel="icon" href="/favicon.svg" type="image/svg+xml" />
<link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png" />
<link rel="apple-touch-icon" href="/apple-touch-icon.png" />
<meta property="og:type" content="website" />
<meta property="og:site_name" content="KeptWord" />
<meta property="og:locale" content="en_IN" />
<meta property="og:title" content="{e(title)}" />
<meta property="og:description" content="{e(desc)}" />
<meta property="og:url" content="{url}" />
<meta property="og:image" content="{URL}/og-image.png" />
<meta property="og:image:width" content="1200" />
<meta property="og:image:height" content="630" />
<meta property="og:image:alt" content="{e(alt)}" />
<meta name="twitter:card" content="summary_large_image" />
<meta name="twitter:title" content="{e(title)}" />
<meta name="twitter:description" content="{e(desc)}" />
<meta name="twitter:image" content="{URL}/og-image.png" />
<meta name="twitter:image:alt" content="{e(alt)}" />
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<!-- seo:end -->"""


def page(head_seo, body, extra_js=""):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
{head_seo}
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preload" as="style" href="{FONTS}" />
<link href="{FONTS}" rel="stylesheet" />
<link rel="stylesheet" href="/vendor/lenis.css"><link rel="stylesheet" href="/assets/styles.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<nav class="nav" aria-label="Main"><a class="brand" href="/">KeptWord<span aria-hidden="true"> 🔐</span></a>
<a class="l" href="/#problem">Problem</a><a class="l" href="/#process">Process</a><a class="l" href="/#requirements">Requirements</a><a class="l" href="/#stories">Stories</a><a class="l" href="/#kpis">KPIs</a>
<a class="cta" href="/brd/">Read the BRD</a></nav>
{body}
<footer><div class="wrap" style="display:flex;flex-wrap:wrap;gap:18px;justify-content:space-between;align-items:center">
<p style="margin:0">Business Analyst case study by <a href="https://payaswini-portfolio-seven.vercel.app/">Payaswini N</a> · <a href="{REPO}">Source on GitHub</a> · Problem from <a href="https://razorpay.com/m/fix-my-itch/">Razorpay Fix My Itch</a></p>
<p class="mono" style="margin:0">2026 Edition · BA Project No.03 · Gigsquare data is SYNTHETIC</p></div></footer>
<script src="/vendor/lenis.min.js" defer></script>
<script src="https://cdn.jsdelivr.net/npm/motion@11.11.13/dist/motion.js" defer></script>
{extra_js}<script src="/assets/app.js" defer></script>
</body>
</html>
"""


def inr(n):
    return "₹" + f"{int(n):,}" if n < 100000 else "₹" + format_lakh(n)

def format_lakh(n):
    s = str(int(n)); last3, rest = s[-3:], s[:-3]; parts = []
    while len(rest) > 2: parts.insert(0, rest[-2:]); rest = rest[:-2]
    if rest: parts.insert(0, rest)
    return ",".join(parts + [last3])


def lanes(flow):
    rows = []
    for lane in flow["lanes"]:
        cells = []
        for i, st in enumerate(flow["steps"]):
            if st[0] == lane:
                cells.append(f'<div class="step {st[3]}"><b>{st[1]}</b>{e(st[2])}</div>')
            else:
                cells.append('<div class="gap" aria-hidden="true"></div>')
        rows.append(f'<div class="lane"><div class="ln">{e(lane)}</div><div class="row">{"".join(cells)}</div></div>')
    return "".join(rows)

# ---------- index ----------
words = "Pay for the work, not the".split()
h1 = " ".join(f'<span class="w">{w}</span>' for w in words) + ' <span class="w serif">silence.</span>'
stats = [("58-61%", "of Indian freelancers have gone unpaid at least once", "S3/S4"), ("7.7M → 23.5M", "gig workers in India, 2020-21 to 2029-30 (NITI Aayog)", "S2"),
         ("Itch 76", "Fix My Itch score for freelancers ghosting after partial payments", "S1"), ("0", "statutory milestone-payment protections for freelancers in India", "S6")]
marq = " ".join(f'<span>{a} <b>·</b> {b}</span>' for a, b, _ in stats) + ' <span>One milestone funded at a time <b>·</b> 72-hour check-ins <b>·</b> 7-day auto-release <b>·</b> 10-day silent refund</span>'
src_url = {s[0]: s[2] for s in D.SOURCES}

def src_links(code):
    return ", ".join(f'<a href="{src_url[c]}">{c}</a>' for c in code.split("/") if c in src_url) if "/" in code else f'<a href="{src_url[code]}">{code}</a>'

prob_cards = "".join(f'<div class="card rv {cl}"><span class="big">{e(a)}</span><p>{e(b)}</p><p class="src">Source {src_links(c.replace("S3/S4", "S3/S4"))}</p></div>'
                     for (a, b, c), cl in zip(stats, ["c-coral", "c-mint", "c-yellow", "c-sky"]))

fail = [r for r in B["by_outcome"] if r["outcome"] != "Completed"]
kpi_cards = [
    ("c-coral", "Freelancer ghosted", H["freelancer_ghost_pct"], "%", 1, False, "after an advance"),
    ("c-pink", "Client ghosted", H["client_ghost_pct"], "%", 1, False, "after delivery"),
    ("c-yellow", "Money stranded", H["stranded_inr"], "", 0, True, f"across {H['engagements']:,} engagements"),
    ("c-lilac", "Days to notice silence", H["avg_days_to_detect"], " days", 1, False, "average, today"),
]
kpi_html = "".join(f'<div class="card rv {c}"><p class="mono">{e(t)}</p><span class="big" data-count="{v}" data-dec="{d}" data-suf="{s}" {"data-inr=1 data-pre=₹" if inr_ else ""}>{"₹" + format_lakh(v) if inr_ else str(v) + s}</span><p>{e(sub)}</p></div>'
                   for c, t, v, s, d, inr_, sub in kpi_cards)
mx = max(max(r["freelancer_ghost_pct"], r["client_ghost_pct"]) for r in B["by_advance"]) * 1.15
def bars(key, cls):
    return "".join(f'<div class="bar"><span class="mono">{r["advance_pct"]}% adv.</span><div class="t" role="img" aria-label="{r["advance_pct"]}% advance: {r[key]}%"><div class="f {cls}" data-v="{r[key] / mx:.3f}"></div></div><b>{r[key]}%</b></div>' for r in B["by_advance"])
mmx = max(r["avg_stranded_inr"] for r in B["by_milestones"]) * 1.1
mbars = "".join(f'<div class="bar"><span class="mono">{r["milestones"]} milestone{"s" if r["milestones"] > 1 else ""}</span><div class="t" role="img" aria-label="{r["milestones"]} milestones: ₹{format_lakh(r["avg_stranded_inr"])} stranded per failure"><div class="f sky" data-v="{r["avg_stranded_inr"] / mmx:.3f}"></div></div><b>₹{round(r["avg_stranded_inr"] / 1000)}k</b></div>' for r in B["by_milestones"])

level = {"High": .8, "Medium": .36, "Low": .14}
cols = ["c-coral", "c-lime", "c-lilac", "c-mint", "c-yellow", "c-sky", "c-pink", "c-mint", "c-yellow", "c-lilac"]
dots, sh_cards = [], []
seen = {}
for i, s in enumerate(D.STAKEHOLDERS, 1):
    x, y = level[s[2]], level[s[3]]
    key = (s[3], s[2]); off = seen.get(key, 0); seen[key] = off + 1
    dots.append(f'<span class="dot {cols[i-1]}" tabindex="0" style="left:{(x * 100) + (off % 3 - 1) * 7 + (off // 3) * 3:.0f}%;top:{(1 - y) * 100 + (off // 3) * 9 - 4:.0f}%" title="{e(s[0])}" aria-label="{e(s[0])}: interest {s[2]}, influence {s[3]}">{i}</span>')
    sh_cards.append(f'<div class="card rv {cols[i-1]} sh"><p class="mono">#{i} · RACI {s[5]}</p><h3>{e(s[0])}</h3><p>{e(s[4])}</p><p><span class="pill">Interest {s[2]}</span><span class="pill">Influence {s[3]}</span></p></div>')
pi = f'''<div class="pi-wrap rv" role="group" aria-label="Power-interest grid of the {len(D.STAKEHOLDERS)} stakeholders">
<div class="q" style="left:0;top:0"><span class="mono">Keep satisfied</span></div><div class="q c-lime" style="left:50%;top:0"><span class="mono">Manage closely</span></div>
<div class="q" style="left:0;top:50%;background:#efeee8"><span class="mono">Monitor</span></div><div class="q c-mint" style="left:50%;top:50%"><span class="mono">Keep informed</span></div>
{"".join(dots)}</div><p class="note">x = interest, y = influence. Hover or focus a number to see the stakeholder.</p>'''

areas = sorted({f[1] for f in D.FR}, key=[f[1] for f in D.FR].index)
area_chips = '<button class="chip" data-g="area" data-f="all" aria-pressed="true">All areas</button>' + "".join(f'<button class="chip" data-g="area" data-f="{a}" aria-pressed="false">{a}</button>' for a in areas)
pr_chips = '<button class="chip" data-g="pr" data-f="all" aria-pressed="true">Any priority</button>' + "".join(f'<button class="chip" data-g="pr" data-f="{p}" aria-pressed="false">{p}</button>' for p in ["Must", "Should", "Could"])
reqs = "".join(f'<article class="req" data-area="{f[1]}" data-pr="{f[3]}"><span class="id">{f[0]}</span><p>{e(f[2])}</p><div class="meta"><span class="pill">{f[1]}</span><span class="pill {f[3]}">{f[3]}</span><span class="pill">{f[4]}</span></div></article>' for f in D.FR)
nfrs = "".join(f'<article class="req"><span class="id" style="background:var(--lilac)">{n[0]}</span><p><b>{n[1]}.</b> {e(n[2])}</p><div class="meta"><span class="pill {n[3]}">{n[3]}</span></div></article>' for n in D.NFR)
pcols = {"Client": "c-coral", "Freelancer": "c-lime", "Mediator": "c-lilac", "Finance": "c-sky", "Trust & Safety": "c-yellow", "Both": "c-pink", "Head of Marketplace": "c-mint"}
stories = "".join(f'<details class="story rv"><summary><div class="who"><span class="pill {pcols.get(s[1], "")}">{e(s[1])}</span><span class="mono">{s[0]} · {s[6]} pts</span></div><p style="margin:0;font-weight:600">{e(s[2])}</p></summary><div class="ac"><p class="mono" style="margin:0 0 4px">Acceptance criteria</p><p style="margin:0">{e(s[3])}</p><p class="note" style="margin:8px 0 0">Traces to {e(s[4])} · {s[5]}</p></div></details>' for s in D.STORIES)
rtm_rows = "".join("<tr>" + "".join(f"<td>{e(v)}</td>" for v in r.values()) + "</tr>" for r in J["rtm"])
rtm = f'<div class="tablewrap rv"><table id="rtm"><caption class="mono" style="text-align:left;padding:10px 14px">Requirements traceability matrix ({len(J["rtm"])} rows)</caption><thead><tr>{"".join(f"<th scope=col>{e(k)}</th>" for k in J["rtm"][0])}</tr></thead><tbody>{rtm_rows}</tbody></table></div>'
kcols = ["c-coral", "c-pink", "c-sky", "c-lilac", "c-mint", "c-yellow", "c-lime", "c-coral"]
kpis = "".join(f'<div class="card rv kpi {kcols[i]}"><p class="mono">{e(k[4])}</p><h3>{e(k[0])}</h3><p class="from">Today: <b>{e(k[1])}</b></p><span class="arrow">→ {e(k[2])}</span><p class="note" style="color:var(--ink)">{e(k[3])}</p></div>' for i, k in enumerate(J["kpis"]))
risks = "".join(f'<div class="card rv"><p class="mono">{r[0]} · likelihood {r[2]}</p><h3>{e(r[1])}</h3><p>{e(r[3])}</p></div>' for r in D.RISKS)
sources = "".join(f'<li><b>{s[0]}</b><a href="{s[2]}">{e(s[1])}</a></li>' for s in D.SOURCES)
goals = "".join(f'<li><b class="mono">{g[0]}</b> {e(g[1])}</li>' for g in D.GOALS)

body = f"""<header class="hero" aria-label="Introduction">
<div class="hero-card">
<canvas id="vault" aria-hidden="true"></canvas>
<p class="hud tl mono"><span id="hud-xy">X 0000 · Y 0000</span><br><span id="hud-lock">ESCROW LOCK 000%</span><br>ITCH SCORE 76 · B2B SERVICES</p>
<span class="sticker s1" aria-hidden="true">BA case study ✦</span><span class="sticker s2" aria-hidden="true">Fix My Itch ✋</span><span class="sticker s3" aria-hidden="true">22 FR · 14 stories</span>
<div class="hero-copy">
<span class="kicker mono">KeptWord · BRD v1.0 · 11 Dec 2026</span>
<h1>{h1}</h1>
<p class="lede">A Business Requirements Document for milestone escrow and two-sided accountability, so Indian freelancers stop vanishing after the advance and clients stop vanishing before the final invoice.</p>
<div class="btns"><a class="btn" href="/brd/">Read the full BRD →</a><a class="btn alt" href="#process">See the process maps</a></div>
</div>
<p class="hud bl mono">Directions: 1. Move to scatter the coins &nbsp;2. Drag to fling them &nbsp;3. Scroll to lock them in escrow</p>
<div class="hud br mono scroll-cue">Scroll to continue<i></i></div>
</div>
</header>
<div class="marquee" aria-hidden="true"><div class="track">{marq} {marq}</div></div>
<main id="main">
<section id="problem"><div class="wrap">
<span class="eyebrow mono">01 · The itch</span>
<div class="editorial">
<div class="rv"><h2>Trust runs on one advance and a <span class="serif">chat thread.</span></h2><p class="intro">{e(D.PROBLEM)}</p></div>
<div class="blob rv"><p class="quote">“Why do freelancers ghost projects after partial payments without accountability systems?”</p><p class="mono" style="margin-top:16px">Razorpay Fix My Itch · B2B Services · Itch 76 (<a href="https://razorpay.com/m/fix-my-itch/">S1</a>)</p></div>
</div>
<div class="grid g4" style="margin-top:48px">{prob_cards}</div>
</div></section>

<section id="baseline" style="background:#fff;border-block:2.5px solid var(--ink)"><div class="wrap">
<span class="eyebrow mono">02 · Baseline (SYNTHETIC)</span>
<h2>What a year of handshake deals <span class="serif">costs.</span></h2>
<p class="intro">SQL over a SYNTHETIC ledger of {H['engagements']:,} FY2025-26 engagements at Gigsquare, a fictional marketplace modelled on the public survey ranges. Only {H['contract_pct']}% had written terms and {H['on_platform_pct']}% of deals were paid on-platform.</p>
<div class="grid g4" style="margin:30px 0 40px">{kpi_html}</div>
<div class="grid g2">
<div class="card rv"><h3>Ghost rate by advance size</h3><div class="toggle" data-target="adv" role="group" aria-label="Chart series"><span class="ind" aria-hidden="true"></span><button data-val="f" aria-pressed="true">Freelancer ghosted</button><button data-val="c" aria-pressed="false">Client ghosted</button></div>
<div class="bars" data-group="adv" data-val="f">{bars('freelancer_ghost_pct', '')}</div><div class="bars" data-group="adv" data-val="c" hidden>{bars('client_ghost_pct', 'lime')}</div>
<p class="note">Bigger advances move the risk to the client; no advance moves it to the freelancer. One funded milestone at a time balances both.</p></div>
<div class="card rv"><h3>₹ stranded per failed engagement</h3><p class="note" style="margin-bottom:18px">by number of milestones in the deal</p><div class="bars">{mbars}</div>
<p class="note">Splitting into 4 milestones cut the money stuck in each failure by {round(100 * (1 - B['by_milestones'][-1]['avg_stranded_inr'] / B['by_milestones'][0]['avg_stranded_inr']))}%.</p></div>
</div></div></section>

<section id="goals"><div class="wrap sticky-wrap">
<div class="stick rv"><span class="eyebrow mono">03 · Objectives & scope</span><h2>Five goals, <span class="serif">measurable</span> from day one.</h2><p class="intro">v1 covers fixed-price INR projects between Indian clients and freelancers. Hourly work, FX and recovery of past off-platform losses are out of scope.</p></div>
<ol class="sources rv" style="align-self:center">{goals}</ol>
</div></section>

<section id="stakeholders" style="background:var(--mint);border-block:2.5px solid var(--ink)"><div class="wrap">
<span class="eyebrow mono">04 · Stakeholders</span><h2>Ten groups, two of them <span class="serif">ghosting each other.</span></h2>
<div class="grid g2" style="align-items:start;margin-bottom:24px"><div>{pi}</div><div class="rv"><p class="intro" style="color:var(--ink)">Clients and freelancers sit in “manage closely”: both have high interest and the power to walk away. The sponsor (Head of Marketplace) is accountable for sign-off; Trust & Safety, the dispute desk and engineering are responsible for delivery.</p></div></div>
<div class="grid g3">{"".join(sh_cards)}</div>
</div></section>

<section id="process"><div class="wrap proc">
<span class="eyebrow mono">05 · Process maps</span><h2>From chasing on chat to <span class="serif">clear timers.</span></h2>
<div class="toggle" data-target="flow" role="group" aria-label="Process map"><span class="ind" aria-hidden="true"></span><button data-val="asis" aria-pressed="true">As-is (today)</button><button data-val="tobe" aria-pressed="false">To-be (KeptWord)</button></div>
<div class="lanes" data-group="flow" data-val="asis">{lanes(D.AS_IS)}</div>
<div class="lanes" data-group="flow" data-val="tobe" hidden>{lanes(D.TO_BE)}</div>
<div class="legend"><span class="pill" style="background:var(--coral)">Pain point</span><span class="pill" style="background:var(--lime)">New control</span><span class="pill">Unchanged step</span></div>
</div></section>

<section id="requirements" style="background:#fff;border-block:2.5px solid var(--ink)"><div class="wrap">
<span class="eyebrow mono">06 · Requirements</span><h2>{len(D.FR)} functional, {len(D.NFR)} <span class="serif">non-functional.</span></h2>
<p class="intro">Prioritised with MoSCoW and tied to a business objective. Filter by area or priority.</p>
<div class="chips" role="group" aria-label="Filter by area">{area_chips}</div>
<div class="chips" role="group" aria-label="Filter by priority">{pr_chips}</div>
<p id="req-count" class="note" aria-live="polite">{len(D.FR)} requirements shown</p>
<div class="reqs">{reqs}</div>
<h3 style="margin-top:46px">Non-functional requirements</h3><div class="reqs">{nfrs}</div>
</div></section>

<section id="stories"><div class="wrap">
<span class="eyebrow mono">07 · User stories</span><h2>{len(D.STORIES)} stories, ready for <span class="serif">Jira.</span></h2>
<p class="intro">Open a card for its Gherkin-style acceptance criteria. The same stories are in <a href="{REPO}/blob/main/docs/user-stories-jira.csv">docs/user-stories-jira.csv</a> for a Jira import.</p>
<div class="stories">{stories}</div>
</div></section>

<section id="rtm" style="background:var(--lilac);border-block:2.5px solid var(--ink)"><div class="wrap">
<span class="eyebrow mono">08 · Traceability</span><h2>Every requirement traced to a <span class="serif">story, test and KPI.</span></h2>
<label for="rtm-q" class="mono" style="display:block;margin-bottom:8px">Search the matrix</label><input id="rtm-q" class="search" type="search" placeholder="Try FR-12, Disputes or BO-4">
{rtm}
</div></section>

<section id="kpis"><div class="wrap">
<span class="eyebrow mono">09 · KPIs</span><h2>How we will know it <span class="serif">worked.</span></h2>
<p class="intro">Baselines come from the SYNTHETIC ledger; targets are for two quarters after launch. North Star: milestones released on time.</p>
<div class="grid g4">{kpis}</div>
</div></section>

<section id="risks" style="background:var(--yellow);border-block:2.5px solid var(--ink)"><div class="wrap">
<span class="eyebrow mono">10 · Risks</span><h2>What could go <span class="serif">wrong.</span></h2>
<div class="grid g3">{risks}</div>
</div></section>

<section id="sources"><div class="wrap">
<span class="eyebrow mono">11 · Sources</span><h2>Real facts, <span class="serif">cited.</span></h2>
<p class="intro">Market facts are real and linked. Gigsquare and all engagement-level numbers are SYNTHETIC.</p>
<ol class="sources">{sources}</ol>
<div class="btns" style="margin-top:30px"><a class="btn" href="/brd/">Read the full BRD →</a><a class="btn alt" href="{REPO}">View the repo on GitHub</a></div>
</div></section>
</main>"""

(SITE / "index.html").write_text(page(seo("/", "KeptWord: Freelancer Milestone Escrow BRD · BA Case Study",
    "BA case study by Payaswini N: a BRD that stops freelancer and client ghosting in India with milestone escrow, process maps, FR/NFR, RTM and KPIs.",
    "KeptWord: pay for the work, not the silence"), body, '<script src="/assets/hero.js" defer></script>\n'))

# ---------- BRD page ----------
md = (ROOT / "docs/BRD.md").read_text()
blocks = iter([lanes(D.AS_IS), lanes(D.TO_BE)])
md = re.sub(r"```mermaid.*?```", lambda m: f'<div class="lanes">{next(blocks)}</div>', md, flags=re.S)
doc = markdown.markdown(md, extensions=["tables"])
doc = doc.replace("<h1>", '<h1 style="margin-top:0">', 1)
heads = re.findall(r"<h2>(.*?)</h2>", doc)
def slug(t): return re.sub(r"[^a-z0-9]+", "-", re.sub(r"<.*?>", "", t).lower()).strip("-")
for t in heads:
    doc = doc.replace(f"<h2>{t}</h2>", f'<h2 id="{slug(t)}">{t}</h2>', 1)
toc = '<nav class="toc" aria-label="Sections">' + "".join(f'<a href="#{slug(t)}">{re.sub(r"<.*?>", "", t)}</a>' for t in heads) + "</nav>"
doc = doc.replace("</h1>", "</h1>" + toc, 1) if False else doc
first_h2 = doc.index("<h2")
doc = doc[:first_h2] + toc + doc[first_h2:]
brd_body = f'<main id="main" class="doc"><p class="mono"><a href="/">← KeptWord showcase</a> · Business Analyst case study</p>{doc}</main>'
(SITE / "brd").mkdir(exist_ok=True)
(SITE / "brd/index.html").write_text(page(seo("/brd/", "KeptWord BRD: Requirements, RTM & KPIs · Payaswini N",
    "Full KeptWord BRD: stakeholders, as-is/to-be process maps, 22 functional and 12 non-functional requirements, user stories, RTM and KPIs.",
    "KeptWord Business Requirements Document"), brd_body))

nf = '<main id="main" class="doc" style="min-height:70vh"><p class="mono">404 · Off the map</p><h1>This milestone <span class="serif">doesn’t exist.</span></h1><p class="intro">The page you wanted is not here. Head back to the showcase or read the BRD.</p><div class="btns"><a class="btn" href="/">Back to KeptWord</a><a class="btn alt" href="/brd/">Read the BRD</a></div></main>'
(SITE / "404.html").write_text(page(seo("/404", "Page not found · KeptWord BRD", "This page does not exist. Go back to the KeptWord BRD case study by Payaswini N.", "KeptWord", noindex=True), nf))
print("site written:", [p.name for p in SITE.rglob("*.html")])
