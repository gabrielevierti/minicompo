#!/usr/bin/env python3
"""Scrive index.html, en/index.html, 404.html e sitemap.xml partendo da testi.py.
Uso: python3 strumenti/genera_sito.py            (dalla cartella del repository, serve solo Python)
     python3 strumenti/genera_sito.py CARTELLA   (scrive altrove, con i link ai file su GitHub: serve per le anteprime)"""
import json, sys
from html import escape as e
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from testi import *

RADICE = Path(__file__).resolve().parent.parent
FUORI = Path(sys.argv[1]) if len(sys.argv) > 1 else None
USCITA = FUORI or RADICE

def pagina(l):
    t, su = T[l], "" if l == "it" else "../"
    s = su + "sito/"; img = s + "img/"
    file = (lambda p: BLOB + p) if FUORI else (lambda p: su + p)
    grezzo = (lambda p: RAW + p) if FUORI else (lambda p: su + p)
    guida = file("prototipo-1-2/Guida%20prototipo%20Minicompo.pdf"); prova = grezzo("prototipo-1-2/stampa/3mf/00-prova.3mf"); press = grezzo("press-kit/minicompo-press-kit.zip")
    nuova = REPO + "/issues/new?template=" + ("prova-prototipo.yml" if l == "it" else "prototype-report.yml")
    voci = "".join(f'<a href="#{i}">{e(n)}</a>' for i, n in t["menu"]); voci_li = "".join(f'<li><a href="#{i}">{e(n)}</a></li>' for i, n in t["menu"])
    n = 0 if l == "it" else 1
    colori = [[c[n], c[2], *[[x[0], x[1 + n]] for x in c[3:]]] for c in COLORI]
    dati = json.dumps(dict(colori=colori, apri=t["col_apri"], chiudi=t["col_chiudi"], errore=t["errore"]), ensure_ascii=False).replace("</", "<\\/")
    url = SITO + ("" if l == "it" else "en/")
    vista = lambda f, mm, alt, basso, lato=None, h=0: f'<div class="vista{" alta" if lato else ""}" style="--l:{mm}"><img src="{img}{f}.webp" alt="{e(alt)}" width="{mm*2}" height="{h}" loading="lazy">' + (f'<span class="mv"><span>{lato}</span></span>' if lato else "") + f'<span class="mo">{basso}</span></div>'
    u = t["u"]
    return f"""<!doctype html>
<html lang="{l}">
<head>
<meta charset="utf-8">
<title>{e(t['titolo'])}</title>
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="{e(t['descr'])}">
<meta name="theme-color" content="#cfd9d3">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="it" href="{SITO}">
<link rel="alternate" hreflang="en" href="{SITO}en/">
<link rel="alternate" hreflang="x-default" href="{SITO}en/">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Minicompo">
<meta property="og:title" content="{e(t['h1'])}">
<meta property="og:description" content="{e(t['descr'])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITO}sito/img/social-{l}.png">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{s}icona.svg" type="image/svg+xml">
<link rel="icon" href="{s}icona-48.png" sizes="48x48" type="image/png">
<link rel="apple-touch-icon" href="{s}icona-180.png">
<link rel="preload" href="{s}outfit.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{s}stile.css">
<script>document.documentElement.classList.add('js')</script>
</head>
<body>
<a class="salta" href="#colori">{e(t['salta'])}</a>
<header class="testa"><div class="largo">
<a class="marca" href="#inizio"><img src="{s}scritta.svg" alt="minicompo" width="107" height="25"></a>
<nav aria-label="{'Sezioni' if l=='it' else 'Sections'}">{voci}</nav>
<a class="lingua" href="{t['altra_url'] + ('index.html' if FUORI else '')}" lang="{'en' if l=='it' else 'it'}" hreflang="{'en' if l=='it' else 'it'}">{t['altra']}</a>
<details class="menu"><summary>Menu</summary><ul>{voci_li}</ul></details>
</div></header>
<main>
<div class="apre" id="inizio"><div class="scena">
<div class="testi">
<div class="ora"><h1>{e(t['h1'])}</h1><p>{e(t['sotto'])}</p>
<div class="azioni"><a class="b p" href="#prototipo">{e(t['cta1'])}</a><a class="b" href="{REPO}">{e(t['cta2'])}</a></div><p class="breve">{e(t['stato_breve'])}</p></div>
{"".join(f"<div><h2>{e(a)}</h2><p>{e(b)}</p></div>" for a, b in t['passi'])}
</div>
<div class="palco"><img class="fermo" src="{img}chiuso.webp" alt="{'Minicompo chiuso a valigia, avorio e verde petrolio' if l=='it' else 'Minicompo closed as a suitcase, ivory and petrol green'}" width="WCH" height="HCH" fetchpriority="high"><img class="fermo aperto" src="{img}aperto.webp" alt="{'Minicompo aperto, con sella e manubrio' if l=='it' else 'Minicompo open, with seat and handlebar'}" width="WAP" height="HAP" loading="lazy"></div>
<p class="scorri" aria-hidden="true">{e(t['scorri'])}</p>
</div></div>

<section class="colori" id="colori"><div class="largo">
<h2>{e(t['col_h'])}</h2><p class="attacco">{e(t['col_p'])}</p>
<div class="palco"><img class="fermo" src="{img}colori.webp" alt="{'Le dodici combinazioni di colori' if l=='it' else 'The twelve colour combinations'}" loading="lazy" width="WCO" height="HCO"></div>
<div class="scelte" role="group" aria-label="{'Combinazioni' if l=='it' else 'Colour combinations'}">{"".join(f'<button type="button" aria-pressed="{"true" if i==0 else "false"}"><span aria-hidden="true"><i style="background:{c[3][0]}"></i><i style="background:{c[4][0]}"></i><i style="background:{c[5][0]}"></i></span>{e(c[n])}</button>' for i, c in enumerate(COLORI))}</div>
<div class="sotto"><ul class="fili">{"".join(f'<li><i style="background:{COLORI[0][3+k][0]}"></i><div><b>{e(COLORI[0][3+k][1+n])}</b><small>{e(r)}</small></div></li>' for k, r in enumerate(t['col_ruoli']))}</ul>
<button type="button" class="b" id="apri" hidden>{e(t['col_chiudi'])}</button></div>
<p class="nota">{e(t['col_nota'])}</p><p class="nota" id="avviso" role="status"></p>
</div></section>

<section id="dentro"><div class="largo">
<h2>{e(t['den_h'])}</h2><p class="attacco">{e(t['den_p'])}</p>
<div class="spacca"><div class="figura"><img src="{img}dentro.webp" alt="{e(t['den_alt'])}" width="WDE" height="HDE" loading="lazy">{"".join(f'<span class="punto" style="left:{x}%;top:{y}%" aria-hidden="true"><span class="num">{i}</span></span>' for i, (_, x, y, _t) in enumerate(t['den'], 1))}</div>
<ol class="elenco">{"".join(f'<li><span class="num" aria-hidden="true">{i}</span>{e(x[3])}</li>' for i, x in enumerate(t['den'], 1))}</ol></div>
<div class="tre">{"".join(f"<div><h3>{e(a)}</h3><p>{e(b)}</p></div>" for a, b in t['rip'])}</div>
</div></section>

<section class="misure" id="misure"><div class="largo">
<h2>{e(t['mis_h'])}</h2><p class="attacco">{e(t['mis_p'])}</p>
<div class="scala">
<div class="gruppo"><h3>{e(t['mis_ch'])}</h3>{vista('lato0',873,t['mis_ch']+', '+('di fianco' if l=='it' else 'side view'),'87 '+u,'35 '+u,710)}{vista('fronte0',176,t['mis_ch']+', '+('davanti' if l=='it' else 'front view'),'18 '+u,None,710)}</div>
<div class="gruppo"><h3>{e(t['mis_ap'])}</h3>{vista('lato1',873,t['mis_ap']+', '+('di fianco' if l=='it' else 'side view'),'87 '+u,'98 '+u,1955)}{vista('fronte1',490,t['mis_ap']+', '+('davanti' if l=='it' else 'front view'),'49 '+u,None,1955)}</div>
</div>
<dl class="spec">{"".join(f"<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>" for a, b in t['spec'])}</dl>
<p class="nota">{e(t['mis_nota'])}</p>
</div></section>

<section id="prototipo"><div class="largo">
<div class="duo"><div><h2>{e(t['pro_h'])}</h2><p class="attacco">{e(t['pro_p'])}</p></div><img class="foto" src="{img}prototipo.webp" alt="{'Il prototipo in scala 1:2 aperto' if l=='it' else 'The 1:2 scale prototype, open'}" width="WPR" height="HPR" loading="lazy"></div>
<div class="cifre">{"".join(f"<div><b>{e(a)}</b><span>{e(b)}</span></div>" for a, b in t['pro_n'])}</div>
<ol class="passi">{"".join(f'<li><span class="num" aria-hidden="true">{i}</span><h3>{e(a)}</h3><p>{e(b)}</p></li>' for i, (a, b) in enumerate(t['pro_passi'], 1))}</ol>
<div class="foto4">{"".join(f'<figure><img src="{img}passo-{p}.webp" alt="" width="WPA" height="HPA" loading="lazy"><figcaption>{e(d)}</figcaption></figure>' for p, d in zip((14, 31, 46, 64), t['pro_foto']))}</div>
<div class="azioni"><a class="b p" href="{guida}">{e(t['pro_guida'])}</a><a class="b" href="{prova}">{e(t['pro_prova'])}</a><a class="b" href="{ZIP}">{e(t['pro_zip'])}</a><a class="b" href="{nuova}">{e(t['pro_dillo'])}</a></div>
<p class="nota">{e(t['pro_nota'])}</p>
</div></section>

<section class="stato" id="stato"><div class="largo">
<h2>{e(t['st_h'])}</h2>
<div class="tre">{"".join(f"<div><h3>{e(a)}</h3><ul>{''.join(f'<li>{e(x)}</li>' for x in b)}</ul></div>" for a, b in t['st'])}</div>
<div class="nonso"><h3>{e(t['st_no_h'])}</h3><ul>{"".join(f"<li>{e(x)}</li>" for x in t['st_no'])}</ul></div>
</div></section>

<section id="domande"><div class="largo dom"><h2>{e(t['dom_h'])}</h2><div>{"".join(f"<details><summary>{e(a)}</summary><p>{e(b)}</p></details>" for a, b in t['dom'])}</div></div></section>

<section class="fine"><div class="largo"><h2>{e(t['fine_h'])}</h2><p>{e(t['fine_p'])}</p><div class="azioni"><a class="b p" href="{REPO}">{e(t['fine_1'])}</a><a class="b" href="{press}">{e(t['fine_2'])}</a></div></div></section>
</main>
<footer class="piede"><div class="largo"><span>© 2026 Gabriele Vierti</span><span>{e(t['piede'])}</span></div></footer>
<script type="application/json" id="dati">{dati}</script>
<script src="{s}pagina.js"></script>
</body>
</html>
"""

