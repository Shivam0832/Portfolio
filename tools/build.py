"""Builds the static site from tools/content.py. Run from the repo root: python3 tools/build.py"""
import json
import os
import sys
from html import escape as e

sys.path.insert(0, os.path.dirname(__file__))
from content import (SITE_URL, EMAIL, LINKS, PROJECTS, FINDINGS, SKILLS, SKILL_PROOF, CREDENTIALS, RESUME)  # noqa: E402
from art import ART  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VERSION = "4"

ARROW = '<svg class="ic" viewBox="0 0 16 16" aria-hidden="true"><path d="M4 12 12 4M6 4h6v6" fill="none" stroke="currentColor" stroke-width="1.6"/></svg>'


def head(title, desc, base, path, extra=""):
    canonical = SITE_URL + path
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="author" content="Shivam Shinde">
<meta name="theme-color" content="#2741d0">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{SITE_URL}assets/social-card.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{base}assets/favicon.svg" type="image/svg+xml">
<link rel="preload" href="{base}assets/fonts/schibsted-grotesk-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{base}assets/fonts/caveat-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<script>document.documentElement.classList.add("js")</script>
<link rel="stylesheet" href="{base}assets/site.css?v={VERSION}">
{extra}</head>
"""


def nav(base, home):
    h = "" if home else f"{base}"
    links = [("Work", "#work"), ("Findings", "#findings"), ("Skills", "#skills"), ("About", "#about"), ("Contact", "#contact")]
    items = "".join(f'<a href="{h}{href}">{label}</a>' for label, href in links)
    return f"""<a class="skip" href="#main">Skip to content</a>
<header class="nav">
  <a class="brand" href="{base}" aria-label="Shivam Shinde, home"><span class="mark" aria-hidden="true">S</span><span>Shivam Shinde</span></a>
  <nav class="links" id="nav-links" aria-label="Main">{items}</nav>
  <div class="nav-end">
    <a class="btn btn-solid btn-sm" href="{base}resume/">Résumé</a>
    <button class="menu" type="button" aria-controls="nav-links" aria-expanded="false" aria-label="Open menu"><span></span><span></span></button>
  </div>
</header>
"""


def footer(base):
    return f"""<footer class="foot">
  <p>© 2026 Shivam Shinde. Built by hand, no framework.</p>
  <p>The 3D version of this site still lives <a href="{base}classic/">here</a>.</p>
  <a href="#top" class="totop">Back to top</a>
</footer>
<script src="{base}assets/site.js?v={VERSION}" defer></script>
</body>
</html>
"""


def figures(p):
    return "".join(f'<div><dt>{e(v)}</dt><dd>{e(l)}</dd></div>' for v, l in p["figures"])


def stack(p):
    return "".join(f"<li>{e(s)}</li>" for s in p["stack"])


def project_links(p, base, case=True):
    out = []
    if case:
        out.append(f'<a class="btn btn-solid" href="{base}projects/{p["slug"]}/">Read the case study</a>')
    if p.get("live"):
        out.append(f'<a class="btn" href="{p["live"]}" target="_blank" rel="noopener">{e(p.get("live_label", "Live demo"))} {ARROW}</a>')
    if p.get("source"):
        out.append(f'<a class="btn" href="{p["source"]}" target="_blank" rel="noopener">Source {ARROW}</a>')
    return "".join(out)


# ---------------------------------------------------------------- home

def home():
    base = ""
    slides = []
    for i, p in enumerate(PROJECTS):
        slides.append(f"""
    <article class="slide" id="w-{p['slug']}" aria-roledescription="slide" aria-label="{i+1} of {len(PROJECTS)}: {e(p['name'])}">
      <div class="art">
        {ART[p['slug']]}
        <p class="pen pen-note">{e(p['note'])}</p>
      </div>
      <div class="slide-body">
        <h3>{e(p['name'])}</h3>
        <p class="slide-line">{e(p['line'])}</p>
        <p>{e(p['summary'])}</p>
        <dl class="figs">{figures(p)}</dl>
        <ul class="stack" aria-label="Built with">{stack(p)}</ul>
        <p class="status">{e(p['status'])}</p>
        <div class="row-links">{project_links(p, base)}</div>
      </div>
    </article>""")
    tabs = "".join(f'<button type="button" role="tab" data-go="{i}" aria-selected="{"true" if i == 0 else "false"}">{e(p["name"])}</button>' for i, p in enumerate(PROJECTS))

    findings = "".join(f"""
      <details class="finding">
        <summary><span class="fid">{f['id']}</span><span class="sev sev-{f['sev'].lower()}">{f['sev']}</span><span class="ftitle">{e(f['title'])}</span><span class="fwhere">{e(f['where'])}</span></summary>
        <div class="fbody"><div><h4>What went wrong</h4><p>{e(f['what'])}</p></div><div><h4>The fix</h4><p>{e(f['fix'])}</p></div></div>
      </details>""" for f in FINDINGS)

    groups = "".join(f"""
        <div class="sgroup"><h3>{e(g)}</h3><div class="chips">{''.join(f'<button type="button" aria-pressed="false" data-skill="{e(s)}">{e(s)}</button>' for s in items)}</div></div>""" for g, items in SKILLS)

    creds = "".join(f'<li><strong>{e(t)}</strong><span>{e(by)}</span></li>' for t, by in CREDENTIALS)

    editions = "".join(f"""
      <div class="edition">
        <h3>{e(r['label'])} edition</h3>
        <p>{e(r['pitch'])}</p>
        <div class="row-links"><a class="btn btn-solid" href="resume/?edition={key}">Open on the web</a><a class="btn" href="{r['pdf']}" download>Download PDF</a></div>
      </div>""" for key, r in RESUME.items())

    proof = json.dumps(SKILL_PROOF)
    slugs = json.dumps({p["name"]: p["slug"] for p in PROJECTS})
    terminal_data = json.dumps({
        "projects": [[p["name"], p["line"], p["slug"]] for p in PROJECTS],
        "findings": [[f["id"], f["sev"], f["title"], f["where"]] for f in FINDINGS],
        "skills": [[g, s] for g, s in SKILLS],
        "email": EMAIL,
    })

    html = head("Shivam Shinde: builds software, then breaks it",
                "Full-stack developer and CEH-certified ethical hacker. Six projects, a log of security bugs I found and fixed in my own code, and a two-edition résumé.",
                base, "") + f"""<body id="top" class="home">
{nav(base, True)}
<main id="main">
  <section class="hero" aria-labelledby="hero-name">
    <div class="hero-text">
      <p class="hero-intro">Full-stack developer and EC-Council Certified Ethical Hacker, in my final year of Computer Science at VIT Bhopal.</p>
      <h1 id="hero-name">Shivam<br>Shinde</h1>
      <p class="pen hero-pen">builds it, then breaks it.</p>
      <p class="hero-lede">I build the whole thing: database, API, interface, tests and deployment. Then I attack it the way an outsider would, with forged tokens, injected scripts and malformed requests. Whatever breaks gets fixed, and a test keeps it fixed.</p>
      <div class="row-links"><a class="btn btn-solid" href="#work">See my work</a><a class="btn" href="resume/">Read my résumé</a></div>
    </div>
    <figure class="audit" aria-labelledby="audit-cap">
      <div class="audit-bar"><span>backend/middleware/auth.js</span><span>Libra</span></div>