def misure(p, h):
    """Mette nel codice le misure vere delle immagini, così la pagina non salta mentre si carica."""
    import struct
    def wh(f):
        b = (RADICE / "sito/img" / f).read_bytes(); k = b[12:16]
        if k == b"VP8X": return int.from_bytes(b[24:27], "little") + 1, int.from_bytes(b[27:30], "little") + 1
        if k == b"VP8L": n = int.from_bytes(b[21:25], "little"); return (n & 0x3FFF) + 1, (n >> 14 & 0x3FFF) + 1
        return tuple(x & 0x3FFF for x in struct.unpack("<HH", b[26:30]))
    for k, f in dict(CH="chiuso", AP="aperto", CO="colori", DE="dentro", PR="prototipo", PA="passo-14").items():
        w, a = wh(f + ".webp"); h = h.replace(f'width="W{k}" height="H{k}"', f'width="{w}" height="{a}"')
    p.parent.mkdir(parents=True, exist_ok=True); p.write_text(h, encoding="utf-8"); print(p)

misure(USCITA / "index.html", pagina("it")); misure(USCITA / "en/index.html", pagina("en"))
if not FUORI:
    a, b = T["it"], T["en"]
    (RADICE / "404.html").write_text(f"""<!doctype html>
<html lang="it"><head><meta charset="utf-8"><title>Minicompo</title><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<link rel="icon" href="/minicompo/sito/icona.svg" type="image/svg+xml"><link rel="stylesheet" href="/minicompo/sito/stile.css"></head>
<body style="background:var(--salvia)"><main class="largo" style="padding-block:18vh"><h1>{e(a['nf_h'])}</h1><p class="attacco">{e(a['nf_p'])} <span lang="en">{e(b['nf_h'])}</span></p>
<div class="azioni"><a class="b p" href="/minicompo/">{e(a['nf_a'])}</a><a class="b" href="/minicompo/en/" lang="en">{e(b['nf_a'])}</a></div></main></body></html>
""", encoding="utf-8")
    alt = f'<xhtml:link rel="alternate" hreflang="it" href="{SITO}"/><xhtml:link rel="alternate" hreflang="en" href="{SITO}en/"/>'
    (RADICE / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n<url><loc>{SITO}</loc>{alt}</url>\n<url><loc>{SITO}en/</loc>{alt}</url>\n</urlset>\n', encoding="utf-8")
    (RADICE / ".nojekyll").write_text("")