<pre class="code" aria-label="Code before and after the fix"><code><span class="ln">1</span><span class="k">const</span> jwt = require(<span class="s">"jsonwebtoken"</span>);
<span class="ln">2</span>
<span class="ln old">3</span><span class="strike"><span class="k">const</span> JWT_SECRET = process.env.JWT_SECRET <span class="ring">|| <span class="s">"dev-secret-change-me"</span><svg viewBox="0 0 100 40" preserveAspectRatio="none" aria-hidden="true"><path d="M6 22 C 4 6, 92 2, 96 18 C 99 34, 20 38, 8 28 C 3 22, 10 12, 22 9"/></svg></span>;</span>
<span class="ln add">+</span><span class="add-line" style="animation-delay:2.25s"><span class="k">let</span> JWT_SECRET = process.env.JWT_SECRET;</span>
<span class="ln add">+</span><span class="add-line" style="animation-delay:2.43s"><span class="k">if</span> (WEAK.includes(JWT_SECRET) || JWT_SECRET.length &lt; 16) {{</span>
<span class="ln add">+</span><span class="add-line" style="animation-delay:2.61s">  <span class="k">if</span> (process.env.NODE_ENV === <span class="s">"production"</span>) process.exit(1);</span>
<span class="ln add">+</span><span class="add-line" style="animation-delay:2.79s">  JWT_SECRET = crypto.randomBytes(32).toString(<span class="s">"hex"</span>);</span>
<span class="ln add">+</span><span class="add-line" style="animation-delay:2.97s">}}</span></code></pre>
      <p class="pen audit-note" aria-hidden="true">anyone could sign an admin token</p>
      <figcaption id="audit-cap">Finding F-01, from my audit of my own library app. The fallback secret meant a forgotten setting let anyone forge an admin login. Production now refuses to start without a strong secret.</figcaption>
    </figure>
  </section>

  <p class="facts">Six projects, more than 1,000 automated tests and five security findings fixed in my own code. CEH certified, CGPA 8.47 out of 10.</p>

  <section class="sec" id="work" aria-labelledby="work-title">
    <div class="sec-head">
      <h2 id="work-title">Work</h2>
      <p>Six things I've built, from threat intelligence to pharmacy billing. Drag, swipe or use the arrows.</p>
      <div class="car-ctrl">
        <button type="button" class="car-btn" data-dir="-1" aria-label="Previous project"><svg viewBox="0 0 16 16" aria-hidden="true"><path d="M10 3 5 8l5 5" fill="none" stroke="currentColor" stroke-width="1.8"/></svg></button>
        <span class="car-count" aria-live="polite"><b>1</b> of {len(PROJECTS)}</span>
        <button type="button" class="car-btn" data-dir="1" aria-label="Next project"><svg viewBox="0 0 16 16" aria-hidden="true"><path d="m6 3 5 5-5 5" fill="none" stroke="currentColor" stroke-width="1.8"/></svg></button>
      </div>
    </div>
    <div class="car-tabs" role="tablist" aria-label="Jump to a project">{tabs}</div>
    <div class="track" tabindex="0" aria-label="Projects">{''.join(slides)}
    </div>
  </section>

  <section class="sec" id="findings" aria-labelledby="findings-title">
    <div class="sec-head">
      <h2 id="findings-title">Findings log</h2>
      <p>I audit my own projects. Every issue below is patched, and the four bugs have regression tests. Open one to see what went wrong.</p>
    </div>
    <div class="findings">{findings}
    </div>
  </section>

  <section class="sec" id="resume" aria-labelledby="resume-title">
    <div class="sec-head">
      <h2 id="resume-title">One résumé, two editions</h2>
      <p>Same projects, different emphasis. Pick the one that fits the role you're hiring for.</p>
    </div>
    <div class="editions">{editions}
    </div>
  </section>

  <section class="sec" id="skills" aria-labelledby="skills-title">
    <div class="sec-head">
      <h2 id="skills-title">Tools I use</h2>
      <p>Select any tool to see which of my projects it shows up in. A dot marks the ones used in a featured project.</p>
    </div>
    <div class="skills">
      <aside class="proof" aria-live="polite">
        <p class="proof-k">Nothing selected</p>
        <p class="proof-v">Pick a tool to see the projects that use it.</p>
        <div class="proof-links"></div>
      </aside>
      <div class="sgroups">{groups}
      </div>
    </div>
  </section>

  <section class="sec sec-shell" aria-labelledby="shell-title">
    <div class="sec-head">
      <h2 id="shell-title">Or ask the shell</h2>
      <p>Type <code>help</code> to see the commands. Tab completes.</p>
    </div>
    <div class="term" data-term='{e(terminal_data)}'>
      <div class="term-bar"><p>guest@shivam: ~</p><p>try <code>sudo hire-me</code></p></div>
      <div class="term-out" role="log" aria-live="polite"></div>
      <form class="term-in"><label for="term-cmd">guest@shivam:~$</label><input id="term-cmd" autocomplete="off" spellcheck="false" autocapitalize="off" placeholder="help"></form>
      <div class="term-chips">{''.join(f'<button type="button" data-cmd="{c}">{c}</button>' for c in ["whoami", "projects", "cat findings.log", "skills", "sudo hire-me"])}</div>
    </div>
  </section>

  <section class="sec" id="about" aria-labelledby="about-title">
    <div class="sec-head">
      <h2 id="about-title">Builder and breaker</h2>
    </div>
    <div class="about">
      <div class="about-text">
        <p class="about-lede">One person, both sides of the wire. I like owning a product end to end, and I like finding out how it fails before someone else does.</p>
        <p>I'm a final-year Computer Science student at VIT Bhopal and an EC-Council Certified Ethical Hacker. My projects range from a real-time phishing detector to offline pharmacy software, and each one gets the same treatment: build it properly, attack it, fix what breaks and prove it with tests. I graduate in 2027 and I'm looking for full-time roles and internships in software engineering, cloud support and security.</p>
        <ol class="loop">
          <li><strong>Build it.</strong> Database, API, interface, tests and deployment.</li>
          <li><strong>Break it.</strong> Forged tokens, injected scripts, malformed requests.</li>
          <li><strong>Fix it.</strong> Patch the cause, not the symptom.</li>
          <li><strong>Keep it fixed.</strong> A test that fails if the bug comes back.</li>
        </ol>
      </div>
      <div class="edu">
        <p class="edu-years">2023–27</p>
        <h3>B.Tech, Computer Science and Engineering</h3>
        <p>VIT Bhopal University</p>
        <p class="edu-cgpa"><span>CGPA</span> <strong>8.47</strong> <span>out of 10</span></p>
      </div>
    </div>
  </section>

  <section class="sec" id="credentials" aria-labelledby="cred-title">
    <div class="sec-head">
      <h2 id="cred-title">Credentials</h2>
      <p>Certifications in security, IT support and beyond. I also practise problems on <a href="{LINKS['hackerrank']}" target="_blank" rel="noopener">HackerRank</a>.</p>
    </div>
    <ul class="creds">{creds}</ul>
  </section>
</main>

<section class="contact" id="contact" aria-labelledby="contact-title">
  <p class="contact-k">Open to full-time roles and internships, graduating 2027</p>
  <h2 id="contact-title">Got something worth building? <span class="pen">Or breaking?</span></h2>
  <div class="contact-mail">
    <a href="mailto:{EMAIL}">{EMAIL}</a>
    <button type="button" class="btn btn-ghost copy" data-copy="{EMAIL}">Copy email</button>
  </div>
  <ul class="contact-links">
    <li><a href="{LINKS['linkedin']}" target="_blank" rel="noopener">LinkedIn {ARROW}</a></li>
    <li><a href="{LINKS['github']}" target="_blank" rel="noopener">GitHub {ARROW}</a></li>
    <li><a href="{LINKS['hackerrank']}" target="_blank" rel="noopener">HackerRank {ARROW}</a></li>
    <li><a href="resume/">Résumé</a></li>
  </ul>
</section>
<script>window.__PROOF={proof};window.__SLUGS={slugs};</script>
""" + footer(base)
    write("index.html", html)


# ---------------------------------------------------------------- project pages

def project_page(i, p):
    base = "../../"
    nxt = PROJECTS[(i + 1) % len(PROJECTS)]
    built = "".join(f"<li>{e(b)}</li>" for b in p["built"])
    flow = "".join(f'<li><strong>{e(a)}</strong><span>{e(b)}</span></li>' for a, b in p["flow"])
    dec = "".join(f'<div class="dec"><h3>{e(a)}</h3><p>{e(b)}</p></div>' for a, b in p["decisions"])
    links = project_links(p, base, case=False)
    html = head(f"{p['name']}: {p['line'].rstrip('.')} | Shivam Shinde", p["summary"], base, f"projects/{p['slug']}/") + f"""<body id="top" class="case">
{nav(base, False)}
<main id="main">
  <header class="case-head">
    <a class="back" href="{base}#w-{p['slug']}">All work</a>
    <h1>{e(p['name'])}</h1>
    <p class="case-line">{e(p['line'])}</p>
    <p class="status">{e(p['status'])}</p>
    <ul class="stack" aria-label="Built with">{stack(p)}</ul>
    {f'<div class="row-links">{links}</div>' if links else ''}
  </header>
  <div class="case-art art">{ART[p['slug']]}<p class="pen pen-note">{e(p['note'])}</p></div>
  <dl class="figs figs-big">{figures(p)}</dl>
  <section class="case-sec"><h2>The problem</h2><p class="case-p">{e(p['problem'])}</p></section>
  <section class="case-sec"><h2>What I built</h2><ul class="built">{built}</ul></section>
  <section class="case-sec"><h2>How it works</h2><ol class="flow" style="--n:{len(p['flow'])}">{flow}</ol></section>
  <section class="case-sec"><h2>Decisions</h2><div class="decs">{dec}</div></section>
  <nav class="case-next" aria-label="Next project"><span>Next project</span><a href="{base}projects/{nxt['slug']}/">{e(nxt['name'])}</a><p>{e(nxt['line'])}</p></nav>
</main>
""" + footer(base)
    write(f"projects/{p['slug']}/index.html", html)


# ---------------------------------------------------------------- résumé

def sheet(key, r):
    skills = "".join(f'<p><b>{e(k)}:</b> {e(v)}</p>' for k, v in r["skills"])
    projs = []
    for name, sub, tech, links, bullets in r["projects"]:
        link_html = ""
        if links:
            live, code = links
            parts = []
            if live:
                parts.append(f'Site: <a href="https://{live}">{live}</a>')
            if code:
                parts.append(f'Code: <a href="https://{code}">{code}</a>')
            link_html = f'<p class="r-sub">{" | ".join(parts)}</p>'
        projs.append(f"""<div class="r-proj"><div class="r-row"><b>{e(name)} – {e(sub)}</b><i>{e(tech)}</i></div>{link_html}<ul>{''.join(f'<li>{e(b)}</li>' for b in bullets)}</ul></div>""")
    certs = "".join(f"<li>{e(c)}</li>" for c in r["certs"])
    return f"""
  <article class="sheet" data-edition="{key}" {'hidden' if key != 'software' else ''} aria-label="{e(r['label'])} edition">
    <header class="r-head">
      <h1>SHIVAM SHINDE</h1>
      <p class="r-title">{e(r['title'])}</p>
      <p class="r-contact">India | <a href="mailto:{EMAIL}">{EMAIL}</a></p>
      <p class="r-contact"><a href="{LINKS['linkedin']}">linkedin.com/in/shivam-shinde01</a> | <a href="{LINKS['github']}">github.com/Shivam0832</a> | <a href="{SITE_URL}">shivam0832.github.io/Portfolio</a></p>
    </header>
    <section><h2>Summary</h2><p class="r-sum">{e(r['summary'])}</p></section>
    <section><h2>Education</h2><div class="r-row"><b>Bachelor of Technology (B.Tech), Computer Science and Engineering</b><i>2023 – 2027 (Expected)</i></div><p>VIT Bhopal University | CGPA: 8.47/10</p></section>
    <section><h2>Technical Skills</h2><div class="r-skills">{skills}</div></section>
    <section><h2>Projects</h2>{''.join(projs)}</section>
    <section><h2>Certifications</h2><ul>{certs}</ul></section>
  </article>"""


def resume_page():
    base = "../"
    switch = "".join(f'<button type="button" data-edition="{k}" aria-pressed="{"true" if k == "software" else "false"}">{e(r["label"])}</button>' for k, r in RESUME.items())
    pdfs = json.dumps({k: base + r["pdf"] for k, r in RESUME.items()})
    html = head("Résumé | Shivam Shinde", "Shivam Shinde's résumé in two editions: software engineering and cloud support.", base, "resume/") + f"""<body id="top" class="resume-page">
{nav(base, False)}
<main id="main">
  <div class="r-tools">
    <div>
      <h1 class="r-page-title">Résumé</h1>
      <p>Choose the edition that fits the role. Both are one page.</p>
    </div>
    <div class="r-switch" role="group" aria-label="Résumé edition">{switch}</div>
    <div class="row-links">
      <a class="btn btn-solid r-dl" href="{base}{RESUME['software']['pdf']}" download>Download PDF</a>
      <button type="button" class="btn r-print">Print</button>
    </div>
  </div>
  <div class="paper">{''.join(sheet(k, r) for k, r in RESUME.items())}
  </div>
</main>
<script>window.__PDFS={pdfs};</script>
""" + footer(base)
    write("resume/index.html", html)


def write(rel, text):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path) or ROOT, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print("wrote", rel)


if __name__ == "__main__":
    home()
    for i, p in enumerate(PROJECTS):
        project_page(i, p)
    resume_page()
